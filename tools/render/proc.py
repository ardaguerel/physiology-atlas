"""Parts the scan set lacks, modelled by hand: thyroid gland, inner ear, tongue, vocal folds, uterus and ovaries, nephron, sarcomere."""
import numpy as np, trimesh
from skimage.measure import marching_cubes
def sdf_mesh(f,lo,hi,n=110):
    lo,hi=np.array(lo,float),np.array(hi,float);h=(hi-lo).max()/n;ax=[np.arange(l,u+h,h) for l,u in zip(lo,hi)]
    X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);v,fa,_,_=marching_cubes(f(X),0);return v*h+lo,fa[:,::-1]
smin=lambda a,b,k:-np.log(np.exp(-a/k)+np.exp(-b/k))*k
def ell(p,c,r): q=(p-np.array(c))/np.array(r);l=np.linalg.norm(q,axis=-1);return (l-1)*min(r)
def cap(p,a,b,r0,r1=None):
    a,b=np.array(a,float),np.array(b,float);r1=r0 if r1 is None else r1;t=np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1);return np.linalg.norm(p-(a+t[...,None]*(b-a)),axis=-1)-(r0+(r1-r0)*t)
def tube(P,r,k=20):
    P=np.asarray(P,float);n=len(P);r=np.broadcast_to(r,n);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
    u=np.cross(T[0],[0,0,1.]);u=u if np.linalg.norm(u)>.1 else np.cross(T[0],[1.,0,0]);u/=np.linalg.norm(u);V=[]
    for i in range(n):
        u=u-T[i]*(u@T[i]);u/=np.linalg.norm(u);w=np.cross(T[i],u);a=np.linspace(0,2*np.pi,k,endpoint=False);V.append(P[i]+r[i]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w))
    V=np.vstack(V);F=[]
    for i in range(n-1):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;F+=[[a,b,b+k],[a,b+k,a+k]]
    c0,c1=len(V),len(V)+1;V=np.vstack([V,P[0],P[-1]]);F+=[[c0,(j+1)%k,j] for j in range(k)]+[[c1,(n-1)*k+j,(n-1)*k+(j+1)%k] for j in range(k)]
    return V,np.array(F)
def spline(pts,n=120):
    from scipy.interpolate import CubicSpline
    p=np.array(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(t,p)(np.linspace(0,t[-1],n))
