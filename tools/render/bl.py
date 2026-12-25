import os;WORK=os.environ.get('ATLAS_WORK','./')
import bpy,numpy as np,math,time,sys
from mathutils import Vector
M=WORK+'anat/mesh/'
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def reset(w,h,spp=64):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=4;c.transparent_max_bounces=12;c.caustics_reflective=False;c.caustics_refractive=False
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.35
    wd=bpy.data.worlds.new('w');s.world=wd;wd.use_nodes=True;b=wd.node_tree.nodes['Background'];b.inputs[0].default_value=lin('#5f8f98');b.inputs[1].default_value=.35
    return s
def mat(name,c1,c2=None,scale=60,bump=.25,bscale=None,sss=.15,rough=.38,coat=.35,alpha=1,mottle=.5,srad=(1,.35,.2),fres=None):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord');nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=scale;nz.inputs['Detail'].default_value=6;l.new(tc.outputs['Object'],nz.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.5-mottle*.35;r.color_ramp.elements[1].position=.5+mottle*.35
    r.color_ramp.elements[0].color=lin(c2 or c1);r.color_ramp.elements[1].color=lin(c1);l.new(nz.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value=sss;p.inputs['Subsurface Radius'].default_value=srad;p.inputs['Subsurface Scale'].default_value=.06
    p.inputs['Roughness'].default_value=rough;p.inputs['Coat Weight'].default_value=coat;p.inputs['Coat Roughness'].default_value=.18;p.inputs['Specular IOR Level'].default_value=.45
    if bump:
        n2=n.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=bscale or scale*3;n2.inputs['Detail'].default_value=5;l.new(tc.outputs['Object'],n2.inputs['Vector'])
        b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.02;l.new(n2.outputs['Fac'],b.inputs['Height']);l.new(b.outputs[0],p.inputs['Normal'])
    if fres is not None:  # x-ray shell: opaque at the rim
        lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;rr=n.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].position=.25;rr.color_ramp.elements[1].position=1;rr.color_ramp.elements[0].color=(fres[0],)*3+(1,);rr.color_ramp.elements[1].color=(fres[1],)*3+(1,)
        l.new(lw.outputs['Facing'],rr.inputs[0]);l.new(rr.outputs[0],p.inputs['Alpha'])
    elif alpha<1: p.inputs['Alpha'].default_value=alpha
    return m
S=.01 # mm -> scene unit (1 = 10 cm)
def add(name,v,f,ma,smooth=True):
    me=bpy.data.meshes.new(name);me.vertices.add(len(v));me.vertices.foreach_set('co',(np.asarray(v,np.float32)*S).ravel())
    me.loops.add(len(f)*3);me.loops.foreach_set('vertex_index',np.asarray(f,np.int32).ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,len(f)*3,3,dtype=np.int32))
    me.update(calc_edges=True);me.validate()
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);o.data.materials.append(ma);return o
def grp(g,ma,keep=None,cut=None):
    """keep: function(name)->bool ; cut: function(centroids)->mask of faces kept"""
    z=np.load(M+g+'.npz',allow_pickle=True);v,f,i,nm=z['v'],z['f'],z['i'],[str(x) for x in z['names']]
    k=np.ones(len(f),bool)
    if keep: k&=np.isin(i,[a for a,b in enumerate(nm) if keep(b)])
    if cut is not None: k&=cut(v[f].mean(1))
    f=f[k]
    if not len(f): return None
    u,inv=np.unique(f,return_inverse=True);return add(g,v[u],inv.reshape(-1,3),ma)
def cam(target,dirv,dist,lens=70,up=(0,0,1)):
    t=Vector(target)*S;d=Vector(dirv).normalized();c=bpy.data.cameras.new('c');c.lens=lens;c.clip_start=.01;c.clip_end=200;o=bpy.data.objects.new('c',c);o.location=t+d*dist*S;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o;return o,t
def area(loc,t,e,size,col):
    a=bpy.data.lights.new('a','AREA');a.energy=e;a.size=size;a.color=lin(col)[:3];o=bpy.data.objects.new('a',a);o.location=loc;o.rotation_euler=(t-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o)
def lights(co,t,r,k=1):
    """key/fill/rim around target t, scaled by subject radius r (scene units)"""
    q=co.rotation_euler.to_quaternion();R=q@Vector((1,0,0));U=q@Vector((0,1,0));B=q@Vector((0,0,1))
    area(t+(R*-1.6+U*1.9+B*2.2)*r,t,95*r*r*k,r*1.3,'#fff1e0');area(t+(R*2.4+U*.2+B*1.6)*r,t,22*r*r*k,r*2.4,'#bfe6ee');area(t+(R*1.5+U*1.3-B*2.0)*r,t,110*r*r*k,r*.9,'#ffe2c8');area(t+(R*-2.0+U*-.6-B*1.6)*r,t,55*r*r*k,r*.9,'#7fd0dc')
def render(path):
    t=time.time();bpy.context.scene.render.filepath=path;bpy.ops.render.render(write_still=True);print(path,round(time.time()-t,1),'s',flush=True)
def proj(p):
    from bpy_extras.object_utils import world_to_camera_view as w
    c=w(bpy.context.scene,bpy.context.scene.camera,Vector(p)*S);return round(c.x*100,1),round((1-c.y)*100,1)
MT=dict(
 heart=lambda:mat('heart','#b8473c','#8e2a26',14,.18,60,.2,.34,.5),
 fat=lambda:mat('fat','#e8bf72','#d79f55',30,.2,90,.25,.4,.4),
 art=lambda:mat('art','#c9322c','#a81f20',40,.08,120,.12,.32,.5),
 vein=lambda:mat('vein','#4a63a8','#34488a',40,.08,120,.12,.34,.5),
 lung=lambda:mat('lung','#dd8f8c','#b9656a',26,.35,70,.25,.42,.35),
 bronch=lambda:mat('bronch','#efd9bf','#d9b48f',40,.15,90,.2,.4,.35),
 liver=lambda:mat('liver','#8c3426','#6d2119',18,.12,80,.12,.3,.6),
 gall=lambda:mat('gall','#6e8a35','#4f6b24',30,.1,80,.2,.3,.6),
 stomach=lambda:mat('stomach','#d98a78','#bd6458',20,.22,60,.25,.34,.5),
 gut=lambda:mat('gut','#e2a08c','#cc7c6c',24,.2,70,.25,.34,.5),
 colon=lambda:mat('colon','#cf8873','#b1624f',22,.2,60,.22,.36,.45),
 panc=lambda:mat('panc','#e3b072','#c98a4d',40,.5,60,.2,.4,.4),
 kidney=lambda:mat('kidney','#9c3a34','#7b2524',22,.14,80,.15,.3,.55),
 spleen=lambda:mat('spleen','#7a2c3c','#5a1c2c',22,.14,80,.12,.32,.55),
 bladder=lambda:mat('bladder','#dda98a','#c98868',26,.15,70,.25,.36,.45),
 ureter=lambda:mat('ureter','#e8c37a','#d5a452',40,.08,90,.2,.36,.45),
 brain=lambda:mat('brain','#e3b5a4','#c98d80',22,.14,90,.3,.36,.5),
 white=lambda:mat('white','#f0dfca','#e0c6a8',22,.1,90,.3,.4,.4),
 deep=lambda:mat('deep','#d99a72','#c07a55',22,.1,90,.3,.4,.4),
 bone=lambda:mat('bone','#efe2c9','#d3bd96',16,.18,90,.18,.52,.12),
 cart=lambda:mat('cart','#d9e3df','#b9cbc8',26,.08,90,.3,.3,.5),
 muscle=lambda:mat('muscle','#a8382f','#7e221f',30,.35,110,.14,.4,.35),
 tendon=lambda:mat('tendon','#eadbc4','#cfb795',40,.2,110,.2,.4,.35),
 gland=lambda:mat('gland','#e59a3c','#c47525',34,.4,60,.22,.36,.45),
 skin=lambda:mat('skin','#e7b896','#d59c7a',20,.12,140,.3,.48,.12),
 xskin=lambda:mat('xskin','#bfe4ea','#bfe4ea',10,0,None,0,.35,0,fres=(.02,.5)),
 lip=lambda:mat('lip','#c9635a','#b04a45',30,.2,90,.3,.36,.4),
 repro=lambda:mat('repro','#dd8790','#c0606d',24,.18,70,.28,.34,.5),
 pale=lambda:mat('pale','#f1d3c2','#deb09d',30,.25,60,.3,.38,.4),
 nerve=lambda:mat('nerve','#f0cf70','#dcae45',40,.1,90,.25,.4,.4))
