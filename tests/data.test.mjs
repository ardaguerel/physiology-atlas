// node --test : checks that the content files fit together
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const files = ['content', 'plates', 'pins', 'clinic', 'research', 'more', 'sources', 'quiz'];
const code = files.map(f => fs.readFileSync(path.join(root, 'js', f + '.js'), 'utf8')).join('\n');
const D = vm.runInNewContext(code + ';({ORDER,PROFILES,SYS,REFS,PLATES,PINPOS,NUMS,CLINIC,QUIZ})', {});

test('every system has all its parts', () => {
  assert.equal(D.ORDER.length, 15);
  for (const k of D.ORDER) for (const n of ['SYS', 'PLATES', 'NUMS', 'CLINIC', 'QUIZ']) assert.ok(D[n][k], `${n} is missing ${k}`);
});
test('every profession has a depth from 1 to 4 for every system', () => {
  for (const [name, d] of Object.values(D.PROFILES)) {
    assert.equal(d.length, D.ORDER.length, name);
    for (const x of d) assert.ok(x >= 1 && x <= 4, name);
  }
});
test('references exist', () => {
  for (const k of D.ORDER) for (const r of [...D.SYS[k].ref, ...D.SYS[k].topics.flatMap(t => t.r)]) assert.ok(D.REFS[r], `${k}: ${r}`);
});
test('every labelled part has a pin and every picture exists', () => {
  for (const k of D.ORDER) for (const [img, , parts] of D.PLATES[k]) {
    assert.ok(fs.existsSync(path.join(root, 'img', img + '.webp')), img);
    for (const p in parts) assert.ok(D.PINPOS[img]?.[p], `${img}: ${p}`);
  }
});
test('five basic and three advanced questions per system, no repeats', () => {
  const seen = new Set();
  for (const k of D.ORDER) {
    assert.equal(D.QUIZ[k].e.length, 5, k);
    assert.equal(D.QUIZ[k].h.length, 3, k);
    for (const q of [...D.QUIZ[k].e, ...D.QUIZ[k].h]) {
      assert.equal(q.length, 6, q[1]);
      assert.ok(D.SYS[k].topics[q[0]], q[1]);
      assert.equal(new Set(q.slice(2, 5)).size, 3, q[1]);
      assert.ok(!seen.has(q[1]), q[1]);
      seen.add(q[1]);
    }
  }
});
test('links are https', () => {
  for (const k of D.ORDER) for (const n of D.NUMS[k]) if (n[4]) assert.match(n[4], /^https:\/\//, n[0]);
});
test('the right answer is not the longest one too often', () => {
  const all = D.ORDER.flatMap(k => [...D.QUIZ[k].e, ...D.QUIZ[k].h]);
  const longest = all.filter(q => q[2].length > Math.max(q[3].length, q[4].length)).length;
  assert.ok(longest <= 45, `${longest} of ${all.length}; chance would give about 40`);
});
test('every key number and every example has a source', () => {
  for (const k of D.ORDER) {
    for (const n of D.NUMS[k]) assert.match(n[4] || '', /^https:\/\//, `${k}: ${n[0]}`);
    for (const c of D.CLINIC[k]) assert.match(c.u || c.rd || '', /^https:\/\//, `${k}: ${c.n}`);
  }
});
test('related topics of diseases and products exist', () => {
  const topics = new Set(D.ORDER.flatMap(k => D.SYS[k].topics.map(t => t.t)));
  for (const k of D.ORDER) for (const c of D.CLINIC[k]) if (c.b !== undefined) assert.ok(topics.has(c.b), `${c.n}: ${c.b}`);
});
test('every product has a Türkiye status with well-formed links, and no example repeats', () => {
  const names = new Set();
  for (const k of D.ORDER) for (const c of D.CLINIC[k]) {
    assert.ok(!names.has(c.n), c.n);
    names.add(c.n);
    if (c.k === 'Disease') continue;
    assert.ok(c.tr?.length, c.n);
    for (const [text, url, official] of c.tr) {
      assert.match(text, /\.$/, c.n);
      if (url) assert.match(url, /^https:\/\//, c.n);
      if (official) assert.match(url, /\.gov\.tr\//, c.n);
    }
  }
});
