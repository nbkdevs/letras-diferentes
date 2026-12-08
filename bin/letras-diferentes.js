#!/usr/bin/env node
'use strict';
const ld = require('../lib/index.js');

const HELP = `letras-diferentes ${ld.version}
Converte texto em letras diferentes (Unicode) para copiar e colar.

Uso:
  letras-diferentes "Seu texto"              mostra o texto em todos os estilos
  letras-diferentes "Seu texto" -e cursiva   só um estilo (veja --lista)
  letras-diferentes "Seu texto" -c gotica    só uma categoria
  letras-diferentes "Seu texto" -m asas      adiciona moldura (꧁ ꧂)
  letras-diferentes -n "𝓐𝓷𝓪"                 volta ao texto normal
  echo "texto" | letras-diferentes           lê da entrada padrão
Opções:
  -e, --estilo <id>     estilo            -c, --categoria <id>  categoria
  -m, --moldura <id>    moldura           -n, --normalizar      volta ao normal
  -s, --sem-simbolos    com -n, remove símbolos e emojis
  -l, --lista           lista estilos e molduras
  -j, --json            saída em JSON     -h, --help            ajuda
`;

function parse(argv) {
  const o = { text: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    const next = () => { if (i + 1 >= argv.length) throw new Error(`Falta valor para ${a}`); return argv[++i]; };
    if (a === '-h' || a === '--help') o.help = true;
    else if (a === '-v' || a === '--version') o.version = true;
    else if (a === '-l' || a === '--lista') o.list = true;
    else if (a === '-j' || a === '--json') o.json = true;
    else if (a === '-n' || a === '--normalizar') o.normalize = true;
    else if (a === '-s' || a === '--sem-simbolos') o.strip = true;
    else if (a === '-e' || a === '--estilo') o.style = next();
    else if (a === '-c' || a === '--categoria') o.category = next();
    else if (a === '-m' || a === '--moldura') o.frame = next();
    else o.text.push(a);
  }
  return o;
}

function readStdin() {
  return new Promise((resolve) => {
    if (process.stdin.isTTY) return resolve('');
    let d = '';
    process.stdin.setEncoding('utf8');
    process.stdin.on('data', (c) => (d += c));
    process.stdin.on('end', () => resolve(d.replace(/\n$/, '')));
  });
}

async function main() {
  const o = parse(process.argv.slice(2));
  if (o.help) return void process.stdout.write(HELP);
  if (o.version) return void console.log(ld.version);
  if (o.list) {
    if (o.json) return void console.log(JSON.stringify({ styles: ld.listStyles(), frames: ld.listFrames() }, null, 2));
    console.log('Estilos:');
    ld.listStyles().forEach((s) => console.log(`  ${s.id.padEnd(22)} ${s.category.padEnd(10)} ${ld.stylize(s.name, s.id)}`));
    console.log('Molduras:');
    ld.listFrames().forEach((f) => console.log(`  ${f.id.padEnd(22)} ${f.left}texto${f.right}`));
    return;
  }
  let text = o.text.join(' ') || (await readStdin());
  if (!text) { process.stderr.write(HELP); process.exitCode = 1; return; }
  if (o.normalize) {
    const plain = ld.normalize(text, { stripSymbols: o.strip });
    return void console.log(o.json ? JSON.stringify({ text: plain }) : plain);
  }
  const wrap = (t) => (o.frame ? ld.frame(t, o.frame) : t);
  if (o.style) {
    const t = wrap(ld.stylize(text, o.style));
    return void console.log(o.json ? JSON.stringify({ id: o.style, text: t, count: ld.countChars(t) }) : t);
  }
  const rows = ld.allStyles(text, o.category).map((r) => ({ ...r, text: wrap(r.text) }));
  if (o.json) return void console.log(JSON.stringify(rows, null, 2));
  rows.forEach((r) => console.log(`${r.id.padEnd(22)} ${r.text}`));
}

main().catch((e) => { console.error(`erro: ${e.message}`); process.exitCode = 1; });
