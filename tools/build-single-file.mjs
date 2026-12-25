// Packs the whole atlas into one HTML file that works offline: node tools/build-single-file.mjs
// Node 18 or later, no dependencies. Output: share/physiology-atlas.html
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = p => fs.readFileSync(path.join(root, p));
const text = p => read(p).toString('utf8');
const b64 = p => read(p).toString('base64');
const swap = (s, from, to) => {
  if (!s.includes(from)) throw new Error('Not found, so the bundle would be broken: ' + from);
  return s.split(from).join(to);
};
const safe = s => s.replace(/<\/script/gi, '<\\/script').replace(/<!--/g, '<\\!--');

let html = text('index.html');

// fonts
const css = text('vendor/fonts.css').replace(/url\((fonts\/[^)]+)\)/g, (_, f) => `url(data:font/woff2;base64,${b64('vendor/' + f)})`);
html = swap(html, '<link href="vendor/fonts.css" rel="stylesheet">', '<style>' + css + '</style>');

// pictures
const pics = Object.fromEntries(fs.readdirSync(path.join(root, 'img')).filter(f => f.endsWith('.webp')).map(f => [f.slice(0, -5), 'data:image/webp;base64,' + b64('img/' + f)]));
html = swap(html, 'src="img/poster.webp"', `src="${pics.poster}"`);
delete pics.poster;

// 3D models: repacked without loss so that they compress better, then gzip and base64.
// Points are stored in the order the triangles use them, as differences from the point before.
// The page undoes this when a layer is opened. Every point, normal and triangle stays the same.
const bytes = (list, n) => { const o = Buffer.alloc(list.length * n); list.forEach((v, i) => { for (let k = 0; k < n; k++) o[k * list.length + i] = v >>> 8 * k & 255; }); return o; };
function pack(j) {
  const raw = Uint8Array.from(Buffer.from(j.b64, 'base64')).buffer, out = [];
  for (const [, , , nv, nf, big, o1, o2, o3] of j.parts) {
    const P = new Uint16Array(raw, o1, nv * 3), N = new Uint8Array(raw, o2, nv * 4), T = new (big ? Uint32Array : Uint16Array)(raw, o3, nf * 3);
    const place = new Int32Array(nv).fill(-1), order = [], tri = [];
    let next = 0;
    const put = v => { place[v] = order.length; order.push(v); };
    for (const v of T) { if (place[v] < 0) put(v); const i = place[v]; tri.push(next - i); if (i === next) next++; }
    for (let v = 0; v < nv; v++) if (place[v] < 0) put(v);
    const pos = [], nor = [];
    for (let k = 0; k < 3; k++) order.forEach((v, i) => { const d = (P[v * 3 + k] - (i ? P[order[i - 1] * 3 + k] : 0)) << 16 >> 16; pos.push((d << 1 ^ d >> 15) & 65535); });
    for (let k = 0; k < 4; k++) order.forEach((v, i) => nor.push(N[v * 4 + k] - (i ? N[order[i - 1] * 4 + k] : 0) & 255));
    out.push(bytes(pos, 2), bytes(nor, 1), bytes(tri, 3));
  }
  return Buffer.concat(out);
}
const models = fs.readdirSync(path.join(root, 'models')).filter(f => f.endsWith('.mesh.json'));
const data = models.map(f => {
  const j = JSON.parse(text('models/' + f));
  const head = JSON.stringify({ lo: j.lo, hi: j.hi, parts: j.parts });
  return `<script type="text/plain" id="model-${f.split('.')[0]}">${head}\n${zlib.gzipSync(pack(j), { level: 9 }).toString('base64')}</script>`;
}).join('\n');
const helper = `<script>const PICS=${JSON.stringify(pics)};
async function model(name){const [head,b64]=document.getElementById('model-'+name).textContent.split('\\n'),j=JSON.parse(head),t=atob(b64),z=new Uint8Array(t.length);for(let i=0;i<t.length;i++)z[i]=t.charCodeAt(i);
const s=new Uint8Array(await new Response(new Response(z).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());let size=0;for(const p of j.parts)size=Math.max(size,p[8]+p[4]*(p[5]?12:6));const b=new ArrayBuffer(size);let at=0;
for(const [,,,nv,nf,big,o1,o2,o3] of j.parts){const P=new Uint16Array(b,o1,nv*3),N=new Uint8Array(b,o2,nv*4),T=new (big?Uint32Array:Uint16Array)(b,o3,nf*3),n3=nv*3,m3=nf*3;
for(let k=0,i=at;k<3;k++)for(let v=0,x=0;v<nv;v++,i++){const d=s[i]|s[i+n3]<<8;x+=d>>1^-(d&1);P[v*3+k]=x}at+=n3*2;
for(let k=0,i=at;k<4;k++)for(let v=0,x=0;v<nv;v++,i++){x+=s[i];N[v*4+k]=x}at+=nv*4;
for(let i=0,next=0;i<m3;i++){const v=next-(s[at+i]|s[at+i+m3]<<8|s[at+i+m3*2]<<16);T[i]=v;if(v===next)next++}at+=m3*3}
j.buf=b;return j}</script>`;

// scripts
html = html.replace(/<script src="([^"]+)"><\/script>/g, (_, src) => {
  let s = text(src);
  if (src === 'js/body.js') s = swap(s, "const r=await fetch('models/'+name+'.mesh.json');if(!r.ok)throw Error(r.status);const j=await r.json(),t=atob(j.b64),a8=new Uint8Array(t.length);for(let i=0;i<t.length;i++)a8[i]=t.charCodeAt(i);const b=a8.buffer;j.b64=''", 'const j=await model(name),b=j.buf');
  if (src === 'js/app.js') s = swap(s, 'src="img/${img}.webp"', 'src="${PICS[img]}"');
  return '<script>' + safe(s) + '</script>';
});
const first = html.indexOf('<script>');
html = html.slice(0, first) + data + '\n' + helper + '\n' + html.slice(first);

if (/src="(js|img|vendor|models)\//.test(html)) throw new Error('A local file is still referenced');
fs.mkdirSync(path.join(root, 'share'), { recursive: true });
fs.writeFileSync(path.join(root, 'share/physiology-atlas.html'), html);
console.log('share/physiology-atlas.html', (html.length / 1e6).toFixed(1), 'MB');
