import sys,numpy as np,trimesh,fast_simplification as fs,time
from groups import *
# hi-res meshes for path tracing, one npz per group (parts kept as id per face)
HI={'cortex':700000,'cerebellum':250000,'brainstem':160000,'deepbrain':200000,'lungs':400000,'heart':330000,'valves':100000,'bronchi':115000,'pulart':116000,'pulvein':72000,'skeleton':1100000,'muscles':1500000,'skin':300000,'thymus':60000,'diaphragm':100000}
only=sys.argv[1:]
for g,parts in G.items():
    if only and g not in only: continue
    V=[];F=[];I=[];n=0;tot=sum(os.path.getsize(D+'stl/'+a+'.stl')//50 for a,_ in parts)
    tgt=HI.get(g,10**9);r=min(1,tgt/tot)
    for i,(a,b) in enumerate(parts):
        m=trimesh.load(D+'stl/'+a+'.stl',process=True)
        v,f=np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.int32)
        if r<.95 and len(f)>400: v,f=fs.simplify(v,f,target_reduction=1-r)
        V.append(v);F.append(f+n);I.append(np.full(len(f),i,np.int16));n+=len(v)
    V=np.vstack(V);F=np.vstack(F);I=np.concatenate(I)
    np.savez('mesh/'+g+'.npz',v=V,f=F,i=I,names=[b for _,b in parts]);print(g,len(V),len(F),flush=True)
