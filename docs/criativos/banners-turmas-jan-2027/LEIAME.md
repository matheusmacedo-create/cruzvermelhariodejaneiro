# Banners das turmas abertas — janeiro de 2027

Um banner por turma aberta na escola em 05/12/2026, no mesmo desenho dos banners de novembro e dezembro
(`../banners-turmas-nov-dez-2026/`, de onde continua vindo o da Lei Lucas de 09/12, ainda aberta):

| Arte | Curso | Turma | Leva a |
|---|---|---|---|
| `basico-*` | Primeiros Socorros Básico | sexta, 08/01, 9h às 17h | checkout |
| `lei-lucas-*` | Primeiros Socorros Lei Lucas | quinta, 14/01, 9h às 17h | checkout |
| `cuidador-*` | Complementação Cuidador de Idosos | início em 15/01, sextas, 9h às 17h (100 horas, 13 encontros) | página do curso na Escola |
| `puncao-*` | Punção Venosa | sábado, 16/01, 9h às 17h | checkout |
| `curativos-*` | Curativos e Tratamento de Feridas | sábado, 30/01, 9h às 17h | checkout |

- `banner.html` é a fonte (a lista `BANNERS` tem uma entrada por turma; `cert` troca a linha "8 horas · aula prática");
  `node render.js` (Playwright) regenera os PNG de computador (1920x640) e de celular (1080x1420).
- No site: `site/matricula-cursos-presenciais/img/banner-<turma>-{1920,960,celular-1080,celular-540}.webp` (WebP 80).
- Datas e horários: os da página pública de cada curso na escola, os mesmos do `oferta.json` sincronizado no mesmo dia.
- **Complementação Cuidador de Idosos**: a escola trocou o curso de 160 horas por este, de 100 horas, só para quem já
  tem certificado de cuidador com menos de 160 horas. O catálogo do site (`cursos.json`) ainda vende o curso antigo, então
  este banner leva à página do curso na Escola, não ao checkout. Quando o catálogo for atualizado, troque o `href` em
  `site/index.html`. A data é a da escola (15/01); o painel do Palácio mostrava 09/01 no dia do pedido.
- Cada banner sai sozinho à meia-noite do dia da aula (quando as inscrições fecham). Depois de 30/01 a home fica sem banner.
- Se uma turma lotar ou mudar de data, tire o `<a class="hp-banner-turma">` dela de `site/index.html` (ou refaça a arte)
  e publique a home: o banner não lê o `oferta.json`.
- Como nos anteriores, ficaram de fora "certificado internacional" e "vagas limitadas".
