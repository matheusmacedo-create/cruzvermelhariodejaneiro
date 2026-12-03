# Padrão dos guias gratuitos

Criado em 11/11/2026, a pedido do Matheus. Um guia gratuito é sempre o mesmo conjunto de quatro peças. Guia novo
repete as quatro, sem inventar formato.

| Peça | O que é | Onde mora |
| --- | --- | --- |
| 1. Página | O guia completo, com fontes, fotos, perguntas e respostas. É o que o Google e os anúncios do Ad Grants encontram. | `site/institucional.json` → `scripts/gerar_institucional.py` |
| 2. PDF | Duas folhas A4 para imprimir e marcar e uma terceira com todas as fontes. É o resumo da página, não outra versão dela. | `guias/<slug>.json` → `scripts/gerar_guia_pdf.py` |
| 3. Entrega | A caixa que pede o e-mail, o aceite e a mensagem com o botão de baixar. | Redação, `lib/newsletter/materiais.ts` |
| 4. Medida | Dois eventos no GA4: `<id>_pedir` (deixou o e-mail) e `<id>_baixar` (tocou no botão). | `docs/rastreamento.md` |

## 1. A página

Endereço curto, com o termo que as pessoas buscam (`/mochila-de-emergencia/`). Seções, nesta ordem:

1. **O que é**, em um parágrafo que responde à busca.
2. **A lista**, numa tabela de três colunas (item, quanto, detalhe) ou num `<ul>`. É dela que o PDF sai.
3. **Como fazer**: montar, guardar, conferir.
4. **Para cada pessoa**: bebês, idosos, pessoas com deficiência, animais (quando couber).
5. **Quando usar**, com os telefones 192, 193 e 199.
6. **Aprenda**, com o convite do curso e a frase de que o curso é pago e vendido pela escola.
7. Perguntas e respostas, fontes e páginas relacionadas.

A caixa de pedido do PDF aparece duas vezes (27/11/2026): logo abaixo do título, posta pelo gerador
(`material_do_alto`), e na seção `#baixar`. No celular, a da seção ficava de 4 a 7 telas abaixo do topo. É a mesma
caixa, com o mesmo aceite; o gerador sai com erro se o formato dela mudar.

Guia de saúde ou de emergência entra também em `CONVITE_APOIO`, no gerador (19/11/2026): ganha a linha "Doe a partir
de R$ 5" depois do índice e o bloco "Este guia é gratuito" depois da seção `#baixar`. Guia de assunto sensível (como
`/onde-buscar-ajuda/`) e guia da escola ficam de fora.

Toda afirmação de saúde ou de segurança tem fonte oficial com link, e passa por revisão de fatos antes de publicar.

## 2. O PDF

A ficha `guias/<slug>.json` diz o que vai em cada folha; o desenho fica só no gerador. Blocos disponíveis:

| Bloco | Para quê |
| --- | --- |
| `lista_detalhada` | A lista principal, com quadradinho, quantidade e motivo. Com `da_pagina`, lê a tabela da página. |
| `lista_curta` | Itens de uma linha, em duas colunas. Com `sem_fonte`, tira o “(St John)” do fim de cada item. |
| `passos` | O que fazer, em ordem numerada. |
| `aviso` | Um recado em destaque. |
| `familia_e_emergencia` | Telefones da família para preencher e os telefones de emergência. Aceita `titulo`, `ponto_de_encontro` e `dica`. |
| `datas` | As datas em que a família conferiu. |
| `curso` | O convite do curso, igual em todos. |
| `checklist` | O que fazer, com quadradinho: título e uma linha de detalhe, sem a coluna "quanto" (11/11/2026, Lei Lucas). |
| `ficha` | Tabela para preencher: `colunas` e `linhas` em branco, ou `rotulos` na 1ª coluna; `altura_mm` opcional. |
| `campos` | Rótulos com uma linha ao lado para escrever ("Escola:", "Ponto de encontro:"). |
| `perguntas` | Perguntas numeradas, com uma linha de explicação e `linhas` para a resposta (plano de contingência). |
| `emergencia` | O cartaz: `passos` à esquerda, `telefones` e um `campo` para preencher à direita, num quadro vermelho. |

Com `"capa"` na ficha, o gerador grava também a folha 1 em WebP de 480 × 679, que a página mostra ao lado do formulário.

Regras fixas:

- **Duas folhas de conteúdo e uma de fontes.** Não coube, encurta-se o texto, não a letra. O gerador sai com erro
  se passar.
- **Todas as fontes, no papel.** A última folha é montada sozinha com as fontes da página, nome e endereço por
  extenso. Antes de gerar, confira se cada endereço ainda responde; fonte que saiu do ar se troca na página.
- **Letra de 10 pt para cima** (o detalhe de cada item, 9,2 pt), alto contraste, nada que dependa de cor: o público
  tem mais de 50 anos.
- **A lista vem da página** (`da_pagina`), para o papel e a tela nunca dizerem coisas diferentes.
- **Sem texto de tela no papel** ("veja abaixo", "clique"). O gerador acusa; a troca vai em `no_papel`, na ficha.
- **Identidade, do Manual de Identidade Institucional, edição de 2022** (págs. 17 a 22): Montserrat nos títulos e
  Open Sans no texto; vermelho RGB 227/34/25 só em filete e detalhe, cinza-escuro `#1f2324` no texto, cinza
  `#a7afb2` nos fios e azul-marinho `#011e41` nos subtítulos; o emblema só dentro do logotipo, nunca solto.
  **O logotipo é sempre o da filial, com “Rio de Janeiro”** (decisão do Matheus, 11/11/2026), mesmo onde o manual
  pede o logotipo nacional sem o nome da filial. Caixa de
  primeiros socorros se marca com cruz branca em fundo verde.
- **Nome do arquivo:** `<slug>-cruz-vermelha-rj.pdf`, na pasta da página. Depois de publicado, o endereço não muda.
- **Rodapé:** de quem são as listas, onde estão as fontes, a data e "Pode copiar e distribuir, sem alterar".

Gerar e conferir: `python3 scripts/gerar_guia_pdf.py <slug>` e `pdffonts` no arquivo (todas as fontes TrueType).

## 3. A entrega e 4. a medida

Um registro novo em `lib/newsletter/materiais.ts`, na Redação, copiando o do kit de emergência: nome, arquivo,
texto do aceite, recados, e-mail e o evento `<id>_pedir`. A ordem de publicação é a de sempre: o PDF no ar, depois
a página que aponta para ele, depois o PR da Redação, por fim os sitemaps.

## Estado dos guias

| Guia | Página | PDF no padrão | Entrega por e-mail |
| --- | --- | --- | --- |
| Kit de emergência | no ar | PDF próprio, de antes do padrão (`gerar_pdf_kit.py`) | sim |
| Mochila de emergência | no ar; seção `#baixar` com o formulário gerada e não publicada (11/11/2026) | no padrão, com capa, gerado e não publicado | sim: formulário na página e caixa nas matérias da sirene e de deslizamento (não publicado) |
| Kit de primeiros socorros | no ar | **primeiro guia completo no padrão, gerado e não publicado** | sim: formulário na página e caixa nas matérias de primeiros socorros (não publicado) |
| Lei Lucas para escolas | `/lei-lucas-para-escolas/`, gerada e não publicada (11/11/2026) | no padrão, gerado e não publicado: checklist, ficha dos capacitados e cartaz de emergência | sim (não publicado) |
| Plano de contingência | `/plano-de-contingencia/`, gerada e não publicada (11/11/2026) | no padrão, gerado e não publicado: perguntas com linhas, ficha de quem faz o quê e níveis de alerta | sim (não publicado) |
| Quando ligar 192 | `/quando-ligar-192/`, gerada e não publicada (11/11/2026) | no padrão, gerado e não publicado: cartaz com o que dizer ao 192, teste SAMU, sinais de infarto e engasgo | sim: formulário na página e caixa nas matérias de AVC, infarto, engasgo e desmaio (não publicado) |
| Verão seguro no Rio | `/verao-seguro/`, gerada e não publicada (11/11/2026) | no padrão, gerado e não publicado | sim: formulário na página e caixa nas matérias de calor, insolação, afogamento e praia (não publicado) |
| Plano familiar de emergência | `/plano-familiar-de-emergencia/`, gerada e não publicada (11/11/2026) | no padrão, gerado e não publicado: ficha para a família preencher | sim: formulário na página e caixa nas matérias do plano, dos alertas e dos estágios (não publicado) |
| Guia do cuidador de idosos | `/cuidador-de-idosos/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado | sim: formulário na página e caixa em 5 matérias de cuidado com idosos (não publicado) |
| Acidentes em casa | `/acidentes-em-casa/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: cartaz das picadas e do choque elétrico | sim: formulário na página e caixa nas matérias de cobra, escorpião e choque (não publicado) |
| A Cruz Vermelha em uma página | `/cartaz-da-cruz-vermelha/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: princípios, emblemas, Movimento e linha do tempo, tirados das páginas institucionais | sim: formulário na página e caixa em 19 matérias de história, Movimento e direito humanitário (não publicado) |
| Checklist contra a dengue | `/checklist-dengue/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado | sim: formulário na página e caixa na matéria da dengue (não publicado) |
| Guia do bombeiro civil | `/guia-do-bombeiro-civil/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: guia do bombeiro civil no Rio de Janeiro | sim: formulário na página; caixa nas matérias: as 6 matérias de bombeiro civil, brigada e Lei Kiss (não publicado) |
| Guia dos cursos | `/guia-dos-cursos/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: quadro dos cursos presenciais e para quem é cada um | sim: formulário na página; caixa nas matérias: as 8 matérias de curso (nas que são advertorial a caixa não aparece) (não publicado) |
| Onde buscar ajuda | `/onde-buscar-ajuda/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: cartaz de telefones e serviços gratuitos no Rio | sim: formulário na página; caixa nas matérias: Setembro Amarelo, CAPS, DEAM Digital e Alcoólicos Anônimos (não publicado) |
| RCP e manobra de Heimlich | `/rcp-e-manobra-de-heimlich/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: cartaz da massagem cardíaca e do desengasgo | sim: formulário na página; caixa nas matérias: nenhuma (pedido só na página; buscas "manobra de heimlich", 33 mil/mês, e "rcp", 27 mil) (não publicado) |
| Intoxicação alimentar | `/intoxicacao-alimentar/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: cozinha segura, o que fazer e sinais de alerta | sim: formulário na página; caixa nas matérias: nenhuma (busca "intoxicação alimentar", 60 mil/mês, 165 mil em dezembro) (não publicado) |
| Febre em criança | `/febre-em-crianca/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: o que fazer, sinais de alerta e ficha da febre | sim: formulário na página; caixa nas matérias: nenhuma (busca "febre em criança", 22 mil/mês) (não publicado) |
| Pressão alta e pressão baixa | `/pressao-alta-e-pressao-baixa/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: como medir, o que fazer e diário da pressão | sim: formulário na página; caixa nas matérias: nenhuma (buscas "pressão baixa o que fazer", 18 mil/mês, e "pressão alta o que fazer", 10 mil) (não publicado) |
| Queimaduras | `/queimaduras/`, gerada e não publicada (12/11/2026) | no padrão, gerado e não publicado: cartaz do que fazer e do que não fazer | sim: formulário na página; caixa nas matérias: nenhuma (buscas "queimadura de segundo grau", 4 mil/mês, e "queimadura de sol", 27 mil em dezembro) (não publicado) |
| El Niño: como se preparar | `/el-nino/`, no ar desde 24/11/2026 | no padrão, no ar: checklist da casa pronta, o que fazer no calor forte, na chuva forte e na fumaça | sim: formulário na página; caixa nas matérias: nenhuma ainda (buscas "el nino", 165 mil em outubro de 2026, e "el nino 2026", 74 mil). Os outros guias ainda não mostram o link para ele: ver `scripts/publicacao-el-nino.txt` |
| Curso de primeiros socorros: como escolher | `/curso-de-primeiros-socorros/`, no ar desde 27/11/2026 | no padrão, gerado e não publicado: o que o curso deve ensinar, o quadro gratuito, pago, online e presencial e as perguntas antes da matrícula | sim: formulário na página; caixa nas matérias: nenhuma (busca no Brasil: "curso de primeiros socorros", 6,6 mil/mês) (não publicado) |
| Curso de cuidador de idosos: como escolher | `/curso-de-cuidador-de-idosos/`, no ar desde 27/11/2026 | no padrão, gerado e não publicado: o quadro para comparar, o que um bom curso ensina e as 10 perguntas antes da matrícula | sim: formulário na página; caixa nas matérias: nenhuma (busca no Brasil: "curso de cuidador de idosos", 12 mil/mês) (não publicado) |
| Cuidador de idosos: a profissão | `/profissao-cuidador-de-idosos/`, no ar desde 27/11/2026 | no padrão, gerado e não publicado: os direitos da Lei Complementar 150 e a ficha de combinados entre a família e o cuidador | sim: formulário na página; caixa nas matérias: nenhuma (busca no Brasil: "quanto ganha um cuidador de idosos", 3,6 mil/mês) (não publicado) |
| Bombeiro civil: profissão e curso | `/curso-de-bombeiro-civil/`, no ar desde 27/11/2026 | no padrão, gerado e não publicado: o caminho em sete passos, os direitos da Lei 11.901 e as perguntas antes de pagar a matrícula | sim: formulário na página; caixa nas matérias: nenhuma (busca no Brasil: "curso de bombeiro civil", 12 mil/mês, e "quanto ganha um bombeiro civil", 8 mil) (não publicado) |
| Brigada de incêndio | `/brigada-de-incendio/`, no ar desde 27/11/2026 | no padrão, gerado e não publicado: o checklist de quem precisa montar a brigada e a ficha dos brigadistas | sim: formulário na página; caixa nas matérias: nenhuma (busca no Brasil: "curso de brigadista", 3,6 mil/mês) (não publicado) |
| Como ser socorrista | `/como-ser-socorrista/`, no ar desde 27/11/2026 | no padrão, gerado e não publicado: o quadro dos quatro caminhos e as perguntas antes de pagar um curso de APH | sim: formulário na página; caixa nas matérias: nenhuma (busca no Brasil: "curso de aph", 3,6 mil/mês, e "curso de socorrista", 2,9 mil) (não publicado) |
| Babá e cuidador infantil | `/curso-de-baba/`, no ar desde 27/11/2026 | no padrão, gerado e não publicado: a ficha da criança, a casa segura por idade e o que o curso deve ensinar | sim: formulário na página; caixa nas matérias: nenhuma (busca no Brasil: "curso de babá", 1,6 mil/mês, e "curso de cuidador infantil", mil) (não publicado) |
| Cartaz de desengasgo | `/cartaz-de-desengasgo/`, gerada e não publicada (03/12/2026) | no padrão, gerado e não publicado: cartaz do desengasgo em adulto, criança e bebê, com lugar para o endereço. Só texto (o gerador não desenha), e não é o modelo oficial da Lei nº 15.556/2026 | sim: formulário na página; caixa nas matérias: nenhuma. O registro na Redação (`CARTAZ_DE_DESENGASGO`) está escrito e não foi commitado nem publicado |
| Lei 15.556/2026 (a lei do engasgo) | `/lei-15556/`, gerada e não publicada (03/12/2026) | sem PDF | não tem caixa; aponta para a do cartaz de desengasgo |
| Lei do engasgo: bares e restaurantes | `/lei-do-engasgo-bares-e-restaurantes/`, gerada e não publicada (03/12/2026) | sem PDF | não tem caixa; aponta para a do cartaz de desengasgo |
| Treinamento de desengasgo | `/treinamento-de-desengasgo/`, gerada e não publicada (03/12/2026) | sem PDF | não tem caixa; o contato é o pedido de turma fechada e o chat |
| Campanha Recrutando Anjos | `/recrutando-anjos/`, gerada e não publicada (03/12/2026) | sem PDF | não tem caixa; aponta para a do cartaz de desengasgo |
| Primeiros socorros para gestantes | `/primeiros-socorros-para-gestantes/`, gerada e não publicada (03/12/2026) | sem PDF | não tem caixa |

Os quatro últimos e a entrega da mochila saíram juntos em 11/11/2026 (pedido do Matheus: mais guias, mais matérias com
caixa de e-mail). A lista de publicação é `scripts/publicacao-guias-novembro.txt`. O conteúdo de saúde do cartaz
"Quando ligar 192" (as manobras de engasgo, sobretudo) e do guia do verão precisa do visto de um instrutor da escola
antes de ir ao ar: as pendências de cada um estão em `notas_internas`, em `site/institucional.json`.

A segunda leva (12/11/2026: cuidador de idosos, acidentes em casa, a Cruz Vermelha em uma página e a dengue) tem a
lista em `scripts/publicacao-guias-novembro-2.txt`. Com ela e com a caixa do kit Lei Lucas em três matérias, a Redação
passa a ter caixa de material em 58 matérias.

A terceira leva (12/11/2026) tem a lista em `scripts/publicacao-guias-novembro-3.txt`. Cinco dos oito guias dela
nasceram das buscas mais fortes do Google no Brasil (Planejador de palavras-chave do Google Ads, média de 12 meses até
10/2026) e não têm matéria correspondente: são pedidos só na página. Com os outros três, a Redação passa a ter 76
matérias na lista de caixas de material.

O guia do El Niño (24/11/2026, pedido do Matheus) tem a lista em `scripts/publicacao-el-nino.txt`. É o primeiro guia com
texto que envelhece: a seção "Como está o El Niño agora" cita os boletins de novembro de 2026 e precisa ser revista a
cada boletim da NOAA (o próximo é de 10/12/2026). O que conferir está em `notas_internas`.

Os sete guias de profissão e curso (27/11/2026, pedido do Matheus: matérias para receber o tráfego do Ad Grants no Brasil
inteiro e captar contato) têm a lista em `scripts/publicacao-guias-profissao-e-curso.txt`. Nasceram das buscas por
curso no Planejador de palavras-chave (Brasil, média de 12 meses até 10/2026) e são pedidos só na página. Três regras
que valem para eles: a escola só é convidada para o curso que de fato vende (não vende APH, socorrista, brigadista,
babá nem curso online); o curso de Bombeiro Civil da escola não é convidado em nenhum deles, pelo motivo registrado
em `guia-do-bombeiro-civil` em 12/11/2026 (a escola não foi achada na relação de formadoras do CBMERJ); e valor de
salário só entra com lei ou decreto e a data. Não entram em `CONVITE_APOIO`.

A série da Lei nº 15.556/2026 (03/12/2026, pedido do Matheus: páginas para receber o tráfego do Ad Grants sobre o
cartaz de desengasgo em restaurantes, bares e lanchonetes, a campanha Recrutando Anjos e o art. 10-A do ECA) tem a
lista em `scripts/publicacao-lei-15556.txt`. São seis páginas e um só PDF, o do cartaz de desengasgo. O que vale
para elas: a lei foi lida no Planalto (sanção em 27/11/2026; a data de 29/05/2027 para a entrada em vigor é conta da
filial, pela Lei Complementar nº 95/1998, e as páginas dizem isso); a lei federal obriga o cartaz, não o
treinamento, e não traz multa; o cartaz da filial é provisório e nunca é chamado de modelo oficial, porque a forma
depende de regulamento que não foi localizado até 03/12/2026 (frase a rever toda semana até a vigência); a página
da campanha diz que a filial não tem vínculo com ela; a do treinamento só promete o que a escola cumpre (turma
fechada de 15 a 30 pessoas, na sede). Em `CONVITE_APOIO` entram só o cartaz e a das gestantes. Os vídeos destas
páginas usam `data-capa="sem"`: a capa não traz a miniatura, e nada do YouTube é pedido antes do toque. As manobras
repetem as de `/rcp-e-manobra-de-heimlich/` e pedem o mesmo visto de um instrutor da escola; ninguém assistiu aos
vídeos. As pendências de cada página estão em `notas_internas`, em `site/institucional.json`.
