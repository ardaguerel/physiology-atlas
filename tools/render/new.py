mx,mn=np.maximum,np.minimum
def G(n,f,lo,hi,m,k=140): return A(n,sdf_mesh(f,lo,hi,k),m)
def unit(v): v=np.array(v,float);return v/np.linalg.norm(v)
if NAME=='eye':
    front=lambda d,p,e=0.: mx(d,-p[...,1]+e)
    rr=lambda p:np.linalg.norm(p,axis=-1); ax=lambda p:np.hypot(p[...,1],p[...,2])
    dd=lambda a:np.array([np.cos(np.radians(a)),0,np.sin(np.radians(a))]); disc,fov=dd(-15)*54,dd(5)*54
    scl=mat('scl','#efe9df','#d9cdbf',14,.08,60,.25,.4,.4);cho=mat('cho','#7a2f2a','#4c1a1c',24,.2,70,.2,.45,.3);ret=mat('ret','#e2805a','#cc6040',12,.05,50,.35,.36,.5)
    cor=mat('cor','#d6eef2','#d6eef2',10,0,None,0,.04,.9,fres=(.10,.75));lens=mat('lens','#f3e3b0','#e4c987',5,.02,20,.5,.12,.9,alpha=.86);iris=mat('iris','#6f8f86','#2f4f55',40,.5,60,.15,.42,.4);cil=mat('cil','#8c3c36','#5e2325',40,.4,70,.2,.42,.35)
    hole=lambda p:mx(ax(p)-29.5,p[...,0]);nerve=lambda p,r:cap(p,disc*.97,disc*1.9,r)
    G('sclera',lambda p:front(mx(mx(np.abs(rr(p)-58.6)-1.7,-hole(p)),-nerve(p,7.5)),p),(-64,-1,-64),(64,64,64),scl,190)
    G('choroid',lambda p:front(mx(mx(np.abs(rr(p)-56)-.95,-p[...,0]-46),-nerve(p,7)),p),(-62,-1,-62),(62,62,62),cho,190)
    pit=lambda p:np.linalg.norm(p-fov,axis=-1)
    G('retina',lambda p:front(mx(mx(np.abs(rr(p)-54.1+0*p[...,0]+.55*np.exp(-(pit(p)/3.2)**2))-1.05+.55*np.exp(-(pit(p)/3.2)**2),-p[...,0]-30),-nerve(p,3.0)),p),(-62,-1,-62),(62,62,62),ret,210)
    cc=np.array([-24.,0,0]);G('cornea',lambda p:front(mx(np.abs(np.linalg.norm(p-cc,axis=-1)-38.2)-1.4,p[...,0]+48.5),p,-20),(-66,-34,-34),(-46,34,34),cor,130)
    G('corneacut',lambda p:mx(front(mx(np.abs(np.linalg.norm(p-cc,axis=-1)-38.2)-1.4,p[...,0]+48.5),p),p[...,1]-.7),(-66,-1,-34),(-46,3,34),mat('corc','#cfe6ea','#a9cdd4',20,.02,40,.4,.2,.8),150)
    irx=lambda p:p[...,0]+44.5-.10*(28-ax(p))
    G('iris',lambda p:front(mx(mx(np.abs(irx(p))-1.1-.35*np.sin(np.arctan2(p[...,2],p[...,1])*46)*np.clip((ax(p)-10)/10,0,1),ax(p)-29.5),10-ax(p)),p),(-52,-1,-32),(-38,32,32),iris,150)
    th=lambda p:np.arctan2(p[...,2],p[...,1])
    G('ciliary',lambda p:front(np.hypot((p[...,0]+38)/1.5,ax(p)-31.5-.12*(p[...,0]+38))-4.4-.9*np.sin(th(p)*34),p),(-50,-1,-42),(-26,42,42),cil,170)
    G('lens',lambda p:front(np.linalg.norm(np.stack([(p[...,0]+34)/np.where(p[...,0]<-34,8.2,10.5),p[...,1]/21,p[...,2]/21],-1),axis=-1)*9-9,p),(-46,-1,-23),(-20,23,23),lens,130)
    for a in np.linspace(-88,88,34):
        c,s_=np.cos(np.radians(a)),np.sin(np.radians(a));q=lambda x,r:np.array([x,abs(r*c)+.3,r*s_])
        for x0 in(-37.5,-31): A('zon',tube([q(-37,27.6),q(x0,20.6)],.22,6),'tendon')
    A('nerve',sdf_mesh(lambda p:front(mx(cap(p,disc*1.03,disc*1.95,7.4),-(p@unit(disc)-54)),p),(40,-1,-46),(112,14,4),150),'nerve');G('sheath',lambda p:front(mx(mx(np.abs(cap(p,disc*1.05,disc*1.95,8.6))-1.0,-(p@unit(disc)-58)),p@unit(disc)-103),p),(44,-1,-48),(114,16,6),scl,150)
    G('cup',lambda p:front(mx(np.linalg.norm(p-disc*.985,axis=-1)-5.2,-(p@unit(disc)-52.6)),p),disc-(9,9,9),disc+(9,9,9),mat('cup','#f6d9a6','#e8b878',20,.05,50,.3,.4,.4),70)
    e1=unit(disc)
    for j,(a0,b0,m,r) in enumerate([(62,20,'art',.75),(48,34,'vein',.95),(118,16,'art',.7),(130,30,'vein',.9),(84,8,'art',.55),(20,16,'vein',.8),(158,12,'art',.6)]):
        u=unit(np.cross(e1,[0,1.,0]));u=-u if u[2]<0 else u;w=np.array([0,1.,0]);d=np.cos(np.radians(a0))*u+np.sin(np.radians(a0))*w
        def on(t,off=0):
            v=np.cos(t)*e1+np.sin(t)*unit(d+off*np.cross(e1,d));return v*52.4
        P=np.array([on(t,.35*np.sin(t*2.2+j)) for t in np.linspace(.03,1.55,60)]);P[:,1]=mx(P[:,1],.4);A('rv',tube(P,np.linspace(r,.25,60),12),m)
        for k,sg in((14,1),(24,-1),(34,1)):
            Q=[P[k]];h=unit(P[k+1]-P[k]);sd=np.cross(unit(P[k]),h)*sg
            for i in range(26):
                h=unit(h+sd*.07*(1-i/40));Q.append(unit(Q[-1]+h*1.0)*52.4)
            Q=np.array(Q);Q=Q[Q[:,1]>.3]
            if len(Q)>5: A('rb',tube(Q,np.linspace(r*.55,.16,len(Q)),8),m)
    G('mac',lambda p:front(mx(np.linalg.norm((p-fov*.985)/(1,1,1.0),axis=-1)-7.5,np.abs(rr(p)-52.9)-.35),p),fov-10,fov+10,mat('mac','#b5562c','#8f3d1e',30,.05,60,.35,.4,.5),70)
    for s_ in(1,-1):
        Pm=spline([(-30,14,s_*53),(-8,15,s_*62.5),(24,15,s_*63),(60,14,s_*52),(100,12,s_*30-10)],90)
        A('rect',sdf_mesh(lambda p,Pm=Pm:np.min([np.linalg.norm((p-c)/(1,2.6,.7),axis=-1) for c in Pm],0)-5.0+.5*np.cos(p[...,1]*2.2),(-40,-8,min(s_*20,s_*74)-(12 if s_>0 else 0)),(104,40,max(s_*20,s_*74)+(0 if s_>0 else 12)),100),'muscle')
    go((14,0,0),(-.18,-1,.16),430,.78,75,1.0)
    P_=lambda *q:proj(q)
    PINS.update(cornea=P_(-61.5,0,8),pupil=P_(-45,2,0),iris=P_(-44,0,19),lens=P_(-33,0,-6),ciliary=P_(-38,0,-32),drain=P_(-47.5,0,28),fovea=proj(fov*.97),disc=proj(disc*.97),retina=proj(dd(48)*53.4),nerve=proj(disc*1.6))
elif NAME=='skin':
    X,Y,Z0,Z1=62,30,-58,40
    n3=lambda x,y,a,b=0:np.sin(x*a+b)*np.cos(y*a*1.13+b*1.7)
    top=lambda x,y:Z1+.9*n3(x,y,.23)+.5*n3(x,y,.51,2)-.9*np.exp(-(((x*.9+y*.4+6)%19-9.5)/1.1)**2)
    epi=lambda x,y:Z1-6-0*x; pap=lambda x,y:Z1-11.5+3.6*np.sin(x*.62)*np.cos(y*.55); dh=lambda x,y:-22+3.5*np.sin(x*.12+1)+2*np.cos(y*.2)
    box=lambda p:mx(np.abs(p[...,0])-X,np.abs(p[...,1])-Y)
    lay=lambda hi,lo:(lambda p:mx(mx(box(p),p[...,2]-hi(p[...,0],p[...,1])),lo(p[...,0],p[...,1])-p[...,2]))
    lo,hi=(-X-1,-Y-1,Z0-2),(X+1,Y+1,Z1+4)
    G('corneum',lay(top,lambda x,y:top(x,y)-3.2),(lo[0],lo[1],25),hi,mat('cn','#f0cfae','#dcb088',10,.3,70,.4,.5,.15),210)
    G('epid',lay(lambda x,y:top(x,y)-3.2,pap),(lo[0],lo[1],20),hi,mat('ep','#d98f78','#c26a58',60,.35,90,.35,.45,.25),210)
    G('derm',lay(pap,dh),(lo[0],lo[1],-32),(hi[0],hi[1],36),mat('dm','#f0b3a4','#dd8d80',16,.55,34,.4,.48,.2),190)
    c=[];r_=[]
    for x in np.arange(-X,X+1,15):
        for y in(-Y+4,-6,12):
            for z in np.arange(-54,-22,12.5): c.append((x+rng.uniform(-4,4),y+rng.uniform(-3,3),z+rng.uniform(-3,3)));r_.append(rng.uniform(8,10.5))
    c=np.array(c);r_=np.array(r_)
    G('fat',lambda p:mx(mx(mn(np.min([np.linalg.norm(p-a,axis=-1)-b for a,b in zip(c,r_)],0),np.abs(p[...,1]-4)-26.4),mx(box(p),p[...,2]-dh(p[...,0],p[...,1])+.8)),Z0-p[...,2]),lo,(hi[0],hi[1],-14),mat('ft','#f6cf62','#e2a93a',8,.12,30,.45,.32,.55),170)
    F=-Y-.6; cl=lambda d,p:mx(d,-(p[...,1]-F+7))
    hx=-26.;H0=np.array([hx,F,-14.]);tp=np.array([hx+13,F,46.]);hd=unit(tp-H0)
    G('foll',lambda p:mn(mx(cap(p,H0,H0+hd*52,4.6,3.4),0*p[...,0]-9),ell(p,H0-hd*1,(6.2,6.2,7.2))),(-46,F-9,-26),(4,F+9,42),mat('fo','#c9705f','#a84f44',40,.3,70,.3,.45,.3),120)
    A('hair',tube(spline([H0+(0,-4.2,3),H0+hd*30+(0,-3.6,0),H0+hd*62+(0,-3,0),H0+hd*88+(5,-2,1),H0+hd*112+(15,0,0)],80),np.linspace(1.9,.8,80),16),mat('hr','#4a2c1c','#2e1a10',30,.2,120,.05,.35,.5))
    sb=H0+hd*30+(8.5,-2,0);bl_=[sb+(0,0,0),sb+(5,0,4),sb+(4.5,-1,-4),sb+(-1,-1,5.5),sb+(8,0,0)]
    G('seb',lambda p:-np.log(np.sum([np.exp(-(np.linalg.norm(p-b,axis=-1)-4)/.8) for b in bl_],0))*.8,sb-13,sb+15,mat('sb','#f3d58e','#e0b45e',50,.3,60,.4,.35,.5),90)
    A('arr',tube(spline([H0+hd*14+(4,-1,0),H0+hd*24+(18,-1,2),(hx+38,F-1,27)],40),np.linspace(1.9,1.3,40),14),'muscle')
    gx=24.;t=np.linspace(0,1,260);g0=np.array([gx,F-2.5,-20.]);pt=g0+np.c_[8.2*np.sin(t*31)*(.55+.45*np.sin(t*7)),3.2*np.cos(t*23),7.0*np.cos(t*27+.6)*(.6+.4*np.cos(t*5))]
    sw=mat('sw','#e7a3b8','#cf7f9a',50,.15,60,.35,.32,.55);A('glo',tube(pt,1.75,14),sw)
    tz=np.linspace(-13,Z1+.6,170);A('duct',tube(np.c_[gx+1.4*np.sin(tz*.55)*(1+(tz>28)*.9),0*tz+F-1.5+.8*np.cos(tz*.55),tz],1.15,12),sw)
    for m,z,off in(('art',-24,0),('vein',-28.5,1.6)):
        A('ves',tube(spline([(-X-0,F-1.5-off*.3,z),(-30,F-2.2,z+3),(0,F-2,z-1.5),(34,F-2.6,z-6),(X,F-1.6,z-3)],120),1.9 if m=='art' else 2.4,16),m)
        for x0 in(-46,-8,46): A('vb',tube(spline([(x0,F-2,z+(1 if m=='art' else 2)),(x0+2+off,F-1.8,-4),(x0+1+off*1.6,F-1.6,14),(x0+off*1.6,F-1.2,22)],60),np.linspace(1.4,.75,60),12),m)
    for x0 in np.arange(-60,60,10.13):
        zt=pap(x0+2.5,F);A('cap',tube(spline([(x0+.9,F-.8,19.5),(x0+1.6,F-1,zt-4),(x0+2.5,F-1.1,zt-1.4),(x0+3.4,F-1,zt-4),(x0+4.1,F-.8,19.5)],40),.5,8),'art' if int(x0)%2 else 'vein')
    A('plex',tube(np.c_[np.linspace(-X,X,90),0*np.linspace(0,1,90)+F-.9,19.2+.8*np.sin(np.linspace(0,14,90))],.85,10),'art');A('plex2',tube(np.c_[np.linspace(-X,X,90),0*np.linspace(0,1,90)+F-.9,17+.8*np.cos(np.linspace(0,12,90))],1.0,10),'vein')
    mc=np.array([6.5,F-1.2,24.5]);G('meis',lambda p:ell(p,mc,(3.1,2.6,5.0))+.32*np.sin(p[...,2]*4.2+p[...,0]*.8),mc-7,mc+7,mat('ms','#f7e6a8','#e8c86a',50,.05,60,.4,.32,.6),110)
    pc=np.array([-2,F-1.5,-39.]);
    for i,(k,co_) in enumerate(((1,'#f3dcb8'),(.86,'#d9a871'),(.73,'#f3dcb8'),(.6,'#d9a871'),(.47,'#f3dcb8'),(.33,'#d9a871'),(.17,'#fff3c4'))):
        G(f'pac{i}',lambda p,k=k,i=i:mx(ell(p,pc,(10.5*k,8*k,7.4*k)),(F-3.1-.25*i)-p[...,1]),pc-12,pc+12,mat(f'pa{i}',co_,co_,40,.05,60,.35,.4,.4),90)
    A('pn',tube(spline([pc+(9,-1.4,0),pc+(20,-1,-3),pc+(42,0,-4),(X,F-1,-46)],60),1.2,12),'nerve');A('mn',tube(spline([mc+(0,0,-4),mc+(2,0,-14),mc+(6,0,-36),pc+(20,-1,-3)],70),np.linspace(.6,1,70),10),'nerve')
    for x0 in(-40,-37.5,40,42.4,44.8):
        z_=pap(x0,F)+1.0;G('merk',lambda p,q=np.array([x0,F-.9,z_]):ell(p,q,(1.25,1,.95)),(x0-2,F-3,z_-2),(x0+2,F+1,z_+2),mat('mk','#fff0a0','#ffd84d',30,0,None,.3,.3,.6),40)
        A('mkn',tube(spline([(x0,F-.9,z_-.8),(x0+.4,F-1,z_-7),(x0*.96,F-1,8)],30),.38,8),'nerve')
    for x0 in(12.5,15.8,53,-52): A('fne',tube(spline([(x0,F-1,-2),(x0+1,F-1,14),(x0-.6,F-.9,26),(x0+.8,F-.8,33)],50),np.linspace(.6,.2,50),8),'nerve')
    go((0,-10,2),(-.30,-1,.40),450,.86,75,.8)
    PINS.update(corneum=proj((-8,F,38.5)),basale=proj((-43,F,30.5)),dermis=proj((-44,F,4)),fat=proj((40,F,-38)),sweat=proj((gx,F-4,-20)),merkel=proj((42.4,F,29.6)),meissner=proj(mc+(0,-2.6,0)),pacini=proj(pc+(0,-3,0)),hair=proj(H0+hd*45+(0,-4,0)))
elif NAME=='bone':
    from scipy import ndimage as nd
    z=np.load(M+'skeleton.npz',allow_pickle=True);nm=[str(x) for x in z['names']];k=nm.index('left femur');f=z['f'][z['i']==k];u,inv=np.unique(f,return_inverse=True);v=z['v'][u].astype(float);f=inv.reshape(-1,3);zt=v[:,2].max();h=.62
    keep=v[f][:,:,2].max(1)>zt-150;T=v[f[keep]];lo=v[np.unique(f[keep])].min(0)-6;lo[2]=zt-140;hi=v[np.unique(f[keep])].max(0)+6;sh=np.ceil((hi-lo)/h).astype(int)
    ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2;N=int(ar.sum()/(h*h)*16);w_=rng.choice(len(T),N,p=ar/ar.sum());a,b=rng.random((2,N));q=a+b>1;a[q]=1-a[q];b[q]=1-b[q];P=T[w_,0]+(T[w_,1]-T[w_,0])*a[:,None]+(T[w_,2]-T[w_,0])*b[:,None]
    g=np.floor((P-lo)/h).astype(int);g=g[((g>=0)&(g<sh)).all(1)];B=np.zeros(sh,bool);B[tuple(g.T)]=1
    for i in range(sh[2]): B[:,:,i]=nd.binary_fill_holes(nd.binary_closing(B[:,:,i],iterations=2))
    D=nd.distance_transform_edt(B)*h-nd.distance_transform_edt(~B)*h;D=nd.gaussian_filter(D,1.1)
    ax_=[lo[i]+np.arange(sh[i])*h for i in range(3)];XX,YY,ZZ=np.meshgrid(*ax_,indexing='ij');dz=zt-ZZ
    c0=np.clip((dz-40)/55,0,1);cort=1.5+4.2*c0
    q_=np.random.default_rng(3).normal(size=tuple(sh)).astype(np.float32);F1=nd.gaussian_filter(q_,2.1)/1;F2=nd.gaussian_filter(q_,3.6);bp=F1/F1.std()-.9*F2/F2.std();bp/=bp.std();stress=.35*np.sin((XX*.8+ZZ*.62)*2*np.pi/7.5)
    thick=.50-.62*np.clip((dz-55)/42,0,1);trab=np.abs(bp+stress)-thick
    yc=np.median(v[v[:,2]>zt-45][:,1]);yc2=np.median(v[np.abs(v[:,2]-zt+120)<8][:,1]);pl=YY-(yc+(yc2-yc)*np.clip((zt-20-ZZ)/100,0,1))
    from skimage.measure import marching_cubes as mc
    def put(n,F_,m):
        V,Fa,_,_=mc(nd.gaussian_filter(F_,.45),0);add(n,V*h+lo,Fa[:,::-1],m)
    shell=mx(-D,D-cort);put('cort',mx(shell,-pl),mat('ct','#f1e4c8','#dcc79d',10,.15,60,.25,.45,.2))
    put('trab',mx(mx(-(D-cort+.6),trab),-pl),mat('tb','#ecd9b2','#d2b27c',20,.2,70,.25,.5,.15))
    put('marrow',mx(-(D-cort),-(pl-3.2)),mat('mw','#a8342c','#6d1c1a',14,.35,40,.3,.4,.4))
    cv=mx(-(D-cort),-(pl-.8));put('ymar',mx(cv,-(dz-92+2*np.sin(XX*.21+1))),mat('ym','#edbf55','#cf9434',16,.3,40,.35,.38,.45))
    c_=np.array([(lo[0]+hi[0])/2,yc,zt-66]);go(c_,(.12,-1,.10),470,.86,75,1.0);sg=1
    hd=v[v[:,2]>zt-30].mean(0);L_=lambda x,zz:proj((x,yc-1,zz))
    PINS.update(head=L_(hd[0],zt-22),bbox=[float(x) for x in np.r_[lo,hi,yc,yc2,zt]])
elif NAME=='bone2':
    surf=lambda x,y:14+4*np.sin(x*.03+.6)+1.2*np.sin(x*.11)*np.cos(y*.09)-15*np.exp(-(((x+42)/25)**2+((y+4)/30)**2)**1.6)
    bx=lambda p:mx(np.abs(p[...,0])-92,np.abs(p[...,1])-34)
    osx=lambda x:4.6*np.clip((x+4)/16,0,1)*np.clip((86-x)/30,0,1)
    G('mat',lambda p:mx(mx(bx(p),p[...,2]-surf(p[...,0],p[...,1])),-46-p[...,2])+.22*np.sin((p[...,2]-.12*surf(p[...,0],p[...,1])*2)*1.25),(-94,-36,-48),(94,36,24),mat('bm','#f0dfb9','#d8bd87',10,.25,60,.25,.5,.2),210)
    G('osteoid',lambda p:mx(mx(bx(p)-.6,p[...,2]-surf(p[...,0],p[...,1])-osx(p[...,0])),surf(p[...,0],p[...,1])-.5-p[...,2]),(-8,-36,4),(94,36,28),mat('od','#f2a9a0','#e08a86',20,.2,60,.4,.4,.4),170)
    occ=np.array([-42.,-8,14.]);dr=rng.normal(size=(60,3));dr/=np.linalg.norm(dr,axis=1)[:,None]
    ocm=mat('ocl','#c76a9a','#a34a7c',12,.35,40,.45,.32,.6,alpha=.72);nu=mat('nuc','#5a2a78','#3d1a58',16,.2,40,.2,.35,.5)
    def fo(p):
        e=ell(p,occ+(0,0,4),(27,21,14))-1.1*np.sin(p[...,0]*.45)*np.sin(p[...,1]*.5);e=smin(e,ell(p,occ+(15,-4,2),(15,14,9)),4);e=smin(e,ell(p,occ+(-16,2,0),(14,13,9)),4)
        return mx(e,surf(p[...,0],p[...,1])+.6+.8*np.sin(p[...,0]*2.1)*np.cos(p[...,1]*2.1)-p[...,2])
    G('ocl',fo,occ-(38,32,24),occ+(38,32,26),ocm,170)
    for q in[(-15,-13,7),(-5,-17,12),(6,-15,6),(14,-13,10),(1,-10,16),(-11,-6,15),(22,-9,4)]: G('nu',lambda p,q=occ+np.array(q):ell(p,q,(4.6,3.6,4.1)),occ+np.array(q)-6,occ+np.array(q)+6,nu,40)
    obm=mat('obl','#8db3e2','#6a93cd',14,.15,40,.45,.32,.55,alpha=.7)
    for row,y0 in enumerate((-24,-8,9,25)):
        for i,x0 in enumerate(np.arange(14 if row%2 else 9,80,11.6)):
            z0=surf(x0,y0)+osx(x0)+6;q=np.array([x0,y0,z0]);G('ob',lambda p,q=q:np.linalg.norm((np.abs(p-q)/(6.0,7.6,6.4)),ord=4,axis=-1)*6-6+.5*np.sin(p[...,0]*.9+q[0])*np.sin(p[...,2]*.9),q-9,q+9,obm,72);G('on',lambda p,q=q+(0,-5.2,1.6):ell(p,q,(3.3,3.1,3.2)),q-(5,10,4),q+(5,2,7),nu,44)
    oy=mat('ocy','#c78a5a','#9a5f38',20,.1,40,.35,.36,.5);F=-34.6
    for q in[(-72,-10),(-50,-24),(-20,-14),(4,-3),(-6,-32),(28,-20),(50,-5),(62,-28),(80,-14),(-80,-34),(36,-38)]:
        c_=np.array([q[0],F,q[1]],float);G('oy',lambda p,c_=c_:ell(p,c_,(6.2,2.4,2.9)),c_-8,c_+8,oy,50)
        for a in np.linspace(0,2*np.pi,15)[:-1]:
            d=np.array([np.cos(a)*1.5,0,np.sin(a)]);L=rng.uniform(6,11);A('ca',tube(spline([c_+d*2.4,c_+d*5+(rng.uniform(-1,1),-.2,rng.uniform(-1,1)),c_+d*L*.9+(rng.uniform(-2,2),-.1,rng.uniform(-2,2))],14),np.linspace(.42,.16,14),6),oy)
    A('cv',tube(spline([(-96,38,62),(-40,34,52),(20,40,58),(96,34,50)],90),9,24),mat('cw','#c8483c','#9c2c26',20,.2,50,.3,.35,.5))
    for q in[(-6,14,34),(4,26,42),(-22,26,46),(60,24,48),(-74,20,44),(80,6,40)]: G('mw',lambda p,q=np.array(q,float):ell(p,q,(6.5,6.5,6))+.25*np.sin(p[...,0]*.9)*np.sin(p[...,2]*.8),np.array(q)-9.,np.array(q)+9.,mat('rc','#d8a6c6','#b77aa6',20,.2,40,.4,.35,.5),64)
    go((0,-10,4),(-.10,-1,.34),560,.98,75,1.0)
    PINS.update(ocl=proj(occ+(0,-20,8)),obl=proj((43,-32,30)),ocy=proj((28,F,-20)),matrix=proj((-28,F,-34)),osteoid=proj((66,-35,18.5)),vessel=proj((18,34,64)))
elif NAME=='immune':
    j=json.load(open('web/skin.json'));b=open('web/skin.bin','rb').read();g_,sy,m_,nv,nf,big,o1,o2,o3=j['parts'][0];lo=np.array(j['lo']);hi=np.array(j['hi']);v=np.frombuffer(b,'<u2',nv*3,o1).reshape(-1,3)/65535*(hi-lo)+lo;f=np.frombuffer(b,'<u4' if big else '<u2',nf*3,o3).reshape(-1,3)
    f=f[v[f].mean(1)[:,2]>880];add('sk',v,f,mat('xs','#bfe4ea','#bfe4ea',10,0,None,0,.35,0,fres=(.012,.34)))
    glb=mat('gb','#e8dcc4','#cdbb98',16,.1,60,.1,.5,.1,fres=(.12,.5));grp('skeleton',glb,lambda n:n in('body of sternum','manubrium','xiphoid process') or 'rib' in n and 'cartil' not in n)
    grp('skeleton',mat('st','#eadcc0','#d0b88c',16,.15,60,.2,.5,.15),lambda n:'hip bone' in n,cut=lambda c:c[:,2]>860)
    grp('thymus',mat('ty','#f0a7a0','#d97f7c',26,.35,50,.35,.36,.45));grp('spleen',MT['spleen']())
    ln=mat('ln','#9ccf6a','#6fa843',30,.2,60,.35,.34,.5);lv=mat('lv','#a9d67c','#83b957',30,.05,60,.3,.36,.45)
    ch=[[(-46,-92,1462),(-42,-96,1436),(-36,-92,1408),(-30,-88,1384)],[(-150,-52,1290),(-132,-58,1312),(-112,-64,1334),(-86,-74,1352),(-40,-84,1372)],[(-92,-96,868+30),(-70,-100,912),(-50,-88,950),(-30,-62,1000),(-14,-50,1050),(-6,-46,1110),(-4,-40,1190),(6,-50,1290),(22,-76,1372)]]
    for s_ in(1,-1):
        for C in ch:
            Q=np.array(C,float);Q[:,0]*=s_;R=spline(Q,140);A('lv',tube(R,1.9,10),lv)
            for t in np.linspace(.03,.93,9 if len(C)>5 else 6):
                q=R[int(t*139)]+rng.normal(0,2.4,3)+(s_*-2,-3,0);G('ln',lambda p,q=q:ell(p,q,(6.4,5.2,8.8)),q-12,q+12,ln,40)
    for s_ in(1,-1): G('ton',lambda p,q=np.array([s_*15.,-88,1494]):ell(p,q,(5,5,8))+.5*np.sin(p[...,2]*1.3),np.array([s_*15.,-88,1494])-11,np.array([s_*15.,-88,1494])+11,mat('tn','#e58a86','#c9605f',40,.3,60,.3,.38,.45),40)
    go((0,-90,1205),(0,-1,.02),1640,3.0,75,.9)
    PINS.update(thymus=proj((8,-125,1310)),marrow=proj((92,-110,945)),nodes=proj((-132,-60,1312)),neck=proj((40,-96,1430)),groin=proj((66,-102,915)),tonsil=proj((15,-94,1494)));zz=np.load(M+'spleen.npz')['v'];c0=zz.mean(0);PINS['spleen']=proj((c0[0]+4,zz[:,1].min(),c0[2]))
elif NAME=='immune2':
    bac=mat('bac','#8fd05a','#5fa432',16,.2,50,.35,.32,.6);nu=mat('n2','#5b3a9a','#3d2470',10,.25,30,.25,.36,.5)
    cell=lambda n,c1,c2,al:mat(n,c1,c2,9,.35,26,.5,.3,.6,alpha=al)
    def rough(p,c,r,a,k,sd):
        d=p-c;l=np.linalg.norm(d,axis=-1);u=d/mx(l,1e-6)[...,None];q=np.random.default_rng(sd).normal(size=(k,3));q/=np.linalg.norm(q,axis=1)[:,None];b=np.zeros(l.shape)
        for w in q:b=mx(b,np.exp(-((1-u@w)*110)))
        return l-r-a*b
    # neutrophil swallowing rods
    N0=np.array([-62.,0,-14.])
    def fn(p):
        d=smin(rough(p,N0,31,3.2,110,1),cap(p,N0+(22,-4,16),N0+(47,-8,30),9,5),5);d=smin(d,cap(p,N0+(24,-6,-6),N0+(50,-10,2),9,5),5);return mx(d,-(cap(p,N0+(36,-9,11),N0+(70,-14,18),8.6)))
    G('neu',fn,N0-(42,42,42),N0+(66,40,50),cell('ne','#e9d3e6','#cba4cb',.62),150)
    for q in[(-9,-11,9),(4,-15,2),(-3,-12,-11),(-15,-6,-3)]: G('nn',lambda p,q=N0+np.array(q,float):ell(p,q,(9.2,8,8.6)),N0+np.array(q)-12.,N0+np.array(q)+12.,nu,44)
    rod=lambda c,d,L=9,r=4.2:G('bac',lambda p:cap(p,np.array(c,float)-np.array(unit(d))*L,np.array(c,float)+np.array(unit(d))*L,r)-.12*np.sin(p[...,0]*1.1)*np.sin(p[...,2]*1.1),np.array(c,float)-17,np.array(c,float)+17,bac,84)
    for c,d in(((N0+(41,-11,13)),(1,.1,.3)),((-6,-6,24),(.6,.2,1)),((-22,-20,40),(1,.3,-.3)),((N0+(12,-27,14)),(.7,0,.8)),((4,14,-46),(1,.2,.4)),((-26,6,-58),(.3,.4,1))): rod(c,d)
    # dendritic cell
    D0=np.array([42.,14,26.]);r2=np.random.default_rng(9);arms=[]
    for i in range(15):
        d=unit(r2.normal(size=3)*(1,.8,1));L=r2.uniform(30,46);b=unit(d+r2.normal(0,.35,3));arms.append((D0+d*10,D0+d*L*.6,D0+d*L*.6+b*L*.5))
    def fd(p):
        d=rough(p,D0,17,1.5,40,3)
        for a,b,c in arms:d=smin(d,mn(cap(p,a,b,6.2,3.2),cap(p,b,c,3.2,.9)),2.6)
        return d
    G('den',fd,D0-60,D0+60,cell('de','#f2b36a','#dc8a3e',.93),190);G('dn',lambda p:ell(p,D0+(-2,-13,1),(9,7,8)),D0-26,D0+24,nu,60)
    T0=np.array([28.,-26,-22.]);G('tc',lambda p:rough(p,T0,17,1.9,150,5),T0-22,T0+22,cell('tc','#7fc3e8','#4f97c9',.55),110);G('tn',lambda p:ell(p,T0+(1,-3,0),(11.5,10.5,11)),T0-16,T0+16,nu,60)
    B0=np.array([78.,-14,-30.]);G('pc',lambda p:ell(p,B0,(21,17,17))+1*np.sin(p[...,0]*.3)*np.sin(p[...,2]*.3)*.6,B0-26,B0+26,cell('pc','#e58fa6','#c9637f',.5),110);G('pn2',lambda p:ell(p,B0+(8,-5,3),(8.6,8,8.6)),B0-20,B0+22,nu,60)
    ab=mat('ab','#ffe28a','#f2c03e',20,.1,40,.3,.3,.6)
    for q in[(52,-34,-52),(66,-40,-60),(92,-32,-58),(104,-24,-44),(40,-38,-48),(80,-44,-54),(108,-18,-20),(96,-34,-8),(30,-34,-56)]:
        q=np.array(q,float);e=unit(r2.normal(size=3)*(1,.4,1));f_=unit(np.cross(e,(0,1.,0)))
        for s_ in(1,-1):A('ab',tube(np.array([q,q+(e*.75+f_*s_*.75)*6]),1.15,10),ab)
        A('ab',tube(np.array([q-e*6.4,q]),1.25,10),ab)
    go((16,-6,-6),(0,-1,.10),500,1.05,75,1.0)
    PINS.update(neutro=proj(N0+(-16,-30,16)),dend=proj(D0+(2,-20,4)),tcell=proj(T0+(0,-18,4)),bcell=proj(B0+(-8,-17,4)),antib=proj((80,-44,-54)),microbe=proj((-22,-22,40)))
