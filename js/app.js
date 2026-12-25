{
const $=i=>document.getElementById(i),KEY='physio-atlas-1',esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let S={p:'nurse',d:{},s:'heart',deep:{},open:{},f:{},qz:{},qm:{}};
const load=o=>{if(!o||typeof o!='object')return;for(const k in S)if(o[k]!==undefined)S[k]=o[k];if(!PROFILES[S.p])S.p='nurse';if(!SYS[S.s])S.s='heart'};
try{load(JSON.parse(localStorage.getItem(KEY)))}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify({p:S.p,d:S.d,s:S.s}))}catch(e){}};
const pre=k=>PROFILES[S.p][1][ORDER.indexOf(k)],dep=k=>S.d[k]||pre(k);
let timer=null;const stop=()=>{if(timer){cancelAnimationFrame(timer);timer=null;const b=$('play');if(b)b.textContent='Play'}};

$('prof').innerHTML=Object.entries(PROFILES).map(([k,v])=>`<option value="${k}">${v[0]}</option>`).join('');
$('tabs').innerHTML=`<button id="toBody">Body map</button>`+ORDER.map(k=>`<button data-s="${k}">${SYS[k].s}</button>`).join('');
$('seg').innerHTML=LEVELS.map((l,i)=>`<button data-d="${i+1}">${l}</button>`).join('');

function map(){BODY.state(S.s,dep);
 document.querySelectorAll('#tabs [data-s]').forEach(b=>b.setAttribute('aria-current',b.dataset.s==S.s))}

function figVals(k){const v=S.f[k]=S.f[k]||{};FIG[k].ctl.forEach(c=>{if(v[c.id]===undefined)v[c.id]=c.v});return v}
function figBuild(){stop();const k=S.s,F=FIG[k],v=figVals(k);
 $('fig').innerHTML=`<h3>${F.t}</h3><div class="ctl">${F.ctl.map(c=>c.o?`<div class="pick" role="group" data-c="${c.id}" ${c.lab?`aria-label="${c.lab}"`:''}>${c.o.map(([a,b])=>`<button data-v="${a}">${b}</button>`).join('')}</div>`:`<label data-c="${c.id}" for="r-${c.id}">${c.l}<output></output><input type="range" id="r-${c.id}" min="${c.min}" max="${c.max}" step="${c.step}"></label>`).join('')}${F.play?'<button class="play" id="play">Play</button>':''}</div><svg id="plot" role="img" aria-label="${F.t}"></svg><div class="read" id="read" aria-live="polite"></div>${F.note?`<p class="note">${F.note}</p>`:''}`;
 F.ctl.forEach(c=>{if(!c.o)$('r-'+c.id).oninput=e=>{if(F.play!=c.id||e.isTrusted)stop();v[c.id]=+e.target.value;fig()}});
 if(F.play)$('play').onclick=()=>{if(timer)return stop();const c=F.ctl.find(c=>c.id==F.play);if(v[c.id]>=c.max-c.step)v[c.id]=c.min;$('play').textContent='Pause';let last=performance.now();const go=n=>{const dt=Math.min(60,n-last);last=n;v[c.id]+=(c.max-c.min)*dt/9000;if(v[c.id]>=c.max)v[c.id]=c.min;fig();timer=requestAnimationFrame(go)};timer=requestAnimationFrame(go)};
 fig()}
/* on narrow phones: shrink a caption that is wider than the figure, then slide it back inside */
function fit(){const s=$('plot').getBoundingClientRect();if(!s.width||s.width>400)return;
 for(const e of $('plot').querySelectorAll('text')){let r=e.getBoundingClientRect();if(r.left>=s.left-1&&r.right<=s.right+1)continue;
  if(r.width>s.width){e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*(s.width-2)/r.width+'px';r=e.getBoundingClientRect()}
  const dx=r.left<s.left?s.left-r.left:r.right>s.right?s.right-r.right:0,m=e.getScreenCTM();if(dx&&m)e.setAttribute('x',+e.getAttribute('x')+dx/m.a)}}
function fig(){const k=S.s,F=FIG[k],v=figVals(k),d=dep(k),W=$('plot').clientWidth||600,H=typeof F.H=='function'?Math.round(F.H(W)):F.H;
 F.ctl.forEach(c=>{const e=$('fig').querySelector(`[data-c="${c.id}"]`);e.hidden=!!(c.w&&!c.w(v,d));if(c.o)e.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==v[c.id]));else{e.querySelector('output').textContent=c.f(v[c.id]);$('r-'+c.id).value=v[c.id]}});
 $('plot').setAttribute('viewBox',`0 0 ${W} ${H}`);$('plot').style.height=H+'px';$('plot').innerHTML=F.draw(v,d,W);fit();
 const[a,b]=F.read(v,d);const h=`<b>${a}</b><p>${b}</p>`;if($('read').dataset.h!=h){$('read').dataset.h=h;$('read').innerHTML=h}}

function topics(){const k=S.s,s=SYS[k],d=dep(k);let hid=[];
 $('topics').innerHTML=s.topics.map((t,i)=>{const id=k+i,dd=Math.max(d,S.deep[id]||0),lv=t.x.map((x,j)=>[x,j]).filter(([x,j])=>x&&j<dd);if(!lv.length){hid.push([t,i]);return''}
  const next=t.x.findIndex((x,j)=>x&&j>=dd),rest=lv.slice(1);
  return `<details class="t" id="t-${id}" ${(S.open[id]??(i==0&&d>1))?'open':''}><summary><b>${t.t}</b><span>${lv[0][0]}</span></summary>${rest.length?`<dl class="lv">${rest.map(([x,j])=>`<dt>${LEVELS[j]}</dt><dd>${x}</dd>`).join('')}</dl>`:''}<div class="more">${next>0?`<button class="link" data-deep="${id}:${next+1}">Go deeper on this topic</button>`:''}${t.r.map(r=>`<a href="${REFS[r][2]}" target="_blank" rel="noopener">${REFS[r][1].split(',')[0].split('.')[0]}: ${REFS[r][0]}</a>`).join('')}</div></details>`}).join('')
  +(hid.length?`<p class="hid">Not shown at this depth: ${hid.map(([t,i])=>`<button class="link" data-deep="${k+i}:${t.x.findIndex(x=>x)+1}">${t.t}</button>`).join(' ')}</p>`:'');
 $('topics').querySelectorAll('details').forEach(e=>e.ontoggle=()=>{S.open[e.id.slice(2)]=e.open})}

/* five questions that suit the depth, the other three on request. The right answer's place is fixed per question. */
const qset=k=>{const{e,h}=QUIZ[k],m=S.qm[k],E=e.map((q,i)=>['e'+i,q]),H=h.map((q,i)=>['h'+i,q]);return dep(k)>2?[...E.slice(0,2),...H,...(m?E.slice(2):[])]:[...E,...(m?H:[])]},
 qopts=q=>{let n=0;for(const c of q[1])n=(n*31+c.charCodeAt(0))%997;const o=[3,4],r=n%3;if(n%2)o.reverse();o.splice(r,0,2);return o};
function quiz(){const k=S.s,L=qset(k),done=L.filter(([i])=>S.qz[k+':'+i]),ok=done.filter(([i])=>S.qz[k+':'+i]==2).length;
 $('quiz').innerHTML=L.map(([i,q],n)=>{const id=k+':'+i,a=S.qz[id],t=SYS[k].topics[q[0]];return `<div class="qz" role="group" aria-labelledby="ql${n}"><p id="ql${n}"><span>${n+1}.</span> ${q[1]}</p>${qopts(q).map(j=>`<button data-q="${id}:${j}" ${a?'aria-disabled="true"':''} class="${!a?'':j==2?'ok':j==a?'no':'off'}">${q[j]}</button>`).join('')}<div aria-live="polite">${!a?'':`<b>${a==2?'Correct.':`Not quite. The answer is: ${q[2]}.`}</b> ${q[5]} <button class="link" data-topic="${k}:${q[0]}">Read “${t.t}”</button>`}</div></div>`}).join('')
 +`<div class="qend"><p role="status">${done.length?`${ok} right out of ${done.length} answered${done.length<L.length?`, ${L.length-done.length} to go`:''}.`:S.qm[k]?`All ${L.length} questions.`:`${L.length} questions, matched to the depth you chose.`}</p>${S.qm[k]?'':'<button class="link" id="qmore">Show three more</button>'}${done.length?'<button class="link" id="qagain">Start again</button>':''}</div>`}

/* redraws replace buttons, so put keyboard focus back on the same control */
const keep=(box,at,draw)=>{const f=document.activeElement,h=$(box).contains(f)&&f.getAttribute(at),p=f&&f.classList&&f.classList.contains('pin');draw();if(h){const m=[...$(box).querySelectorAll(`[${at}="${h}"]`)];(m.find(e=>e.classList.contains('pin')==p)||m[0])?.focus({preventScroll:true})}};
/* close-up plate */
let pl={k:'',t:0,p:''};
function plate(){const k=S.s,d=dep(k),A=PLATES[k];if(pl.k!=k)pl={k,t:0,p:''};const[img,tt,P]=A[pl.t],pos=PINPOS[img],on=Object.keys(P).filter(q=>P[q][1]<=d&&pos[q]);if(!on.includes(pl.p))pl.p=on[0];const c=P[pl.p],hid=Object.keys(P).length-on.length;
 $('plate').innerHTML=`${A.length>1?`<div class="ptabs" role="group" aria-label="View">${A.map((a,i)=>`<button data-t="${i}" aria-pressed="${i==pl.t}">${a[1]}</button>`).join('')}</div>`:''}<div class="pic"><img src="img/${img}.webp" alt="${SYS[k].n}: ${tt.toLowerCase()}" width="1040" height="780">${on.map(q=>`<button class="pin" data-p="${q}" aria-label="${P[q][0]}" aria-pressed="${q==pl.p}" style="left:${pos[q][0]}%;top:${pos[q][1]}%"></button>`).join('')}</div><div class="chips">${on.map(q=>`<button data-p="${q}" aria-pressed="${q==pl.p}">${P[q][0]}</button>`).join('')}</div><div class="cap" aria-live="polite"><b>${c[0]}</b><p>${c[2]}</p>${d>1?`<p>${c[3]}</p>`:''}${hid>0?`<small>${hid} more ${hid>1?'parts':'part'} at greater depth.</small>`:''}</div>`}
function nums(){const d=dep(S.s);$('numnote').hidden=NUMS[S.s].every(n=>n[4]||n[3]>d);$('nums').innerHTML=NUMS[S.s].filter(n=>n[3]<=d).map(n=>`<div><dt>${n[0]}</dt><dd>${n[1]}<small>${n[2]}</small>${n[4]?`<small><a href="${n[4]}" target="_blank" rel="noopener">Source</a></small>`:''}</dd></div>`).join('')}
/* clinic: diseases and products */
let ck='all';const topicOf=b=>{for(const k of[S.s,...ORDER]){const i=SYS[k].topics.findIndex(t=>t.t==b);if(i>=0)return k+':'+i}};
const lc=t=>/^[A-Z][^a-z]/.test(t)?t:t[0].toLowerCase()+t.slice(1);
function clinic(){const d=dep(S.s),L=CLINIC[S.s],sh=L.filter(c=>c.m<=d),v=sh.filter(c=>ck=='all'||(ck=='dis')==(c.k=='Disease'));
 $('ckind').innerHTML=[['all','All'],['dis','Diseases'],['rx','Treatments and biotech']].map(([a,b])=>`<button data-c="${a}" aria-pressed="${a==ck}">${b}</button>`).join('');
 $('clinic').innerHTML=v.map(c=>{const t=topicOf(c.b);return `<article class="cl ${c.k=='Disease'?'':'rx'}"><p class="kd">${c.k}</p><h4>${c.n}</h4><p>${c.x[0]}</p>${d>1?`<p>${c.x[1]}</p>`:''}${d>2?`<p>${c.x[2]}</p>`:''}${c.e&&d>2?`<p><b>Trial result.</b> ${c.e}</p>`:''}${c.w&&d>1?`<p><b>Watch for.</b> ${c.w}</p>`:''}${t?`<p class="bk">Related topic: <button class="link" data-topic="${t}">${lc(c.b)}</button></p>`:''}${c.s?`<p class="st">${c.s}. ${c.u?`<a href="${c.u}" target="_blank" rel="noopener">Source</a>`:''}${c.u2?` <a href="${c.u2[1]}" target="_blank" rel="noopener">${c.u2[0]}</a>`:''}</p>`:''}${c.rd?`<p class="st"><a href="${c.rd}" target="_blank" rel="noopener">${/PMC/.test(c.rd)?'Read more in a review article':/ema\.europa/.test(c.rd)?'Read more at the EMA':'Read more on StatPearls'}</a></p>`:''}${c.tr?`<p class="st">Türkiye: ${c.tr.map(([t,u,o])=>u?`${t.slice(0,-1)} (<a href="${u}" target="_blank" rel="noopener">${/titck/.test(u)?'TİTCK':/sgk/.test(u)?'SGK':o?'Source':'Secondary source'}</a>).`:t).join(' ')}</p>`:''}</article>`}).join('')+(sh.length<L.length?`<p class="hid">${L.length-sh.length} more at greater depth.</p>`:'')}
const openTopic=(k,i,l)=>{S.deep[k+i]=Math.max(S.deep[k+i]||0,l);S.open[k+i]=true;if(k!=S.s)go(k);else topics();$('t-'+k+i).scrollIntoView({block:'start'})};

const core=k=>{const c=CUR[S.p],y=SYL[S.p];return c&&c[2][k]?`<p class="core">In the Turkish core curriculum: ${c[2][k]}. <a href="${c[1]}" target="_blank" rel="noopener">${c[0]}</a></p>`:y&&y[2][k]?`<p class="core">${y[0]}${y[2][k]}. <a href="${y[1]}" target="_blank" rel="noopener">Syllabus</a></p>`:''};
function panel(){const k=S.s,s=SYS[k],d=dep(k);
 $('head').innerHTML=`<h2 id="sysname" tabindex="-1">${s.n}</h2><p class="lead">${s.lead}</p><p class="why"><b>Why it matters: ${PROFILES[S.p][0].toLowerCase()}</b>${s.why[S.p]}</p>${core(k)}`;
 depthUI();$('refs').innerHTML=s.ref.map(r=>REFS[r]).sort((a,b)=>(a[3]>d)-(b[3]>d)).map(r=>`<li><a href="${r[2]}" target="_blank" rel="noopener"><b>${r[0]}</b><small>${r[1]}</small></a></li>`).join('');
 $('rel').innerHTML=s.rel.map(r=>`<button data-s="${r}">${SYS[r].n}</button>`).join('');
 const b=document.querySelector(`#tabs [data-s="${k}"]`),n=$('tabs');n.scrollLeft=b.offsetLeft-n.offsetLeft-60}
function depthUI(){const k=S.s,d=dep(k);$('seg').querySelectorAll('button').forEach((b,i)=>{b.setAttribute('aria-pressed',i+1==d);b.classList.toggle('fill',i+1<d)});
 $('preset').textContent=`${PROFILES[S.p][0]} starts at ${LEVELS[pre(k)-1].toLowerCase()}.`;$('reset').hidden=!Object.keys(S.d).length;topics();quiz();plate();nums();clinic()}
function all(){map();panel();figBuild();save()}
function go(k,scroll){if(!SYS[k])return;S.s=k;all();BODY.select(k);if(location.hash!='#'+k)history.replaceState(null,'','#'+k);if(scroll)$('panel').getBoundingClientRect().top<-40||matchMedia('(max-width:859px)').matches?$('panel').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'}):0}

$('prof').onchange=e=>{S.p=e.target.value;S.d={};S.deep={};all()};
BODY.onPick(k=>go(k,1));
$('plate').onclick=e=>{let p=e.target.closest('[data-p]');const pic=e.target.closest('.pic');if(pic&&e.detail){let m=34;p=null;pic.querySelectorAll('.pin').forEach(b=>{const r=b.getBoundingClientRect(),g=Math.hypot(r.left+r.width/2-e.clientX,r.top+r.height/2-e.clientY);if(g<m){m=g;p=b}})}const t=e.target.closest('[data-t]');if(p){pl.p=p.dataset.p;keep('plate','data-p',plate)}else if(t){pl.t=+t.dataset.t;pl.p='';keep('plate','data-t',plate)}};
$('ckind').onclick=e=>{const b=e.target.closest('button');if(b){ck=b.dataset.c;keep('ckind','data-c',clinic)}};
$('clinic').onclick=e=>{const b=e.target.closest('[data-topic]');if(b){const[k,i]=b.dataset.topic.split(':');openTopic(k,+i,SYS[k].topics[i].x.findIndex(x=>x)+1)}};
$('tabs').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.id=='toBody')scrollTo({top:0,behavior:'smooth'});else go(b.dataset.s,1)};
$('rel').onclick=e=>{const b=e.target.closest('button');if(b)go(b.dataset.s,1)};
$('seg').onclick=e=>{const b=e.target.closest('button');if(!b)return;S.d[S.s]=+b.dataset.d;S.deep={};map();depthUI();fig();save()};
$('allsame').onclick=()=>{const d=dep(S.s);ORDER.forEach(k=>S.d[k]=d);map();depthUI();save()};
$('reset').onclick=()=>{S.d={};S.deep={};map();depthUI();fig();save()};
$('fig').addEventListener('click',e=>{const b=e.target.closest('[data-v]'),z=e.target.closest('[data-set]');if(b)figVals(S.s)[b.closest('[data-c]').dataset.c]=b.dataset.v;else if(z){const[a,c]=z.dataset.set.split(':');figVals(S.s)[a]=c}else return;fig()});
$('topics').addEventListener('click',e=>{const b=e.target.closest('[data-deep]');if(!b)return;const[id,n]=b.dataset.deep.split(':');S.deep[id]=+n;S.open[id]=true;topics();$('t-'+id).querySelector('summary').focus({preventScroll:true})});
$('quiz').onclick=e=>{const k=S.s,t=e.target.closest('[data-topic]'),b=e.target.closest('[data-q]');if(t){const i=+t.dataset.topic.split(':')[1];openTopic(k,i,SYS[k].topics[i].x.findIndex(x=>x)+1)}
 else if(e.target.id=='qmore'){S.qm[k]=1;quiz();$('quiz').querySelectorAll('.qz')[5].querySelector('button').focus({preventScroll:true})}
 else if(e.target.id=='qagain'){for(const i in S.qz)if(i.startsWith(k+':'))delete S.qz[i];quiz();$('quiz').querySelector('.qz button').focus({preventScroll:true});$('quiz').parentNode.scrollIntoView({block:'start'})}
 else if(b&&!b.hasAttribute('aria-disabled')){const p=b.dataset.q.split(':');S.qz[p[0]+':'+p[1]]=+p[2];keep('quiz','data-q',quiz)}};
$('jump').onclick=e=>{const b=e.target.closest('[data-j]');if(b){const x=$(b.dataset.j),s=x.closest('section')||x;s.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})}};
$('q').oninput=e=>{const q=e.target.value.trim().toLowerCase(),h=$('hits');if(q.length<2){h.hidden=true;return}const r=[];ORDER.forEach(k=>SYS[k].topics.forEach((t,i)=>{const lv=(t.t+' '+SYS[k].n).toLowerCase().includes(q)?t.x.findIndex(x=>x):t.x.findIndex(x=>x&&x.toLowerCase().includes(q));if(lv>=0)r.push([k,i,t,lv])}));const cx=[];ORDER.forEach(k=>CLINIC[k].forEach(c=>{if((c.n+' '+c.k+' '+c.x.join(' ')+' '+(c.e||'')+' '+(c.w||'')+' '+(c.tr?c.tr.map(r=>r[0]).join(' '):'')).toLowerCase().includes(q))cx.push([k,c])}));const px=[];ORDER.forEach(k=>PLATES[k].forEach(([im,tt,P],t)=>Object.keys(P).forEach(p=>{if((P[p][0]+' '+P[p][2]+' '+P[p][3]).toLowerCase().includes(q))px.push([k,t,p,P[p],P[p][0].toLowerCase().includes(q)])})));px.sort((a,b)=>b[4]-a[4]);
 const nx=[];ORDER.forEach(k=>NUMS[k].forEach((n,i)=>{if((n[0]+' '+n[2]).toLowerCase().includes(q))nx.push([k,i,n])}));h.innerHTML=r.length+cx.length+px.length+nx.length?px.filter(x=>x[4]).slice(0,4).map(([k,t,p,P])=>`<button data-y="${k}:${t}:${p}">${P[0]}<br><small>${SYS[k].n}, on the picture</small></button>`).join('')+cx.slice(0,6).map(([k,c])=>`<button data-x="${k}:${CLINIC[k].indexOf(c)}">${c.n}<br><small>${SYS[k].n}, ${c.k.toLowerCase()}</small></button>`).join('')+nx.slice(0,4).map(([k,i,n])=>`<button data-n="${k}:${i}">${n[0]}: ${n[1]}<br><small>${SYS[k].n}, key number</small></button>`).join('')+r.slice(0,10).map(([k,i,t,l])=>`<button data-g="${k}:${i}:${l+1}">${t.t}<br><small>${SYS[k].n}, ${LEVELS[l].toLowerCase()} level</small></button>`).join(''):`<p>No topic mentions “${esc(e.target.value.trim())}”. Try a shorter word.</p>`;h.hidden=false};
$('hits').onclick=e=>{const w=e.target.closest('[data-n]');if(w){const[k,i]=w.dataset.n.split(':'),m=NUMS[k][i][3];$('hits').hidden=true;$('q').value='';if(dep(k)<m)S.d[k]=m;go(k);$('nums').scrollIntoView({block:'center'});return}const y=e.target.closest('[data-y]');if(y){const[k,t,p]=y.dataset.y.split(':'),m=PLATES[k][t][2][p][1];$('hits').hidden=true;$('q').value='';if(dep(k)<m)S.d[k]=m;pl={k,t:+t,p};go(k);$('plate').scrollIntoView({block:'start'});return}const z=e.target.closest('[data-x]');if(z){const[k,i]=z.dataset.x.split(':'),c=CLINIC[k][i];$('hits').hidden=true;$('q').value='';if(dep(k)<c.m)S.d[k]=c.m;ck='all';go(k);const a=[...$('clinic').querySelectorAll('h4')].find(h=>h.textContent==c.n);if(a)a.scrollIntoView({block:'center'});return}const b=e.target.closest('[data-g]');if(!b)return;const[k,i,l]=b.dataset.g.split(':');$('hits').hidden=true;$('q').value='';S.deep[k+i]=+l;S.open[k+i]=true;go(k);$('t-'+k+i).scrollIntoView({block:'start'})};
addEventListener('keydown',e=>{if(e.key=='Escape')$('hits').hidden=true});
document.addEventListener('click',e=>{if(!e.target.closest('.find'))$('hits').hidden=true});
addEventListener('hashchange',()=>{const k=location.hash.slice(1);if(SYS[k]&&k!=S.s)go(k)});
let lastW=0;const ro=new ResizeObserver(()=>{const p=$('plot');if(p&&p.clientWidth!=lastW){lastW=p.clientWidth;fig()}});
const start=o=>{load(o);const h=location.hash.slice(1);if(SYS[h])S.s=h;$('prof').value=S.p;all();ro.observe($('fig'))};
start();
}
