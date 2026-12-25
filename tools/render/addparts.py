import os;WORK=os.environ.get('ATLAS_WORK','./')
import json,base64,numpy as np,trimesh,fast_simplification as fs
from proc import *
W=WORK+'atlas/organs.mesh.json';j=json.load(open(WORK+'old/organs.json'));blob=bytearray(open(WORK+'old/organs.bin','rb').read());lo,hi=np.array(j['lo']),np.array(j['hi'])
for p in j['parts']:
    if p[0]=='spleen':p[1]='immune'
    if p[0]=='eye':p[1]='vision'
def put(g,sy,m,v,f,ao=.9):
    t=trimesh.Trimesh(v,f,process=True);v,f=np.asarray(t.vertices),np.asarray(t.faces);n=np.asarray(t.vertex_normals)
    a=np.full((len(v),1),int(ao*127),'i1');V=np.round((v-lo)/(hi-lo)*65535).clip(0,65535).astype('<u2');N=np.round(n*127).clip(-127,127).astype('i1');big=len(v)>65535;r=[]
    for x in(V.tobytes(),np.hstack([N,a]).tobytes(),f.astype('<u4' if big else '<u2').tobytes()):
        while len(blob)%4:blob.append(0)
        r.append(len(blob));blob.extend(x)
    j['parts'].append([g,sy,m,len(v),len(f),int(big),*r]);print(g,len(v),len(f))
z=np.load('mesh/thymus.npz',allow_pickle=True);t=trimesh.Trimesh(z['v'],z['f'],process=True);t.merge_vertices(digits_vertex=3);v,f=fs.simplify(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.int32),target_reduction=max(0,1-4000/len(t.faces)));put('thymus','immune','thymus',v,f)
rng=np.random.default_rng(4);Vs=[];Fs=[];n=0
def app(v,f):
    global n
    Vs.append(v);Fs.append(np.asarray(f)+n);n+=len(v)
ch=[[(-46,-92,1462),(-42,-96,1436),(-36,-92,1408),(-30,-88,1384)],[(-150,-52,1290),(-132,-58,1312),(-112,-64,1334),(-86,-74,1352),(-40,-84,1372)],[(-92,-96,898),(-70,-100,912),(-50,-88,950),(-30,-62,1000),(-14,-50,1050),(-6,-46,1110),(-4,-40,1190),(6,-50,1290),(22,-76,1372)]]
s=trimesh.creation.icosphere(subdivisions=2)
for sg in(1,-1):
    for C in ch:
        Q=np.array(C,float);Q[:,0]*=sg;R=spline(Q,60);app(*tube(R,1.7,7))
        for t_ in np.linspace(.03,.93,9 if len(C)>5 else 6):app(np.asarray(s.vertices)*(6.2,5.2,8.6)+R[int(t_*59)]+rng.normal(0,2,3)+(sg*-2,-3,0),s.faces)
v,f=np.vstack(Vs),np.vstack(Fs);k=v[:,2]>600;put('nodes','immune','node',v,f)
j['b64']=base64.b64encode(bytes(blob)).decode();json.dump(j,open(W,'w'),separators=(',',':'))
