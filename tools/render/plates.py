import os;WORK=os.environ.get('ATLAS_WORK','./')
import sys,json
from bl import *
from proc import *
W,H,SPP=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
NAME=sys.argv[1];PINS={}
rng=np.random.default_rng(4)
def A(n,vf,m): return add(n,vf[0],vf[1],MT[m]() if isinstance(m,str) else m)
def thyroid():
    f=lambda p:smin(smin(cap(p,(17,-106,1392),(15,-108,1424),9.5,6.5),cap(p,(-17,-106,1392),(-15,-108,1424),9.5,6.5),2.5),cap(p,(-13,-119,1398),(13,-119,1398),5.5),3)+.22*np.sin(p[...,0]*.8)*np.sin(p[...,1]*.9)*np.sin(p[...,2]*.7)
    A('thyroid',sdf_mesh(f,(-32,-130,1376),(32,-90,1438),120),mat('thy','#c8705a','#ad5040',14,.12,50,.3,.32,.55))
def pin(label,g=None,pred=None,obj=None,at=None):
    """place a pin on the visible surface point nearest the part's visible centre"""
    dg=bpy.context.evaluated_depsgraph_get();sc=bpy.context.scene;co=sc.camera.location
    if at is not None: PINS[label]=proj(at);return
    if obj: V=np.array([v.co[:] for v in bpy.data.objects[obj].data.vertices])
    else:
        z=np.load(M+g+'.npz',allow_pickle=True);k=[a for a,b in enumerate(z['names']) if pred is None or pred(str(b))];V=z['v'][np.unique(z['f'][np.isin(z['i'],k)])]*S
    V=V[rng.choice(len(V),min(len(V),500),replace=False)];vis=[]
    for v in V:
        d=Vector(v)-co;L=d.length;hit,loc,_,_,o,_=sc.ray_cast(dg,co,d.normalized())
        if not hit or (loc-co).length>L-.02: vis.append(v)
    if not vis: print('HIDDEN',label);PINS[label]=proj(V.mean(0)/S);return
    P=np.array([proj(v/S) for v in vis]);inside=(P[:,0]>3)&(P[:,0]<97)&(P[:,1]>3)&(P[:,1]<97);P=P[inside] if inside.any() else P;c=np.median(P,0);PINS[label]=P[np.argmin(((P-c)**2).sum(1))].round(1).tolist()
def go(target,d,dist,r,lens=80,k=1):
    c,t=cam(target,d,dist,lens);lights(c,t,r,k);bpy.context.view_layer.update()
s=reset(W,H,SPP)
import bmesh
def bis(o,co,no,fill=True):
    """plane cut: removes the side the normal points to, and closes the cut"""
    b=bmesh.new();b.from_mesh(o.data);r_=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],dist=1e-5,plane_co=Vector(co)*S,plane_no=Vector(no).normalized(),clear_outer=True)
    if fill:
        e=[x for x in r_['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]
        if e:
            q=bmesh.ops.triangle_fill(b,edges=e,use_beauty=False,normal=Vector(no))
            for x in q['geom']:
                if isinstance(x,bmesh.types.BMFace): x.smooth=False
    b.to_mesh(o.data);b.free();return o
def band(o,lo,hi):
    if o: bis(bis(o,(0,0,hi),(0,0,1)),(0,0,lo),(0,0,-1))
def trunk(g,ma,x0,x1,z0,z1,n=1):
    """central part of a branching vessel: straight, closed cuts, largest n pieces only"""
    o=grp(g,ma)
    for c,d in(((x0,0,0),(-1,0,0)),((x1,0,0),(1,0,0)),((0,0,z1),(0,0,1)),((0,0,z0),(0,0,-1))): bis(o,c,d)
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=1e-4);seen=set();cs=[]
    for v in b.verts:
        if v in seen: continue
        st=[v];seen.add(v);c=[]
        while st:
            u=st.pop();c.append(u)
            for e in u.link_edges:
                w=e.other_vert(u)
                if w not in seen: seen.add(w);st.append(w)
        cs.append(c)
    cs.sort(key=len,reverse=True)
    for c in cs[n:]:
        for v in c: b.verts.remove(v)
    b.to_mesh(o.data);b.free();return o
left=lambda n:'left' in n
if NAME=='nerve':
    grp('cortex',MT['brain'](),left);grp('cerebellum',MT['brain']());grp('brainstem',MT['white']());grp('deepbrain',MT['white'](),lambda n:'optic' in n)
    c,t=cam((0,-88,1560),(1,-.28,.1),620,80);lights(c,t,.95);bpy.context.view_layer.update()
    pin('motor','cortex',lambda n:n=='left precentral gyrus');pin('sensory','cortex',lambda n:n=='left postcentral gyrus');PINS['broca']=(39,43.5);pin('wernicke','cortex',lambda n:'posterior part of left superior temporal' in n);pin('visual','cortex',lambda n:'left occipital' in n);pin('cerebellum','cerebellum');pin('brainstem','brainstem',lambda n:'medulla' in n or n=='pons')
elif NAME=='nerve2':
    grp('cortex',MT['brain'](),lambda n:'left' not in n);grp('cerebellum',MT['brain'](),cut=lambda c:c[:,0]<1);[bis(grp('brainstem',MT['white'](),lambda n,q=q:n==q),(-.5,0,0),(1,0,0)) for q in('pons','medulla oblongata','midbrain','peduncle of midbrain')]
    grp('deepbrain',MT['white'](),lambda n:'corpus callosum' in n or 'optic' in n and 'left' not in n,cut=lambda c:c[:,0]<2);grp('deepbrain',MT['deep'](),lambda n:n in('right thalamus','right hippocampus','right caudate nucleus','right amygdala'));grp('pituitary',MT['gland']())
    c,t=cam((0,-88,1560),(1,-.12,.08),620,80);lights(c,t,.95);bpy.context.view_layer.update()
    pin('callosum','deepbrain',lambda n:'corpus callosum' in n);pin('thalamus','deepbrain',lambda n:n=='right thalamus');pin('pituitary','pituitary',lambda n:'pituitary' in n);pin('pineal','pituitary',lambda n:'pineal' in n);pin('pons','brainstem',lambda n:n=='pons');pin('medulla','brainstem',lambda n:'medulla' in n);pin('cbl','cerebellum');pin('cing','cortex',lambda n:n=='right cingulate gyrus')
elif NAME=='heart2':
    no=(.42,-1,.05);co=(24,-128,1225)
    o=bis(grp('heart',mat('hcut','#b5483d','#96322c',14,.15,60,.2,.36,.45)),co,no)
    for g in('pulart','pulvein'):
        o=trunk(g,MT['vein' if g=='pulart' else 'art'](),-26,50,1228 if g=='pulvein' else 1240,1334,1);bis(o,co,no,False)
    for g,m in(('aorta','art'),('veins','vein')): o=grp(g,MT[m]());band(o,1163,1334);bis(o,co,no,False)
    grp('valves',MT['tendon'](),lambda n:'valve' in n);grp('valves',mat('pap','#c4584a','#a53f36',20,.15,60,.2,.36,.45),lambda n:'papillary' in n)
    go((22,-122,1245),(.42,-1,.08),540,.85,75)
    pin('mitral','valves',lambda n:n=='mitral valve');pin('tricuspid','valves',lambda n:n=='tricuspid valve');pin('pap','valves',lambda n:'papillary muscle of left' in n);PINS['pv']=proj((25,-145,1265))
elif NAME=='heart':
    zc=lambda c:(c[:,2]>1165)&(c[:,2]<1338)
    near=lambda c:zc(c)&(np.abs(c[:,0]-10)<44)
    for g,m in dict(heart='heart',corart='art',corvein='vein').items(): grp(g,MT[m]())
    band(grp('aorta',MT['art']()),1163,1334);band(grp('veins',MT['vein']()),1163,1334)
    trunk('pulart',MT['vein'](),-26,52,1240,1334)
    go((21,-122,1250),(-.12,-1,.1),560,.85,75)
    pin('aorta','aorta',lambda n:'ascending' in n or 'arch' in n);PINS['pulm']=(53,28);pin('svc','veins',lambda n:n=='superior vena cava');pin('lad','corart',lambda n:'anterior interventricular' in n);pin('rca','corart',lambda n:'trunk of right' in n);PINS['lv']=proj((64,-150,1222));PINS['rv']=proj((14,-172,1212));PINS['ra']=proj((-24,-140,1232))
elif NAME=='lung':
    glass=mat('glassl','#f2b4ad','#d98a88',26,.2,60,.1,.3,.4,fres=(.1,.75))
    grp('lungs',MT['lung'](),lambda n:'left' in n);grp('lungs',glass,lambda n:'left' not in n)
    grp('bronchi',MT['bronch']());grp('trachea',MT['bronch']());grp('pulart',MT['vein']());grp('pulvein',MT['art']());grp('larynx',MT['cart']());grp('heart',MT['heart']());grp('corart',MT['art']());grp('aorta',MT['art'](),cut=lambda c:c[:,2]>1200);grp('veins',MT['vein'](),cut=lambda c:(c[:,2]>1200)&(c[:,2]<1400))
    go((0,-105,1272),(0,-1,.06),1080,1.6,80)
    pin('trachea','trachea');pin('upper','lungs',lambda n:n=='upper lobe of left lung');pin('lower','lungs',lambda n:n=='lower lobe of left lung');PINS['bronchus']=proj((-30,-100,1262));PINS['vessels']=proj((-72,-110,1215));PINS['alveoli']=proj((-95,-110,1160));PINS['larynx']=proj((0,-125,1420))
elif NAME=='gut':
    for g,m in dict(liver='liver',gallbladder='gall',stomach='stomach',smallint='gut',colon='colon',pancreas='panc',spleen='spleen',esoph='gut').items(): grp(g,MT[m]())
    c=go((0,-120,990),(.1,-1,.04),1500,2.1,80)
    for a,g,p in [('liver','liver',None),('gall','gallbladder',None),('stomach','stomach',None),('esoph','esoph',None),('small','smallint',lambda n:n!='duodenum'),('colon','colon',lambda n:n=='colon')]: pin(a,g,p)
elif NAME=='kidney':
    for g,m in dict(kidneys='kidney',ureters='ureter',bladder='bladder',adrenals='gland',aorta='art',veins='vein').items(): grp(g,MT[m](),cut=lambda c:(c[:,2]>775)&(c[:,2]<1150)&(np.abs(c[:,0])<110))
    grp('skeleton',mat('ghostb','#e6f1ee','#cfe0dc',16,.1,60,0,.5,0,alpha=.16),lambda n:'lumbar' in n or 'sacrum' in n or 'hip' in n or 'eleventh' in n or 'twelfth' in n)
    go((0,-80,962),(.12,-1,.06),1220,1.7,80)
    for a,g,p in [('kidney','kidneys',lambda n:'left' in n),('ureter','ureters',lambda n:'left' in n),('bladder','bladder',None),('adrenal','adrenals',lambda n:'left' in n),('artery','aorta',lambda n:'descending' in n),('vein','veins',lambda n:'inferior vena' in n)]: pin(a,g,p)
elif NAME=='horm':
    grp('pancreas',MT['panc']());grp('adrenals',MT['gland']());pk=mat('pk','#c98f86','#ad6f68',22,.12,80,.15,.36,.4);grp('kidneys',pk);grp('smallint',MT['gut'](),lambda n:n=='duodenum');grp('spleen',MT['spleen']());grp('gallbladder',MT['gall']());band(grp('aorta',MT['art']()),985,1160);band(grp('veins',MT['vein']()),985,1160)
    go((8,-110,1074),(.1,-1,.16),760,1.05,80)
    PINS['head']=proj((-36,-135,1048));
    for a,g,p in [('spleen','spleen',None),('body','pancreas',None),('adrenal','adrenals',lambda n:'left' in n),('duo','smallint',lambda n:n=='duodenum')]: pin(a,g,p)
elif NAME=='muscle':
    z=lambda c:(c[:,2]>1130)
    grp('muscles',MT['muscle'](),lambda n:'aponeurosis' not in n and 'linea' not in n,cut=z);grp('muscles',MT['tendon'](),lambda n:'aponeurosis' in n or 'linea' in n,cut=z);grp('skeleton',MT['bone'](),cut=z);grp('eye',MT['bone']());grp('ear',MT['muscle']());grp('larynx',MT['cart']())
    go((40,-120,1395),(.5,-1,.1),1750,2.2,85)
    for a,p in [('delt',lambda n:'left deltoid' in n),('pec',lambda n:'sternocostal part of left' in n),('scm',lambda n:n=='left sternocleidomastoid'),('masseter',lambda n:'superficial part of left masseter' in n),('trap',lambda n:'descending part of left' in n),('biceps',lambda n:'left biceps' in n),('serratus',lambda n:n=='left serratus anterior'),('orb',lambda n:'left orbicularis oculi' in n)]: pin(a,'muscles',p)
elif NAME=='voice':
    grp('skeleton',MT['bone'](),lambda n:any(q in n for q in['mandible','cervical vertebra','atlas','axis','intervertebral disk','tooth','incisor','molar','canine']),cut=lambda c:c[:,2]>1345)
    cg=mat('cg','#dff0ee','#bcd6d4',26,.05,90,.2,.22,.6,fres=(.45,.95));grp('larynx',cg,lambda n:'thyroid' in n);grp('larynx',MT['bone'](),lambda n:'hyoid' in n);grp('trachea',MT['bronch']());grp('esoph',MT['gut']());thyroid()
    q=lambda n:n.startswith('right') and any(x in n for x in['sternohyoid','thyrohyoid','omohyoid','sternothyroid'])or any(x in n for x in['digastric','mylohyoid','stylohyoid','geniohyoid'])
    grp('muscles',MT['muscle'](),q,cut=lambda c:c[:,2]>1345);grp('aorta',MT['art'](),lambda n:'carotid' in n,cut=lambda c:c[:,2]>1345)
    ep=lambda p:np.maximum(ell(p,(0,-112,1446),(9,3.2,17)),0)-.2
    A('epi',sdf_mesh(lambda p:ell(p,(0,-111,1444),(9,3,17)),(-14,-120,1424),(14,-100,1466),70),'nerve')
    A('fold',sdf_mesh(lambda p:smin(cap(p,(1,-124,1417),(6,-104,1418),2.2),cap(p,(-1,-124,1417),(-6,-104,1418),2.2),.6),(-12,-130,1410),(12,-98,1426),80),'pale')
    A('cric',sdf_mesh(lambda p:np.maximum(np.abs(np.hypot(p[...,0]/1.02,(p[...,1]+106)/1.12)-12)-1.8,np.abs(p[...,2]-1402-(p[...,1]+106)*.32)-5),(-20,-128,1386),(20,-86,1420),90),'cart')
    go((4,-118,1422),(.62,-1,.04),470,.66,80)
    pin('hyoid','larynx',lambda n:'hyoid' in n);pin('cart','larynx',lambda n:'thyroid' in n);PINS['folds']=proj((2,-118,1417));pin('gland',obj='thyroid');pin('trachea','trachea');0;pin('jaw','skeleton',lambda n:n=='mandible')
elif NAME=='hear':
    pass
    o=np.array([70,-90,1512.])
    k=mat('canal','#e9b79a','#d29a7c',20,.1,80,.3,.4,.2,alpha=1);kg=mat('cang','#f2c9b0','#e0aa8c',20,.05,80,.2,.35,.3,fres=(.18,.7))
    A('canal',tube(spline([o+(6,0,0),o+(-6,-1,2),o+(-18,0,0),o+(-27,0,0)],50),np.linspace(6,4.6,50)),kg)
    d=o+(-28,0,0);A('drum',sdf_mesh(lambda p:np.maximum(np.hypot(p[...,1]-d[1],p[...,2]-d[2])-5.6,np.abs(p[...,0]-d[0]-.35*(p[...,2]-d[2])+.12*(5-np.hypot(p[...,1]-d[1],p[...,2]-d[2])))-.35),d-7,d+7,90),'pale')
    A('mal',sdf_mesh(lambda p:smin(cap(p,d+(-.4,-.3,-1.5),d+(-2,-.5,5.5),.55,.8),ell(p,d+(-2.6,-.5,7.6),(1.7,1.5,1.9)),.4),d+(-6,-5,-4),d+(4,5,12),110),'bone')
    A('inc',sdf_mesh(lambda p:smin(smin(ell(p,d+(-5,.3,7.4),(1.9,1.4,1.7)),cap(p,d+(-5.4,.3,7),d+(-7,.3,.6),1,.5),.4),cap(p,d+(-5.4,.6,7.4),d+(-6.5,4,7.8),1,.5),.4),d+(-11,-4,-2),d+(-1,8,12),110),'bone')
    st=d+(-7,.3,.4);A('sta',sdf_mesh(lambda p:np.minimum(np.minimum(cap(p,st,st+(-4,1.6,0),.42),cap(p,st,st+(-4,-1.6,0),.42)),np.maximum(np.hypot((p[...,1]-st[1])/1.9,p[...,2]-st[2])-1.25,np.abs(p[...,0]-st[0]+4.2)-.3)),st+(-6,-4,-3),st+(2,4,3),110),'bone')
    v0=st+(-9,0,.5);lab=mat('lab','#c9b3e8','#9f86cf',26,.08,90,.3,.28,.6)
    A('vest',sdf_mesh(lambda p:ell(p,v0,(4.6,4,4.4)),v0-6,v0+6,60),lab)
    a=np.linspace(0,2*np.pi*2.65,220);R=5.8*np.exp(-a*.085);ax=np.array([-.35,-.85,-.15]);ax/=np.linalg.norm(ax);u=np.cross(ax,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(ax,u);cc=v0+(-7.5,-4,-5.5)
    sp=cc+(R*np.cos(a+2.4))[:,None]*u+(R*np.sin(a+2.4))[:,None]*w+(a*.42)[:,None]*ax;A('coch',tube(sp,np.linspace(2.25,1.15,220),24),lab);A('chook',tube(spline([v0,(v0+sp[0])/2+(0,.6,-.6),sp[0]],20),2.3),lab)
    th=np.linspace(-.35,np.pi+.35,60)
    for e1,e2 in [((-.75,.65,0),(0,0,1.)),((.7,.7,0),(0,0,1.)),((.8,.5,0),(-.45,.85,.25))]:
        e1=np.array(e1)/np.linalg.norm(e1);e2=np.array(e2)/np.linalg.norm(e2);c0=v0+(e2*4.5)+(0,1.5,.8);A('scc',tube(c0+5.6*np.cos(th)[:,None]*e1+6*np.sin(th)[:,None]*e2-e2*1.5,.95,18),lab)
    A('n8',tube(spline([cc+(-1,2,0),cc+(-9,4,1),cc+(-20,5,1),cc+(-30,6,0)],40),np.linspace(1.8,2.6,40)),'nerve')
    for q in range(7): A('nf',tube(spline([cc+rng.normal(0,1.2,3),cc+(-7,4,1)+rng.normal(0,.9,3),cc+(-18,5,1)+rng.normal(0,1.1,3),cc+(-31,6,0)+rng.normal(0,1.2,3)],40),.8),'nerve')
    A('eust',tube(spline([d+(-3,-1,-4.5),d+(-8,-6,-10),d+(-16,-14,-18)],40),np.linspace(1.6,2.3,40)),kg)
    go((38,-94,1511),(.3,-1,.16),190,.3,85)
    for a_,ob in [('drum','drum'),('mal','mal'),('sta','sta'),('coch','coch'),('scc','scc'),('n8','n8'),('eust','eust')]: pin(a_,obj=ob)
    PINS['canal']=proj((56,-92,1512))
elif NAME=='repro':
    fr=lambda p:-(p[...,1]+3)      # keep y>-3 : front opened
    U=lambda p:smin(ell(p,(0,0,2),(27,19,30)),cap(p,(0,0,-22),(0,0,-46),13,12),7)
    cav=lambda p:np.maximum(smin(cap(p,(0,0,16),(0,0,-22),3.2,1.6),smin(cap(p,(0,0,16),(12,0,21),3,1.8),cap(p,(0,0,16),(-12,0,21),3,1.8),2),2),-99)
    ch=lambda p:np.minimum(cav(p),cap(p,(0,0,-22),(0,0,-62),1.5,1.7));L=lambda p:np.minimum(cav(p)-3.6,cap(p,(0,0,-22),(0,0,-50),2.7,2.9))
    lo,hi=(-34,-24,-64),(34,24,40)
    A('myo',sdf_mesh(lambda p:np.maximum(np.maximum(U(p),fr(p)),-L(p)),lo,hi,150),'repro')
    A('endo',sdf_mesh(lambda p:np.maximum(np.maximum(np.maximum(L(p)+.1,fr(p)),-ch(p)),U(p)),lo,hi,170),mat('endo','#b5293a','#8c1a2b',40,.4,90,.2,.3,.6))
    A('vag',sdf_mesh(lambda p:np.maximum(np.maximum(np.maximum(cap(p,(0,2,-50),(0,4,-92),17,14),-cap(p,(0,2,-50),(0,4,-96),13,10)),fr(p)),-(p[...,2]+90)),(-22,-22,-94),(22,24,-28),110),mat('vag','#e9a9a4','#d18a88',24,.3,50,.28,.36,.45))
    for sg in(1,-1):
        P=spline([(sg*x,y,z) for x,y,z in[(20,1,22),(32,2,29),(46,0,31),(60,-2,25),(68,-3,12),(66,-4,3)]],110);r=np.interp(np.linspace(0,1,110),[0,.4,.75,1],[2.4,2.8,4.4,6.2]);A('tube',tube(P,r),'repro')
        for q in range(14):
            an=q/14*2*np.pi;e=P[-1];A('fim',tube(spline([e+(np.cos(an)*4.5,np.sin(an)*4.5,1),e+(np.cos(an)*7,np.sin(an)*7,-4),e+(np.cos(an)*(8+q%3),np.sin(an)*7.5,-10-q%4)],14),np.linspace(1.7,.7,14),10),'repro')
        c=np.array((sg*48,3,2.));fo=[(c+np.array((sg*a,b,z)),r_) for a,b,z,r_ in[(6,-8,4,4.4),(-8,-8,-2,3.2),(-2,-9,-7,2.4),(12,-5,-4,2.6),(-12,-5,4,2.2),(1,-9,7,2)]]
        def ov(p,c=c,fo=fo):
            d=ell(p,c,(18,10.5,12.5))
            for q,r_ in fo: d=smin(d,np.linalg.norm(p-q,axis=-1)-r_,1.0)
            return d
        A('ovary',sdf_mesh(ov,c-(24,18,18),c+(24,18,18),110),'pale');A('lig',tube(spline([(sg*24,3,8),(sg*30,4,5),(sg*33,4,3)],20),2.2),'tendon')
    go((0,0,-24),(.14,-1,.14),520,.9,75)
    PINS.update(ovary=proj((52,-8,2)),tube=proj((46,-3,31)),fim=proj((67,-8,-4)),endo=proj((3.5,-3,4)),myo=proj((-18,-3,2)),cervix=proj((9,-3,-40)),foll=proj((-54,-9,6)))
elif NAME=='male':
    zc=lambda c:(c[:,2]<905)&(c[:,2]>670)
    grp('bladder',MT['bladder']());grp('ureters',MT['ureter'](),cut=zc);grp('prostate',MT['gland'](),lambda n:n=='prostate');grp('prostate',MT['panc'](),lambda n:n!='prostate');grp('testes',MT['tendon'](),lambda n:'testis' in n);grp('testes',MT['repro'](),lambda n:'testis' not in n)
    grp('skeleton',mat('ghostb','#e6f1ee','#cfe0dc',16,.1,60,0,.5,0,alpha=.2),lambda n:'sacrum' in n or 'left hip' in n or 'coccyx' in n)
    go((0,-105,785),(-.95,-.6,.1),900,1.25,80)
    for a,g,p in [('bladder','bladder',None),('prostate','prostate',lambda n:n=='prostate'),('sv','prostate',lambda n:'right seminal' in n),('vas','testes',lambda n:'right deferent' in n),('testis','testes',lambda n:'right testis' in n),('epi','testes',lambda n:'right epididymis' in n)]: pin(a,g,p)
elif NAME=='blood':
    rb=mat('rbc','#c22a24','#a01c1b',5,.05,30,.35,.34,.35,srad=(1,.2,.1));wb=mat('wbc','#efe6f5','#cdbfe0',30,.6,50,.4,.4,.3);pl=mat('plt','#f3dca0','#dcb765',30,.4,60,.35,.4,.3);wall=mat('wall','#d8796c','#b4544d',7,.35,16,.3,.42,.4)
    u=np.linspace(0,1,26);h=.5*np.sqrt(1-u**2)*(.207+2.003*u**2-1.123*u**4)*1.0;prof=np.r_[np.c_[u,h],np.c_[u[::-1][1:],-h[::-1][1:]]]
    K=44;V=[];F=[];n=len(prof)
    for i in range(K):
        a=2*np.pi*i/K;V+=[(r*np.cos(a),r*np.sin(a),z) for r,z in prof]
    for i in range(K):
        for j in range(n-1):a,b=i*n+j,((i+1)%K)*n+j;F+=[[a,b,b+1],[a,b+1,a+1]]
    V=np.array(V)*36;F=np.array(F);u_,inv=np.unique(V.round(4),axis=0,return_inverse=True);V=u_;F=inv.reshape(-1)[F];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])];base=add('r0',V,F,rb);from mathutils import Euler
    P=[];wp=[np.array((62.,20,-14)),np.array((-105.,-150,60))];pp=[np.array(x,float) for x in[(-40,-60,-52),(12,-120,62),(-78,60,-30),(100,-60,-70),(20,40,80)]]
    axis=lambda y:np.array((60*np.sin((y+150)/420),0,38*np.cos((y+100)/380)-30));tries=0
    while len(P)<120 and tries<60000:
        tries+=1;y=rng.uniform(-240,760);r=rng.uniform(0,1)**.6*142;a=rng.uniform(0,6.283);p=np.array((r*np.cos(a),0,r*np.sin(a)))+axis(y);p[1]=y
        if all(np.linalg.norm(p-q)>50 for q in P) and all(np.linalg.norm(p-q)>86 for q in wp) and all(np.linalg.norm(p-q)>45 for q in pp) and not(y<-120 and r<75): P.append(p)
    for i,p in enumerate(P):
        o=base if i==0 else bpy.data.objects.new('r',base.data)
        if i: bpy.context.scene.collection.objects.link(o)
        o.location=Vector(p)*S;o.rotation_euler=Euler(rng.uniform(0,6.28,3));o.scale=(rng.uniform(.92,1.05),)*3
    for q in wp:
        dirs=rng.normal(size=(420,3));dirs/=np.linalg.norm(dirs,axis=1)[:,None]
        def f(p,q=q):
            d=p-q;l=np.linalg.norm(d,axis=-1);n_=d/np.maximum(l,1e-6)[...,None];b=np.zeros(l.shape)
            for k in range(0,420): b=np.maximum(b,np.exp(-((1-n_@dirs[k])*260)))
            return l-(43+5.5*b)
        A('w',sdf_mesh(f,q-54,q+54,84),wb)
    for q in pp:
        sp=rng.normal(size=(9,3));sp/=np.linalg.norm(sp,axis=1)[:,None]
        def f(p,q=q,sp=sp):
            d=ell(p,q,(12,12,7))
            for k in sp:d=smin(d,cap(p,q,q+k*(13+rng.uniform(0,1)*0+4),2.2,.7),2)
            return d
        A('p',sdf_mesh(f,q-22,q+22,64),pl)
    ys=np.linspace(-420,1100,150);cp=np.array([axis(y)+(0,y,0) for y in ys]);K=160;V=[]
    for i,c in enumerate(cp):
        a=np.linspace(0,2*np.pi,K,endpoint=False);rr=190+3.2*np.sin(a*9+ys[i]*.05)*np.sin(ys[i]*.045+a*3)+2*np.sin(a*17-ys[i]*.03);V.append(c+np.c_[rr*np.cos(a),0*a,rr*np.sin(a)])
    V=np.vstack(V);F=[]
    for i in range(len(ys)-1):
        for j in range(K):a,b=i*K+j,i*K+(j+1)%K;F+=[[a,b+K,b],[a,a+K,b+K]]
    add('wall',V,np.array(F),wall)
    s.render.film_transparent=False;c,t=cam((8,200,0),(0.02,-1,.05),620,34);area(c.location+Vector((-.6,-.2,.9)),t,150,1.2,'#fff0e0');area(Vector((.2,7,.4)),c.location,620,2.4,'#ffb59a');area(Vector((-1,2.4,1.2)),Vector((.3,0,0)),160,.8,'#ffd9c4');bpy.context.view_layer.update()
    PINS.update(wbc=(11,33),plt=(36,72.5),wall=(94,12),rbc=(65,77))
if NAME in('eye','skin','bone','bone2','immune','immune2'): exec(open('new.py').read())
suf='' if SPP>30 else '_t'
render(f'{WORK}anat/out/p_{NAME}{suf}.png');json.dump(PINS,open(f'{WORK}anat/out/p_{NAME}{suf}.json','w'));print(PINS)
