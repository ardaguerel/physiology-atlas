"""Light meshes for the browser: quantised, with baked ambient occlusion."""
import json,sys,base64
from groups import *
import numpy as np,trimesh,fast_simplification as fs
sys.path.insert(0,'.')
L={ # layer: {name:(group,system,material,target tris, keep)}
'organs':[('cortex','nerve','brain',34000),('cerebellum','nerve','brain2',9000),('brainstem','nerve','white',4000),
 ('ear','hear','skin2',5000),('eye',None,'eye',2500),('larynx','voice','cart',7000),('trachea','lung','bronch',5000),
 ('lungs','lung','lung',26000),('heart','heart','heart',18000),('corart','heart','art',7000),('corvein','heart','vein',5000),
 ('pulart','heart','vein',9000),('pulvein','heart','art',7000),('aorta','blood','art',14000),('veins','blood','vein',10000),('spleen','blood','spleen',3000),
 ('esoph','gut','gut',1500),('stomach','gut','stomach',5000),('liver','gut','liver',8000),('gallbladder','gut','gall',2000),('smallint','gut','gut',30000),('colon','gut','colon',22000),
 ('pancreas','horm','panc',5000),('adrenals','horm','gland',4000),('pituitary','horm','gland',1200),('thymus',None,None,0),
 ('kidneys','kidney','kidney',8000),('ureters','kidney','ureter',2500),('bladder','kidney','bladder',2500),('testes','repro','pale',3000),('prostate','repro','repro',2500)],
'bones':[('skeleton',None,'bone',120000)],'muscles':[('muscles','muscle','muscle',150000)],'skin':[('skin',None,'skin',60000)]}
ZMIN=600
def load(g):
    z=np.load('mesh/'+g+'.npz',allow_pickle=True);return z['v'],z['f'],z['i'],[str(x) for x in z['names']]
def simp(v,f,t):
    m=trimesh.Trimesh(v,f,process=True);m.merge_vertices(digits_vertex=3);v,f=np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.int32)
    return fs.simplify(v,f,target_reduction=max(0,1-t/len(f))) if len(f)>t else (v,f)
def ao(v,n,scene,R=60,K=48):
    rng=np.random.default_rng(1);d=rng.normal(size=(K,3));d/=np.linalg.norm(d,axis=1)[:,None];occ=np.zeros(len(v))
    for q in d:
        D=q+n*1.0;D/=np.linalg.norm(D,axis=1)[:,None]+1e-9;o=v+n*.6
        loc,ri,_=scene.ray.intersects_location(o,D,multiple_hits=False);h=np.zeros(len(v));h[ri]=np.clip(1-np.linalg.norm(loc-o[ri],axis=1)/R,0,1);occ+=h
    return np.clip(1-occ/K*1.25,0.08,1)
def remesh(v,f,t):
    from scipy import ndimage as nd;from skimage.measure import marching_cubes as mc
    h=2.5;lo=np.array([v[:,0].min()-15,v[:,1].min()-15,ZMIN-20.]);f=f[v[f].mean(1)[:,2]>ZMIN-25];T=v[f];rng=np.random.default_rng(0)
    ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2;N=int(ar.sum()/(h*h)*14);w=rng.choice(len(f),N,p=ar/ar.sum());a,b=rng.random((2,N));q=a+b>1;a[q]=1-a[q];b[q]=1-b[q]
    P=T[w,0]+(T[w,1]-T[w,0])*a[:,None]+(T[w,2]-T[w,0])*b[:,None];g=np.floor((P-lo)/h).astype(int);sh=np.ceil((v.max(0)+15-lo)/h).astype(int);g=g[((g>=0)&(g<sh)).all(1)]
    G=np.zeros(sh,bool);G[tuple(g.T)]=1;G[:,:,:3]=G[:,:,3:4]|G[:,:,:3];
    for z in range(sh[2]): G[:,:,z]=nd.binary_fill_holes(G[:,:,z])
    G=nd.binary_opening(G);F=nd.gaussian_filter(G.astype(np.float32),1.5);vv,ff,_,_=mc(F,.5);vv=vv*h+lo+h/2;vv=vv.astype(np.float32);c=vv[ff].mean(1);ff=ff[c[:,2]>ZMIN]
    return simp(vv,ff,t)
out={}
for lay,items in [('skin',L['skin'])]:
    P=[]
    for g,sys_,m,t in items:
        if not t: continue
        v,f,i,nm=load(g);c=v[f].mean(1);k=(c[:,2]>ZMIN)
        if lay in('muscles','bones'): 
            VV=[];FF=[];n=0;tot=k.sum()
            for a in np.unique(i[k]):
                q=f[k&(i==a)];u,inv=np.unique(q,return_inverse=True);vv,ff=simp(v[u],inv.reshape(-1,3),max(60,int(t*len(q)/tot)));VV.append(vv);FF.append(ff+n);n+=len(vv)
            v,f=np.vstack(VV),np.vstack(FF)
        else:
            v,f=remesh(v,f,t)
        P.append(dict(g=g,s=sys_,m=m,v=v,f=f))
    if lay=='organs':
        from proc import *
        th=lambda p:smin(smin(cap(p,(17,-106,1392),(15,-108,1424),9.5,6.5),cap(p,(-17,-106,1392),(-15,-108,1424),9.5,6.5),2.5),cap(p,(-13,-119,1398),(13,-119,1398),5.5),3)
        v,f=sdf_mesh(th,(-32,-130,1376),(32,-90,1438),60);v,f=simp(v.astype(np.float32),f,3000);P.append(dict(g='thyroid',s='horm',m='gland',v=v,f=f))
    sc=trimesh.util.concatenate([trimesh.Trimesh(p['v'],p['f'],process=False) for p in P])
    for p in P:
        m=trimesh.Trimesh(p['v'],p['f'],process=False);n=np.asarray(m.vertex_normals);p['ao']=ao(p['v'],n,sc) if lay!='skin' else np.ones(len(p['v']));p['n']=n
    out[lay]=P;print(lay,sum(len(p['v']) for p in P),sum(len(p['f']) for p in P),flush=True)
lo=np.array([-335,-245,ZMIN-10.]);hi=np.array([335,60,1650.]);
for lay,P in out.items():
    blob=b'';meta=[]
    for p in P:
        v=np.round((p['v']-lo)/(hi-lo)*65535).clip(0,65535).astype('<u2');n=np.round(p['n']*127).clip(-127,127).astype('i1');a=np.round(p['ao']*127).astype('i1')[:,None]
        big=len(v)>65535;f=p['f'].astype('<u4' if big else '<u2')
        r=[]
        for x in(v.tobytes(),np.hstack([n,a]).tobytes(),f.tobytes()):
            blob+=b'\0'*((4-len(blob)%4)%4);r.append(len(blob));blob+=x
        meta.append([p['g'],p['s'],p['m'],len(v),len(f),int(big),*r])
    open(f'web/{lay}.bin','wb').write(blob);json.dump(dict(lo=lo.tolist(),hi=hi.tolist(),parts=meta),open(f'web/{lay}.json','w'));print(lay,len(blob)//1024,'KB')
