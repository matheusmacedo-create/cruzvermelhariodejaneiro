# Reformulação do checkout para converter mais — 24/11/2026

Pedido do Matheus: "faça uma refatoração no checkout da página e entenda como pode melhorar para converter ainda mais".
Mudou só a tela (`scripts/gerar_checkout.py`, `static/checkout.js`, `static/checkout.css`). Nada mudou no servidor, no
pagamento, nos valores nem nos textos legais.

**ESTADO: PUBLICADO em 24/11/2026**, com o OK do Matheus ("sim, pode publicar o checkout reformulado"), na ordem de
`scripts/publicacao-checkout-reformulado.txt` (os dois estáticos antes das sete telas). Antes, cópia do que estava no ar:
as telas eram as do repositório, só com o `checkout.js` de 17/11. Cache limpo. No ar: `scripts/conferir_publicacao.sh`
"Tudo certo" (os 9 arquivos idênticos ao Git em `7395e10`, API respondendo, configurações bloqueadas); as 29
verificações de tela, com o pagamento respondido no teste; `conferir_ga4_conversoes.js` 3 de 3 e `conferir_pixel.js`
19 de 19. Nenhum pagamento de verdade foi feito no teste.

## O que os números mostraram (GA4, 27/10 a 24/11/2026)

| Etapa | Pessoas |
| --- | --- |
| Chegaram ao checkout com curso escolhido (`begin_checkout`) | cerca de 290 |
| Começaram a preencher os dados (`checkout_etapa` = dados) | 50 |
| Enviaram o formulário (`generate_lead`) | 33 |
| Pagaram (`purchase`) | 24 |

- A perda está antes do envio: quem envia, paga (24 de 33). De cada seis pessoas que chegam, só uma começa a preencher.
- 83% chegam pelo celular. Em 390 px, o primeiro campo ficava a 1.013 px do topo (mais de uma tela) e o botão de pagar,
  a 3.252 px (quase quatro telas). Antes do primeiro campo, o curso aparecia três vezes: no topo, no resumo e no bloco
  "1 Curso".
- 133 sessões entraram direto no checkout (81 vindas de rede social, nenhuma compra): gente que chega fria e encontra
  uma tela inteira sem campo nenhum.
- O erro mais comum era o aceite: 43 tentativas recusadas de 10 pessoas (mais de 4 por pessoa). A caixa ficava entre os
  dois opcionais, e a mensagem ("Confirme que leu os requisitos do curso") saía lá embaixo, longe dela e sem dizer qual
  caixa. Erro de campo (CPF: 9) também só aparecia na caixa de baixo.

## O que mudou

1. **Curso que veio no link vira uma linha** ("Curso escolhido · 8 horas · Ensino Fundamental · local", com "Trocar").
   Sem curso no link, o seletor aparece como sempre.
2. **Topo mais baixo no celular**: título menor, sem a fila de etapas; o resumo do alto fica só com a linha do total
   (o topo já diz o curso e a turma). No computador, o resumo lateral continua inteiro.
3. **Erro junto do campo**: a mensagem aparece embaixo do campo recusado, além da caixa de baixo.
4. **Aceite obrigatório colado ao botão**, sob "Para concluir", maior e separado dos opcionais. Se faltar, a caixa fica
   destacada, vem para o meio da tela e diz "Marque a caixa acima para continuar".
5. **Opcionais agrupados** ("Se quiser ajudar (opcional)"), em linhas mais baixas. Continuam desmarcados e valendo
   também com cupom.
6. **Cupom já aplicado**: some o campo e o "Aplicar"; fica a linha verde e "Usar outro cupom".
7. **Um plano só** (com cupom): vira uma linha de informação, sem a bolinha de escolha.
8. **PIX e Crédito lado a lado** no celular.
9. Mais um selo perto do botão: "Desistência em até 7 dias, com o valor de volta" (o texto legal logo abaixo já dizia).

| Em 390 px, chegando com o curso e o cupom no link | Antes | Depois |
| --- | --- | --- |
| Primeiro campo (nome) | 1.013 px | 495 px |
| Botão de pagar | 3.252 px | 2.507 px |
| Altura da página | 5.000 px | 4.280 px |

Prévia: `docs/previas/checkout-reformulado-antes-depois.jpg`.

Não mexi, de propósito: o cabeçalho com o menu, o aviso do QR Code, o "Resumo das condições" (continua aberto e antes do
aceite), a nota "Como esta escola sustenta" acima do botão (Ad Grants) e os textos legais.

## Conferido (24/11/2026, sem publicar)

- 29 verificações num Chromium com as páginas daqui e o `info.php` do ar: chegada com cupom, envio vazio, CPF errado,
  aceite faltando e marcado, envio completo (curso, plano, cupom PRO12, total 14000, prova do aceite), "Usar outro
  cupom", "Trocar" de curso, chegada sem curso, cupom de vitrine com o balão, dois planos, cartão, só a taxa; 320, 390,
  768 e 1280 px sem rolagem lateral nem erro de JavaScript. O pagamento foi respondido no teste: nada foi cobrado.
- `scripts/conferir_ga4_conversoes.js --repositorio`: 3 de 3. `scripts/conferir_pixel.js --repositorio`: 19 de 19.
- `php scripts/testar_checkout.php`: 891 testes, 0 falhas. `testar_pagar_tudo.php`: 304, 0 falhas.
- `scripts/conferir_ad_grants.py`: 0 falhas.
- **Não testado:** cupom de grupo (nenhum valendo), os testes de integração com banco (não há MariaDB aqui) e um
  pagamento de verdade.

## Para publicar

`static/checkout.css`, `static/checkout.js` e as telas que os referenciam (`checkout/`, `pendente/`, `parabens/`,
`horarios/`, `comparecimento/`, `conferir/`, `pagar-matricula/`), nessa ordem, e limpar o cache. O `checkout.js` do ar
é o de 17/11 (`53717e5267`); o do repositório já tinha a mais as 4 linhas do aviso 410 da tela de horários. Desfazer:
republicar a cópia do ar feita antes.

Medida de sucesso: a parcela de quem chega e começa a preencher (`checkout_etapa` = dados sobre `begin_checkout`),
hoje perto de 17%, e os `checkout_erro` de `requisitos`. Evento novo: `checkout_trocar_curso`.

## Parcelamento no cartão em até 12x, também com cupom (24/11/2026)

Pedido do Matheus: "no cartão de crédito precisa dar opção de parcelamento em até 12x pelo aluno", "taxa de 2,99 ao
mês"; depois, "a ÚnicoPag já está com 2,99, pode ligar o parcelamento".

**Como funciona (já existia, desligado: passo 6 do "pagar tudo").** O servidor pede a simulação à ÚnicoPag
(`/installments`), mostra cada opção com o valor da parcela, o total, os juros, a taxa ao mês e o CET, e na cobrança
confere o total mostrado contra o cobrado. **A taxa é a da tabela da conta na ÚnicoPag**: o site não a define, só mostra.

**O que mudou no código.**

- **Cupom parcelado**: até 24/11 o cupom era só à vista (regra de 30/10). Agora o cupom de uma pessoa pode ser pago em
  até `PARCELAS_MAX` vezes no cartão, com os juros por cima do valor do cupom. `api/lib/cupons.php`
  (`mcp_compra_com_cupom` mantém as parcelas da compra), `api/pagamentos.php` (lê as parcelas pedidas também com cupom)
  e `api/parcelas.php` (aceita `&cupom=`: a simulação é a do valor do cupom). O **cupom de grupo** e a compra do CPF
  de teste continuam só à vista.
- **Tela** (`checkout.js`): pede a simulação com o cupom; a linha verde do cupom e o balão dizem "à vista ou em até 12x
  no cartão, com juros" quando o servidor oferece parcelas.
- **Páginas**: `oferta.json` com `"parcelado_no_ar": true`; a matrícula regerada (os textos do parcelado que já
  estavam prontos); a página do curso Lei Lucas ganha "ou em até 12x no cartão, com juros", que só aparece quando o
  `info.php` diz que o parcelado vale; `/reembolso/` em PT, EN e ES com os trechos do parcelado que o roteiro já trazia
  (estorno do valor total com os juros; quitação antecipada, art. 52, § 2º, do CDC), revisão de 24/11/2026.
- Ficou para depois: a resposta "Quanto custa…" da FAQ da home e do chat ainda diz "à vista" (mudar o `chat.js` mexe
  na referência dele em todas as páginas do site).

**A chave que liga fica no servidor**: `PARCELAS_MAX = 12` em `api/config-pagar-tudo.php` (fora do Git; o
`publicar_hostinger.sh` nunca envia arquivo de configuração). Com ela em 1, tudo isto fica no ar sem efeito: o
`info.php` responde `parcelado_no_ar: false` e o cartão continua à vista. Volta rápida: `PARCELAS_MAX = 1`.

**Conferido (sem publicar).**

- Unitários: `testar_pagar_tudo.php` 308 (4 novos: cupom em 6x e 12x mantém as parcelas e o valor do cupom; PIX e
  grupo ficam em 1), `testar_checkout.php` 895, `testar_pagar_tudo_emails.php` 186, sem falha.
- Tela, com o servidor simulado a 2,99% ao mês (opções geradas pelas funções do próprio servidor): R$ 140,00 com cupom
  = 12 × R$ 14,06, total R$ 168,72, "Juros de 2,99% ao mês", CET 42,48% ao ano; o envio leva `parcelas: 12`,
  `cupom: PRO12` e `total_mostrado_centavos: 16872`; marcar os custos pede outra simulação; sem cupom, 12 opções; com a
  chave desligada (como o servidor está hoje), nada de parcelas. 17 verificações, mais as 29 do checkout.
- `conferir_ga4_conversoes.js` e `conferir_pixel.js` com `--repositorio`, `conferir_ad_grants.py`: sem falha.
- **Não testado**: a cobrança parcelada de verdade na ÚnicoPag. O teste de integração com banco
  (`testar_meta_integracao.php`) não serve hoje: falha igual com e sem esta mudança (20 de 60), porque espera os preços
  antigos do catálogo (R$ 279). **A primeira compra parcelada precisa ser acompanhada**: o roteiro do projeto pedia uma
  compra de teste em 2x antes de abrir, e o OK do jurídico para os textos.

**Depois de ligar a chave**: abrir `api/parcelas.php?curso=primeiros-socorros-lei-lucas&cupom=PRO12` e conferir a
`taxa_mes_rotulo` (tem de dar 2,99%, ou perto disso pelo arredondamento dos centavos).

Lista de publicação: `scripts/publicacao-parcelado-cupom.txt`.

**Publicado em 24/11/2026**, com o OK do Matheus ("pode ligar o parcelamento"), o servidor antes das telas. Antes, cópia
do que estava no ar: os três arquivos do servidor eram iguais aos do Git. Cache limpo. No ar:
`scripts/conferir_publicacao.sh` "Tudo certo"; `parcelas.php?…&cupom=PRO12` responde com o valor do cupom
(`amount_centavos: 14000`) e `motivo: desligado`; as 29 verificações do checkout sem falha; matrícula, página do curso e
as três páginas de reembolso abrem sem erro, e nenhuma mostra parcelas ao comprador enquanto a chave está desligada.

**Chave ligada em 24/11/2026**, a pedido do Matheus ("pode ler e regravar o api/config-pagar-tudo.php no servidor").
O arquivo foi copiado do ar, só a linha `'PARCELAS_MAX'` mudou (1 → 12; as outras sete chaves ficaram iguais, conferido
chave a chave) e voltou por TUS direto, porque o `publicar_hostinger.sh` recusa `api/config*.php` de propósito. No
servidor ficou byte a byte o arquivo novo; pela web ele segue respondendo 403. Volta rápida: `'PARCELAS_MAX' => 1`.

Conferido no ar com a chave ligada (`parc-ar.js`, 11 verificações, envio do pagamento interceptado, nada cobrado):
`info.php` responde `parcelas_max: 12`, `parcelado_no_ar: true`; o checkout no Crédito mostra 12 opções com e sem cupom;
o envio sai com `parcelas: 12`, `cupom: PRO12` e o total mostrado; a página do curso mostra "ou em até 12x no cartão,
com juros"; nenhuma tela com erro de JavaScript nem rolagem lateral em 390 px.

**A taxa da Unicopag não é 2,99% ao mês: é 2,99% sobre o total, igual de 2x a 12x.** A simulação do ar devolve, para
R$ 140,00, total de R$ 144,19 em qualquer número de parcelas (12 × R$ 12,01; 0,46% ao mês; CET 5,62% ao ano) e, para
R$ 249,00, total de R$ 256,45. A conta feita antes de ligar (12 × R$ 14,06, total R$ 168,72) supunha 2,99% ao mês e não
vale. A tela mostra o que a Unicopag simula, então o aluno vê o valor certo; o que muda é quanto de juros entra. Se a
intenção era 2,99% ao mês, o ajuste é na conta da Unicopag (o site acompanha sozinho). Avisado ao Matheus.

Continua sem teste: nenhuma cobrança parcelada real foi feita.

**Desligado de novo em 24/11/2026, cerca de uma hora depois.** O Matheus respondeu que a taxa está errada ("coloque
2,99 ao mês, se não irá gerar suporte"). O site não escolhe a taxa: manda à Unicopag o valor sem juros e o número de
parcelas (`mcp_montar_cobranca`), e a conta da Unicopag soma os juros; não há documentação pública da API com um campo
de taxa por cobrança. Por isso `'PARCELAS_MAX'` voltou para 1 no servidor (o arquivo ficou igual, chave a chave, ao de
antes de ligar) e `info.php` voltou a responder `parcelas_max: 1`, `parcelado_no_ar: false`: cartão só à vista, nenhuma
página fala em parcelas. O código e as páginas do parcelado continuam publicados.

**Para religar:** acertar o parcelamento na conta da Unicopag para 2,99% ao mês, pôr `'PARCELAS_MAX' => 12` e conferir
`api/parcelas.php?curso=primeiros-socorros-lei-lucas&cupom=PRO12`: com 2,99% ao mês pela tabela Price, R$ 140,00 em 12x
dá 12 × R$ 14,06, total R$ 168,72. Se a simulação não mostrar isso, voltar para 1. Não deu para saber daqui se alguém
comprou parcelado na hora em que ficou ligado: conferir no painel da Unicopag (compras de 24/11 no cartão, 2x ou mais).

**Segunda tentativa, 24/11/2026 (19h10 de Brasília).** O Matheus avisou que tinha ajustado a taxa na Unicopag e pediu
para religar. Com a chave em 12, a simulação continuou devolvendo 2,99% sobre o total (R$ 140,00 → R$ 144,19 em
qualquer número de parcelas), inclusive para valores nunca consultados (R$ 147,00 → R$ 151,40), o que descarta o cache
de 10 minutos do site. A chave voltou para 1 em menos de um minuto. Estado: cartão só à vista. Para a Unicopag: em
2,99% ao mês (tabela Price) o acréscimo sobre o total é 4,51% em 2x, 6,04% em 3x, 7,59% em 4x, 9,15% em 5x, 10,72% em
6x, 12,31% em 7x, 13,92% em 8x, 15,54% em 9x, 17,17% em 10x, 18,82% em 11x e 20,48% em 12x.

**Ligado em 25/11/2026 (9h10 de Brasília), a 1,89% ao mês.** O Matheus decidiu por 1,89% ao mês, ajustou a Unicopag e
pediu para religar. `'PARCELAS_MAX'` foi a 12 (só essa linha mudou) e a simulação do ar foi comparada, opção a opção,
com a tabela Price de 1,89% ao mês: R$ 140,00 e R$ 249,00, de 2x a 12x, diferença de no máximo 1 centavo; a tela
calcula "Juros de 1,89% ao mês" e CET de 25,2% ao ano. Em 12x: R$ 140,00 → total R$ 157,79 (1ª de R$ 13,25 e 11 de
R$ 13,14); R$ 249,00 → total R$ 280,65. No ar, as 11 verificações do `parc-ar.js` passaram (checkout no Crédito com 12
opções, envio interceptado com `parcelas: 12`, `cupom: PRO12` e total mostrado 15779, página do curso com "ou em até
12x no cartão, com juros", sem erro de JavaScript nem rolagem lateral em 390 px). Volta rápida: `'PARCELAS_MAX' => 1`.

Continua sem teste: nenhuma cobrança parcelada real foi feita; a primeira venda parcelada precisa ser acompanhada (o
servidor avisa a secretaria se o cartão cobrar mais que o total mostrado).

## Parcelado recusado pela Unicopag, sem transação (30/11/2026)

**ESTADO: PUBLICADO em 30/11/2026, por volta das 18h05 de Brasília**, com o OK do Matheus ("sim, pode publicar"), na
ordem de `scripts/publicacao-parcelado-recusa.txt`. Antes, cópia do ar (os dois arquivos eram os do `main`). Cache limpo
pela API da Hostinger (`DELETE /api/hosting/v1/accounts/u448697994/websites/cruzvermelhariodejaneiro.org/cache/clear`;
o conector da Hostinger pedia login de novo). `scripts/conferir_publicacao.sh` "Tudo certo." e os dois arquivos do ar
idênticos aos do Git.

**Depois de publicar, o diagnóstico mudou:** a simulação do ar, inclusive para um valor nunca consultado (R$ 286,35,
sem cache), continua com as 12 opções. Os limites da conta não cortam os valores dos cursos, então **não eram a causa**
das recusas de 28 e 29/11. A causa continua desconhecida (a mensagem da Unicopag está só em `mcp_eventos`). O que
resolve para a aluna é a mudança 2: o parcelado recusado vira pagamento à vista na mesma tela.

Uma aluna reclamou que não conseguiu pagar no cartão. O que se viu, sem acesso ao banco do site:

- **Nas duas contas da Unicopag** (lidas pelo Palácio, `escola_transacoes`, em 30/11 às 10h13): nenhuma transação no
  cartão depois de 25/11 às 12h02 (a última, à vista, paga), em nenhuma das duas; nenhuma recusa depois de 17/11. O PIX
  seguiu normal.
- **No GA4** (`checkout_erro`, datas no fuso da propriedade): em 28/11, uma pessoa tentou 5 vezes Primeiros Socorros
  Básico e, em 29/11, uma ou duas pessoas tentaram 5 vezes Lei Lucas, sempre no Crédito com "taxa + matrícula", todas com
  422 sem `campo`. Em 26/11, uma tentativa sem resposta (`http` 0).
- No código, 422 sem `campo` é a recusa da própria Unicopag ao `POST /payments` (`unicopag_recusou` em `mcp_eventos`):
  nada é cobrado e nenhuma transação aparece no painel. A página começa sempre em 1x, então quem caiu ali escolheu
  parcelar; e nenhuma cobrança parcelada passou até hoje nessa conta.
- A simulação (`GET /installments`) devolve as 12 linhas com `min_allowed_amount` e `max_allowed_amount`, os limites da
  conta para cada número de parcelas. O site ignorava esses dois campos e oferecia de 1x a 12x para qualquer valor.

**O que mudou.**

1. `lib/compra.php`: `mcp_parcelas_ler` guarda os limites (`min` e `max`) e `mcp_parcelas_filtrar` tira as parcelas em
   que o valor fica fora deles (`mcp_parcela_permitida`; teto 0 conta como "não aceita", o lado seguro). Se nenhuma sobra,
   o motivo é `limite` e o cartão fica só à vista. Cada corte fica em `mcp_eventos` (`parcelas_fora_do_limite`, no máximo
   uma vez por hora, com os limites lidos).
2. `pagamentos.php`: quando a Unicopag recusa uma cobrança **parcelada** (400 ou 422), a resposta passa a ser 422 com
   `campo: parcelas`, só a opção 1x e a mensagem "O parcelamento não foi aceito para este cartão agora. Nada foi cobrado.
   Você pode pagar à vista no cartão ou por PIX.". A página (sem mudança no `checkout.js`) esconde o seletor, mostra
   "No momento, o cartão está só à vista." e o total à vista; o segundo toque em pagar cobra 1x. Não conta no freio de
   recusas.
3. Toda recusa da Unicopag leva `motivo: unicopag_<código>` à página, e daí ao `checkout_erro` do GA4; o
   `unicopag_recusou` grava também o número de parcelas.

**Conferido (30/11/2026, local, sem publicar).** `testar_pagar_tudo.php` 320 testes e `testar_checkout.php` 907, 0
falhas (12 testes novos dos limites). Ponta a ponta com MariaDB local e uma Unicopag falsa: parcelado aceito (3x pago);
parcelado recusado (422 `parcelas` com só o 1x, depois 1x pago); conta pedindo R$ 300 para parcelar um curso de
R$ 249 (simulação só com o 1x, motivo `limite`, evento gravado). Num Chromium a 390 px, com o cupom da vitrine: 3x
recusado, mensagem junto do botão, seletor escondido, total à vista, segundo envio indo para a tela Parabéns, sem erro de
JavaScript. **Não testado:** a Unicopag de verdade (não se sabe ainda qual era a mensagem dela em 28 e 29/11) e um
parcelado pago de verdade.

**Para fechar o diagnóstico**, no phpMyAdmin (só leitura):
`SELECT criado_em, tipo, detalhe FROM mcp_eventos WHERE criado_em >= '2026-11-25' AND tipo IN ('unicopag_recusou', 'cobranca_criada') ORDER BY id;`
Se a mensagem da Unicopag não for de limite de valor ou de parcelamento (por exemplo, bandeira do cartão), o ajuste é
na conta da Unicopag; a mudança 2 continua valendo como saída para a pessoa.

## Recusa do cartão com motivo e PIX (11/12/2026)

Pedido do Matheus depois da leitura do GA4 de 11/11 a 10/12: 22 pessoas viram erro no checkout e só 6 pagaram depois.

- Recusa da Unicopag na criação (400, 402, 422, no 1× no cartão): a mensagem leva o motivo que ela devolveu, diz que nada
  foi cobrado e oferece outro cartão ou PIX (`mcp_recusa_cartao_mensagem`, em `api/lib/unicopag.php`). A resposta leva
  `sugerir_pix`; o parcelado recusado (30/11) também.
- Cobrança criada e recusada pelo banco (201 com `refused`): a API pública não documenta campo de motivo. Se a resposta
  trouxer um (`refused_reason`, `status_reason`, `acquirer_message`, `reason`, texto curto e sem número longo), ele vai à
  pessoa; sem ele, as causas mais comuns (limite, dado digitado, compra pela internet bloqueada no app do banco).
- Na página, `sugerir_pix` mostra o botão "Pagar por PIX", que marca o PIX sem apagar o formulário e leva ao botão de
  pagar (GA4: `checkout_trocar_pix`). A tela Pendente do cartão recusado depois da análise também sugere o PIX.
- O aceite da escolaridade já tinha destaque e rolagem desde 24/11; depois disso, foram 4 recusas de 4 pessoas até 10/12.
