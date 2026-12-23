# letras-diferentes

Converta texto normal em **letras diferentes** Unicode para copiar e colar no Instagram, WhatsApp, TikTok, Discord e nicks de jogos. Biblioteca JavaScript + CLI, sem dependências, funciona offline.

Para ver todos os estilos no navegador, com prévia no celular e contador de limite, use o gerador de [Letras Diferentes](https://fontedeletra.com/letras-diferentes/).

## Recursos

- 20 estilos: negrito, itálico, cursiva, gótica, contorno, bolha, quadrada, larga, pequenas maiúsculas, invertida e mais
- Acentos ficam no lugar: `ação` vira `𝗮𝗰̧𝗮̃𝗼`
- `normalize()` volta ao texto comum (útil para editar uma bio antiga)
- `countChars()` conta como o Instagram (UTF-16): `𝓐` vale 2
- Molduras para nick: `꧁Ana꧂`, `★彡Ana彡★`
- Tipos TypeScript incluídos, Node 18+

## Instalação

```bash
npm install letras-diferentes
# ou use a CLI direto
npx letras-diferentes "Letras Diferentes"
```

## Uso (biblioteca)

```js
const ld = require('letras-diferentes');

ld.stylize('Letras Diferentes', 'cursiva-negrito'); // '𝓛𝓮𝓽𝓻𝓪𝓼 𝓓𝓲𝓯𝓮𝓻𝓮𝓷𝓽𝓮𝓼'
ld.allStyles('Ana', 'gotica');                     // [{ id, name, category, text }, ...]
ld.normalize('꧁𝓐𝓷𝓪꧂', { stripSymbols: true });     // 'Ana'
ld.countChars('𝓐𝓷𝓪');                              // { codePoints: 3, utf16: 6 }
ld.frame(ld.stylize('Ana', 'negrito'), 'asas');    // '꧁𝐀𝐧𝐚꧂'
ld.listStyles();                                   // ids, nomes e categorias
```

Também há nomes em português: `estilizar`, `todosEstilos`, `normalizar`, `contarCaracteres`, `moldura`, `listarEstilos`.

## Uso (CLI)

```text
letras-diferentes "Seu texto"              todos os estilos
letras-diferentes "Seu texto" -e cursiva   um estilo
letras-diferentes "Seu texto" -c gotica    uma categoria
letras-diferentes "Seu texto" -m asas      com moldura ꧁ ꧂
letras-diferentes -n "𝓐𝓷𝓪"                 volta ao normal
letras-diferentes --lista                  estilos e molduras
letras-diferentes "Oi" --json              saída JSON
```

## Estilos

| id | exemplo |
| --- | --- |
| negrito | 𝐋𝐞𝐭𝐫𝐚𝐬 |
| italico | 𝐿𝑒𝑡𝑟𝑎𝑠 |
| sans-negrito | 𝗟𝗲𝘁𝗿𝗮𝘀 |
| monoespacada | 𝙻𝚎𝚝𝚛𝚊𝚜 |
| cursiva | ℒℯ𝓉𝓇𝒶𝓈 |
| cursiva-negrito | 𝓛𝓮𝓽𝓻𝓪𝓼 |
| gotica | 𝔏𝔢𝔱𝔯𝔞𝔰 |
| gotica-negrito | 𝕷𝖊𝖙𝖗𝖆𝖘 |
| contorno | 𝕃𝕖𝕥𝕣𝕒𝕤 |
| bolha | Ⓛⓔⓣⓡⓐⓢ |
| quadrada-escura | 🅻🅴🆃🆁🅰🆂 |
| larga | Ｌｅｔｒａｓ |
| pequenas | Lᴇᴛʀᴀꜱ |
| invertida | sɐɹʇǝ˥ |

Veja a lista completa com `letras-diferentes --lista`.

## Dicas

- O `@` do Instagram não aceita letras Unicode; use no nome e na bio.
- Leitores de tela podem ler letras estilizadas de forma estranha. Use com moderação em textos importantes.
- Mais estilos para copiar: [Fontes de letras](https://fontedeletra.com/letras-diferentes/).

## English

`letras-diferentes` converts plain text into Unicode "fancy text" styles (bold, script, fraktur, double-struck, bubble, small caps, upside-down...), keeps diacritics, reverses styled text back to plain text and counts characters the way Instagram does. Zero dependencies, offline.

## Licença

MIT © Fonte de Letra

## Também disponível

- Extensão para VS Code: https://marketplace.visualstudio.com/items?itemName=nbkdevs.letras-diferentes
- Pacote Dart: https://pub.dev/packages/letras_diferentes
- Espelho no GitLab: https://gitlab.com/nbkdevs/letras-diferentes
- Estatísticas de downloads no npm: https://npmtrends.com/letras-diferentes
- Página do pacote no npm.io: https://npm.io/package/letras-diferentes
