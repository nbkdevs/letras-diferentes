'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const path = require('node:path');
const ld = require('../lib/index.js');

test('stylize maps letters and digits', () => {
  assert.equal(ld.stylize('Abc 1', 'negrito'), '𝐀𝐛𝐜 𝟏');
  assert.equal(ld.stylize('Hello', 'cursiva'), 'ℋℯ𝓁𝓁ℴ');
  assert.equal(ld.stylize('Zap', 'gotica'), 'ℨ𝔞𝔭');
});
test('accents stay on their letters', () => {
  const s = ld.stylize('ação', 'sans-negrito');
  assert.equal(s.normalize('NFD').match(/[\u0300-\u036f]/g).length, 2);
  assert.equal(ld.normalize(s), 'ação');
});
test('normalize round-trips every style except lossy ones', () => {
  for (const { id } of ld.listStyles()) {
    if (['invertida', 'bolha-escura', 'quadrada', 'quadrada-escura', 'pequenas', 'parenteses'].includes(id)) continue;
    assert.equal(ld.normalize(ld.stylize('Letras Diferentes 2026', id)), 'Letras Diferentes 2026', id);
  }
});
test('normalize can strip symbols', () => {
  assert.equal(ld.normalize('꧁𝓐𝓷𝓪 ❤ 𝔇𝔞𝔯𝔨꧂', { stripSymbols: true }), 'Ana Dark');
});
test('invertida reverses', () => {
  assert.equal(ld.stylize('ab', 'invertida'), 'qɐ');
});
test('countChars reports utf16 like Instagram', () => {
  assert.deepEqual(ld.countChars('𝓐𝓷𝓪'), { codePoints: 3, utf16: 6 });
});
test('allStyles returns 20 styles and filters by category', () => {
  assert.equal(ld.allStyles('x').length, 20);
  assert.ok(ld.allStyles('x', 'gotica').every((s) => s.category === 'gotica'));
});
test('frame and errors', () => {
  assert.equal(ld.frame('Ana', 'asas'), '꧁Ana꧂');
  assert.throws(() => ld.stylize('a', 'nope'), /Estilo desconhecido/);
  assert.equal(ld.estilizar, ld.stylize);
});
test('cli works', () => {
  const bin = path.join(__dirname, '..', 'bin', 'letras-diferentes.js');
  assert.equal(execFileSync('node', [bin, 'Oi', '-e', 'negrito']).toString().trim(), '𝐎𝐢');
  assert.equal(execFileSync('node', [bin, '-n', '𝐎𝐢']).toString().trim(), 'Oi');
  assert.match(execFileSync('node', [bin, '--lista']).toString(), /cursiva-negrito/);
  assert.equal(JSON.parse(execFileSync('node', [bin, 'a', '-j'])).length, 20);
  assert.equal(execFileSync('node', [bin], { input: 'Oi\n' }).toString().split('\n').length, 21);
});
