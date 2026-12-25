/* Rotatable body. Meshes: BodyParts3D (c) DBCLS, CC BY 4.0, simplified, with baked shading. Units mm; x right, y up, z toward the viewer. */
const VIEW={fov:18,span:985,cy:1172,cz:95};
/* label: side, height %, anchor in the model */
const LAB={nerve:['l',2,-46,1590,95],hear:['l',14,-86,1512,92],voice:['l',26,-10,1424,130],immune:['l',38,-6,1318,125],lung:['l',51,-96,1240,150],gut:['l',64,-98,1090,140],skin:['l',76,-196,1040,70],repro:['l',89,-12,782,95],
 vision:["r",2,31,1528,118],horm:['r',14,20,1406,122],muscle:['r',26,168,1330,95],heart:['r',39,24,1222,165],kidney:['r',53,76,1062,75],bone:['r',68,130,955,40],blood:['r',83,8,930,110]};
const BODY=(()=>{
const $=i=>document.getElementById(i),box=$('scene'),reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
let yaw=0,pitch=0,zoom=1,zoomT=1,foc=[0,VIEW.cy,VIEW.cz],focT=[0,VIEW.cy,VIEW.cz],sel=null,mode='organs',onPick=()=>{},T3=null,dirty=true;
$('labels').innerHTML=ORDER.map(k=>`<button class="lab ${LAB[k][0]}" data-s="${k}" style="top:${LAB[k][1]}%">${SYS[k].s}<i><b></b><b></b><b></b><b></b></i></button>`).join('');
$('lines').innerHTML=ORDER.map(k=>`<line data-s="${k}"/><circle data-s="${k}" r="3.5"/>`).join('');
/* same projection as the renderer, so labels work with the still image too */
function project(x,y,z){const W=box.clientWidth,H=box.clientHeight,D=VIEW.span/2/Math.tan(VIEW.fov*Math.PI/360)/zoom;let a=x-foc[0],b=y-foc[1],c=z-foc[2];
 const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);const x1=a*cy+c*sy,z1=-a*sy+c*cy,y2=b*cp-z1*sp,z2=b*sp+z1*cp,s=H/2/Math.tan(VIEW.fov*Math.PI/360)/(D-z2);return[W/2+x1*s,H/2-y2*s,z2]}
function lines(){const W=box.clientWidth;ORDER.forEach(k=>{const b=$('labels').querySelector(`[data-s="${k}"]`),[l,c]=$('lines').querySelectorAll(`[data-s="${k}"]`),L=LAB[k],[x,y]=project(L[2],L[3],L[4]),x0=L[0]=='l'?b.offsetLeft+b.offsetWidth-4:b.offsetLeft+4,y0=b.offsetTop+15;
 l.setAttribute('x1',x0);l.setAttribute('y1',y0);l.setAttribute('x2',x);l.setAttribute('y2',y);c.setAttribute('cx',x);c.setAttribute('cy',y)})}
function state(cur,depth){document.querySelectorAll('#labels .lab').forEach(b=>{const k=b.dataset.s;b.setAttribute('aria-pressed',k==cur);b.setAttribute('aria-label',`${SYS[k].n}, depth ${LEVELS[depth(k)-1]}`);b.querySelectorAll('b').forEach((c,i)=>c.classList.toggle('on',i<depth(k)))});$('lines').querySelectorAll('[data-s]').forEach(e=>e.classList.toggle('cur',e.dataset.s==cur))}
function select(k){sel=k;if(k=='muscle')setMode('muscles');else if(k=='bone')setMode('bones');else if(mode!='organs')setMode('organs');$('showall').hidden=!sel||mode!='organs';if(zoomT>1)aim();dirty=true}
function aim(){const L=LAB[sel||'heart'];focT=zoomT>1?[L[2]*.7,clampY(L[3]),VIEW.cz]:[0,VIEW.cy,VIEW.cz]}
const clampY=y=>Math.max(850,Math.min(1560,y));
function setMode(m){mode=m;$('labels').classList.toggle('back',m!='organs');document.querySelectorAll('#modes button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==m));$('showall').hidden=!sel||m!='organs';if(T3)T3.mode(m);dirty=true}
$('modes').onclick=e=>{const b=e.target.closest('button');if(b)setMode(b.dataset.m)};
$('showall').onclick=()=>{sel=null;$('showall').hidden=true;dirty=true};
$('zoom').onclick=()=>{zoomT=zoomT>1?1:2.2;aim();$('zoom').textContent=zoomT>1?'Zoom out':'Zoom';box.classList.toggle('zoomed',zoomT>1);dirty=true};
$('turn').onclick=()=>{spin=yaw+Math.PI/2;dirty=true};let spin=null;
$('labels').onclick=e=>{const b=e.target.closest('button');if(b)onPick(b.dataset.s)};
/* drag to turn; vertical swipes still scroll the page */
let dn=null,vel=0;const cv=$('gl');
cv.onpointerdown=e=>{dn=[e.clientX,e.clientY,yaw,pitch,0];spin=null;vel=0;cv.setPointerCapture(e.pointerId)};
cv.onpointermove=e=>{if(!dn)return;const dx=e.clientX-dn[0],dy=e.clientY-dn[1];dn[4]=Math.max(dn[4],Math.hypot(dx,dy));const y=dn[2]+dx*.009;vel=y-yaw;yaw=y;pitch=Math.max(-.5,Math.min(.6,dn[3]+dy*.005));dirty=true};
cv.onpointerup=e=>{if(dn&&dn[4]<7&&T3){const k=T3.pick(e.clientX,e.clientY);if(k)onPick(k)}dn=null};cv.onpointercancel=()=>{dn=null};
box.addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();zoomT=zoom=Math.max(1,Math.min(3.5,zoom*Math.exp(-e.deltaY*.01)));box.classList.toggle('zoomed',zoom>1.05);aim();dirty=true},{passive:false});
function tick(){requestAnimationFrame(tick);if(!dn&&Math.abs(vel)>.0005){yaw+=vel;vel*=.93;dirty=true}
 if(spin!==null){const d=spin-yaw;yaw+=reduce?d:d*.09;if(Math.abs(d)<.004)spin=null;dirty=true}
 const dz=zoomT-zoom;if(Math.abs(dz)>.002||focT.some((f,i)=>Math.abs(f-foc[i])>.3)){const q=reduce?1:.12;zoom+=dz*q;foc=foc.map((f,i)=>f+(focT[i]-f)*q);dirty=true}
 const more=T3&&T3.fade(sel);if(dirty||more){dirty=false;lines();if(T3)T3.draw(yaw,pitch,zoom,foc)}}
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();box.classList.remove('live')});cv.addEventListener('webglcontextrestored',()=>{box.classList.add('live');dirty=true});
const ro=new ResizeObserver(()=>{if(T3)T3.size();dirty=true;lines()});ro.observe(box);document.fonts?.ready.then(()=>{dirty=true;lines()});
requestAnimationFrame(tick);
const note=t=>{$('load').textContent=t;$('load').hidden=!t};if(window.THREE)note('Loading the 3D body…');if(window.THREE)start3D().then(t=>{note('');T3=t;t.size();t.mode(mode);dirty=true;box.classList.add('live');$('modes').hidden=$('zoom').hidden=$('turn').hidden=false}).catch(e=>{note('');console.warn('3D view unavailable, still image shown',e)});

async function start3D(){
 const R=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true,powerPreference:'high-performance'});R.outputEncoding=THREE.sRGBEncoding;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=.82;R.setPixelRatio(Math.min(devicePixelRatio||1,2));
 const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(VIEW.fov,1,500,9000),piv=new THREE.Group();sc.add(piv);
 // soft-box studio, baked into an environment map
 {const s=new THREE.Scene();s.background=new THREE.Color('#16464d');const q=(c,i,x,y,z,w,h)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m)};q('#fff0e0',7,-5,6,6,5,4);q('#c8ecf2',2.6,7,1,4,4,7);q('#ffe0c0',6,4,5,-6,4,3);q('#7fd6e0',3.4,-6,-1,-5,3,5);const p=new THREE.PMREMGenerator(R);sc.environment=p.fromScene(s,.04).texture}
 const key=new THREE.DirectionalLight('#fff1e2',1.25);key.position.set(-1.1,1.4,1.7);const rim=new THREE.DirectionalLight('#9fe0ea',.9);rim.position.set(1.6,.5,-1.2);cam.add(key,rim,key.target,rim.target);key.target.position.set(0,0,-1);rim.target.position.set(0,0,-1);sc.add(cam);
 const COL={brain:['#e0a899',.05],brain2:['#cf9184',.09],white:['#ecd9c0',.05],skin2:['#e2b08e',.03],eye:['#d9cfc0',0],cart:['#cfe0dc',.05],bronch:['#ead3b4',.08],lung:['#d8827f',.05],heart:['#ad3b30',.045],art:['#c92f28',.03],vein:['#4461ad',.03],spleen:['#702738',.04],gut:['#dd9581',.05],stomach:['#d17f6e',.045],liver:['#81301f',.035],gall:['#6c8a34',.05],colon:['#c67c68',.05],panc:['#dfaa68',.13],gland:['#e09536',.1],kidney:['#95352f',.045],ureter:['#e6bf73',.04],bladder:['#d8a283',.05],pale:['#ecd0be',.06],repro:['#d8808a',.06],bone:['#eadcc0',.05],muscle:['#a03329',.09],thymus:['#e8a39b',.09],node:['#93c55f',.08]};
 const N='vec3 h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float a=mix(mix(mix(h3(i).x,h3(i+vec3(1,0,0)).x,f.x),mix(h3(i+vec3(0,1,0)).x,h3(i+vec3(1,1,0)).x,f.x),f.y),mix(mix(h3(i+vec3(0,0,1)).x,h3(i+vec3(1,0,1)).x,f.x),mix(h3(i+vec3(0,1,1)).x,h3(i+vec3(1,1,1)).x,f.x),f.y),f.z);return a;}';
 function material(m){const[c,s]=COL[m],bone=m=='bone',M=new THREE.MeshPhysicalMaterial({color:new THREE.Color(c).convertSRGBToLinear(),roughness:bone?.62:.44,clearcoat:bone?.05:.5,clearcoatRoughness:.24,vertexColors:true,envMapIntensity:.62});M.userData.g={value:0};
  M.onBeforeCompile=h=>{h.uniforms.uG=M.userData.g;h.uniforms.uS={value:s||.02};h.vertexShader=h.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vO;').replace('#include <begin_vertex>','#include <begin_vertex>\nvO=position;');
   h.fragmentShader=h.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vO;uniform float uG,uS;'+N).replace('#include <color_fragment>','#include <color_fragment>\nfloat q1=ns(vO*uS*1.7),q2=ns(vO*uS*7.);diffuseColor.rgb*=mix(.72,1.22,q1*.65+q2*.35);').replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nnormal=normalize(normal+(vec3(ns(vO*uS*14.),ns(vO*uS*14.+9.),ns(vO*uS*14.+17.))-.5)*.22);').replace('#include <dithering_fragment>','#include <dithering_fragment>\nfloat fr=1.-abs(dot(normalize(vNormal),normalize(vViewPosition)));gl_FragColor.a=mix(gl_FragColor.a,.05+.42*fr*fr*fr,uG);gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.62,.86,.9),uG*.75);')};
  M.customProgramCacheKey=()=>'atlas';return M}
 const uK={value:0};
 const G={organs:new THREE.Group(),bones:new THREE.Group(),muscles:new THREE.Group(),skin:new THREE.Group()};Object.values(G).forEach(g=>piv.add(g));
 async function layer(name){const r=await fetch('models/'+name+'.mesh.json');if(!r.ok)throw Error(r.status);const j=await r.json(),t=atob(j.b64),a8=new Uint8Array(t.length);for(let i=0;i<t.length;i++)a8[i]=t.charCodeAt(i);const b=a8.buffer;j.b64='';const s=j.hi.map((h,i)=>(h-j.lo[i])/65535);
  for(const[g,sys,m,nv,nf,big,o1,o2,o3]of j.parts){const q=new Uint16Array(b,o1,nv*3),n=new Int8Array(b,o2,nv*4),P=new Float32Array(nv*3),Q=new Float32Array(nv*3),A=new Float32Array(nv*3);
   for(let i=0;i<nv;i++){const x=q[i*3]*s[0]+j.lo[0],y=q[i*3+1]*s[1]+j.lo[1],z=q[i*3+2]*s[2]+j.lo[2];P[i*3]=x;P[i*3+1]=z;P[i*3+2]=-y;Q[i*3]=n[i*4]/127;Q[i*3+1]=n[i*4+2]/127;Q[i*3+2]=-n[i*4+1]/127;const a=n[i*4+3]/127;A[i*3]=.34+.66*a;A[i*3+1]=.1+.9*a;A[i*3+2]=.12+.88*a}
   const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.BufferAttribute(P,3));ge.setAttribute('normal',new THREE.BufferAttribute(Q,3));ge.setAttribute('color',new THREE.BufferAttribute(A,3));ge.setIndex(new THREE.BufferAttribute(big?new Uint32Array(b,o3,nf*3):new Uint16Array(b,o3,nf*3),1));
   if(name=='skin'){const d=new THREE.Mesh(ge,new THREE.MeshBasicMaterial({colorWrite:false}));d.renderOrder=20;
     const f=new THREE.Mesh(ge,new THREE.ShaderMaterial({uniforms:{uK},transparent:true,depthFunc:THREE.LessEqualDepth,vertexShader:'varying vec3 n,v;varying float y;void main(){vec4 p=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;v=-p.xyz;y=position.y;gl_Position=projectionMatrix*p;}',fragmentShader:'uniform float uK;varying vec3 n,v;varying float y;void main(){float f=1.-abs(dot(normalize(n),normalize(v)));float l=.55+.45*dot(normalize(n),normalize(vec3(-.4,.6,.7)));gl_FragColor=vec4(mix(vec3(.74,.93,.95),vec3(1.,.74,.58)*(.75+.35*l),uK),mix(.04+.75*pow(f,2.6),.3+.65*pow(f,1.5),uK)*smoothstep(640.,760.,y));}'}));f.renderOrder=21;G.skin.add(d,f)}
   else{const M=new THREE.Mesh(ge,material(m));M.userData={sys,g};G[name].add(M)}}G[name].userData.ok=true}
 await Promise.all([layer('organs'),layer('skin')]);
 let md='organs';const ray=new THREE.Raycaster(),busy={};
 G.organs.children.forEach(M=>{if(/^(ear|eye)$/.test(M.userData.g))(G.hide=G.hide||[]).push(M)});
 return{size(){const w=box.clientWidth,h=box.clientHeight;R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()},
  mode(m){md=m;const need=m=='muscles'?['muscles','bones']:m=='bones'?['bones']:[];need.filter(n=>!G[n].userData.ok&&!busy[n]).forEach(n=>{busy[n]=1;note('Loading that layer…');layer(n).then(()=>{note('');this.mode(md);dirty=true}).catch(()=>{busy[n]=0;note('That layer did not load. Tap it again.')})});
   const ok=need.every(n=>G[n].userData.ok);G.organs.visible=m!='muscles'||!ok;(G.hide||[]).forEach(M=>M.visible=m!='bones'||!ok);G.skin.visible=m=='organs'||!ok;G.muscles.visible=m=='muscles'&&ok;G.bones.visible=m!='organs'&&ok},
  fade(s){let mv=false;const kt=s=='skin'&&md=='organs'?1:0;if(Math.abs(kt-uK.value)>.01){uK.value+=(kt-uK.value)*(reduce?1:.16);mv=true}else uK.value=kt;G.organs.children.forEach(M=>{if(M.userData.g=='nodes'){const on=s=='immune';if(M.visible!=on){M.visible=on;mv=true}}const u=M.material.userData.g,t=s&&md=='organs'&&M.userData.sys!=s?1:0;if(Math.abs(t-u.value)>.01){u.value+=(t-u.value)*(reduce?1:.16);mv=true}else u.value=t;const g=u.value>.01;if(M.material.transparent!=g){M.material.transparent=g;M.material.needsUpdate=true}M.material.depthWrite=u.value<.5;M.renderOrder=g?5:0});return mv},
  draw(y,p,z,f){piv.rotation.set(p,y,0,'XYZ');piv.position.set(0,0,0);const o=new THREE.Vector3(...f).applyEuler(piv.rotation);piv.position.copy(o).negate();cam.position.set(0,0,VIEW.span/2/Math.tan(VIEW.fov*Math.PI/360)/z);R.render(sc,cam)},
  pick(x,y){if(md=='muscles')return'muscle';if(md=='bones')return'bone';const r=cv.getBoundingClientRect();ray.setFromCamera({x:(x-r.left)/r.width*2-1,y:1-(y-r.top)/r.height*2},cam);const h=ray.intersectObjects(G.organs.children).filter(h=>h.object.userData.sys&&h.object.visible);const s=h.find(h=>h.object.material.userData.g.value<.5)||h[0];return s&&s.object.userData.sys}}
}
return{select,state,onPick:f=>onPick=f,get mode(){return mode}}})();
