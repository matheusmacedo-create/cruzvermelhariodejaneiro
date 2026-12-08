# Rastreamento (GA4 e Meta Pixel), revisado em 19/09/2026

IDs em uso: GA4 `G-HDYZZ5JZHF` e Meta Pixel `2224500131617302`, os mesmos em todas as páginas
deste repositório (desde 24/11/2026, também o conjunto `1580762603752102`: seção abaixo). A verificação foi feita ao vivo, no navegador, capturando o que cada página envia
e interceptando as chamadas `gtag()` e `fbq()`; o fluxo do checkout foi testado com a resposta da
API simulada, sem criar transação.

## Dois conjuntos de dados da Meta (publicado em 24/11/2026)

As campanhas de novembro rodam na conta de anúncios "3" (`2438819769904784`), do portfólio **NND Negocios Locais**.
O Pixel do site, `2224500131617302`, é do portfólio **Sophya.ia** e só está ligado à conta "CruzVermelha", que a Meta
marca como `UNSETTLED` e não deixa consultar. A conta "3" não enxerga nenhum evento do site: as campanhas otimizam por clique e não mostram
inscrição nem compra. A Meta não deixa o Sophya.ia compartilhar o Pixel com um parceiro (portfólio novo, "após várias
semanas").

Saída: as páginas passam a iniciar também o conjunto **`1580762603752102`** ("Cruz Vermelha Rio de Janeiro", do NND, já
ligado à conta "3"), com um segundo `fbq('init')` no bloco de medição da home, logo depois do primeiro. Todo
`fbq('track')` e `fbq('trackCustom')` sai para os dois, com o mesmo `eventID`. Nada muda no consentimento: o
`fbevents.js` continua só com "sim" para marketing.

- **O que o conjunto novo recebe:** só os eventos do navegador (PageView, ViewContent, InitiateCheckout, Lead,
  AddPaymentInfo, Purchase, Contact, CompleteRegistration, SubmitApplication). A API de Conversões continua indo só
  para o primeiro (`MCP_META_PIXEL` e o token são dele): compra confirmada sem navegador (postback, outro aparelho) e
  visita com bloqueador não chegam ao novo. Para chegarem, falta um token do conjunto novo e o envio em dobro em
  `api/lib/meta.php`.
- **O histórico não se transfere:** a Meta não importa eventos de um conjunto para outro. O primeiro segue recebendo
  tudo, como antes. As contagens por hora de 27/10 a 24/11/2026 (Contact, Lead, AddPaymentInfo, Purchase e
  CompleteRegistration, navegador e servidor, sem deduplicar), exportadas do Gerenciador de Eventos, estão em
  `docs/dados/pixel-2224500131617302-eventos-por-hora-2026-10-27-a-2026-11-24.csv` (horário como veio na exportação).
- **Fora desta mudança:** as páginas geradas pela Redação (`lib/site/analytics.ts`: notícias, acervo, transparência),
  a escola e os apps da Vercel continuam só com o primeiro conjunto.
- **Conferência:** `scripts/conferir_pixel.js` passou a exigir cada evento nos dois conjuntos, com o mesmo id (os
  eventos que o próprio Pixel cria, como `SubscribedButtonClick`, saem com um id por conjunto). Com `--repositorio`,
  15 de 15 cenários em 24/11/2026.
- **Publicado em 24/11/2026**, com a autorização do responsável: as 101 páginas de
  `scripts/publicacao-segundo-pixel.txt`, depois de copiar as do servidor (iguais à `main`, byte a byte), e a home e
  as seis telas do checkout, que estão mais novas no ar que na `main`: nelas a linha entrou sobre a cópia do ar (só
  as quatro linhas a mais), não sobre o repositório. Cache limpo em seguida. Conferido no ar: as 108 páginas iguais
  ao que foi enviado e `conferir_pixel.js` com 15 de 15. **A home e as telas do checkout deste repositório continuam
  diferentes das do ar** (já eram antes desta mudança): quem for publicá-las de novo precisa partir da cópia do ar ou
  trazer para a `main` o que falta.
- **Para desfazer:** tirar as quatro linhas (o comentário e o segundo `init`) das 108 páginas e publicar de novo.
- **Quando o Sophya.ia puder compartilhar o Pixel:** ligar o `2224500131617302` à conta "3" e decidir se o segundo
  `init` sai.

## Cobertura por página

| Página | GA4 | Pixel | Observação |
| --- | --- | --- | --- |
| Home, Equipe, Matrícula, Checkout, Pendente, Parabéns | sim | sim | já estavam |
| Doação, Campanha do Agasalho | sim | **sim (adicionado em 19/09)** | não tinham o Pixel |
| 404 | **sim (19/09)** | **sim (19/09)** | não tinha nada; ajuda a achar links quebrados |
| Notícias, Termos, Privacidade (Redação) | sim | não | Pixel a adicionar no projeto da Redação |
| `doar.` (Vercel) | **não** | sim | GA4 a adicionar |
| `puncaovenosav1.` (Vercel) | **não** | sim | GA4 a adicionar |
| `projetocores.` | sim | sim | ok |
| Escola: home | **não** | sim | |
| Escola: `/cursos` | `G-3JVMYP3BBS` (outra propriedade) | sim | usar a mesma propriedade em todo o app |
| Redação (ferramenta interna) | não | não | correto |

## Funil da matrícula (eventos)

| Momento | Meta | GA4 (evento padrão de comércio) |
| --- | --- | --- |
| Abre um curso na página de matrícula | `ViewContent` | `view_item` (items, value 99, currency BRL) |
| Clica em "Fazer matrícula" na matrícula | (nada: o InitiateCheckout vem a seguir) | `select_item` |
| Carrega o checkout com curso escolhido | `InitiateCheckout` | `begin_checkout` |
| Envia o formulário | `Lead` | `generate_lead` (curso, método) |
| Provedor aceita PIX ou cartão | `AddPaymentInfo` (eventID `<token>-pagamento`) | `add_payment_info` (payment_type pix/cartao) |
| Tela Parabéns com status pago | `Purchase` (eventID = token) | `purchase` (transaction_id = token, items, value com custos) |

O `value` do `AddPaymentInfo` e do `Purchase` (no Pixel, no GA4 e na API de Conversões) é o total pago: a inscrição
mais os opcionais que a pessoa marcou, os custos de processamento e a contribuição para a divulgação (07/10/2026). O
`Lead` leva só o valor da inscrição.

`Purchase`/`purchase` dispara uma vez por inscrição (marca no `localStorage`), e só quando a API
confirma `pago`. Os `eventID` permitem deduplicar com a API de Conversões do Meta, se ela for ligada.
Antes de 19/09 o GA4 recebia nomes próprios (`matricula_dados`, `matricula_pix_gerado`) que não
alimentam os relatórios de funil; `AddPaymentInfo` só disparava no PIX; `Purchase` não tinha
`transaction_id`; o `InitiateCheckout` disparava no clique da matrícula e não cobria quem entrava
no checkout pela home.

## Conversões para o Google Ads: `generate_lead` e `purchase` (conferido em 24/10/2026)

Antes de ligar as campanhas de pesquisa, as duas conversões que o Google Ads importa do GA4 foram conferidas num
Chromium de verdade com `scripts/conferir_ga4_conversoes.js` (lê o que vai ao `/g/collect`, responde no lugar do
Google e simula as APIs de pagamento: nada é cobrado nem chega à propriedade).

| Conversão | Onde sai | O que leva | Estado |
| --- | --- | --- | --- |
| `generate_lead` | checkout, no envio do formulário | `value` (inscrição + matrícula do plano), `currency=BRL`, `curso`, `metodo`, `plano` | certo |
| `purchase` (curso) | Parabéns, com `status=pago` | `transaction_id` = `id_compra` (hash do token), `value`, `currency`, `items`; uma vez por inscrição, até 24 h do pagamento | certo |
| `purchase` (doação) | `/doe/obrigado/`, com `status=pago` | `transaction_id` = **protocolo** (`CVD-…`), `value`, `currency`, `items` | **corrigido** |

Corrigido em 24/10/2026:

- **Doação**: o `transaction_id` do GA4 e o `eventID` do Pixel eram o token da doação, que abre no `status.php` o
  nome e o e-mail de quem doou. Passaram a ser o protocolo do comprovante. A compra também passou a sair uma vez só
  (marca no `localStorage`, como no curso), só com consentimento e até 24 h do pagamento: antes, cada volta ao link
  do obrigado contava a doação de novo. Não há API de Conversões na doação, então o `eventID` novo não desfaz
  nenhuma deduplicação.
- **Publicado em 24/10/2026** (cache limpo em seguida; `conferir_ga4_conversoes.js` no ar: 3 de 3). Os três arquivos
  da doação no ar eram os do branch `claude/magical-einstein-kz4v7i` (virada para a Donaty, só PIX, ainda fora da
  `main`): a correção foi aplicada sobre eles, e não sobre os da `main`, para não desfazer a virada. No ar,
  `doe.js?v=06a36decdc`. Os dois branches foram mesclados na `main` em 24/10/2026: o `doe.js` juntado é idêntico ao do ar.
- **Clique de iPhone**: a matrícula já levava `utm_*`, `fbclid` e `gclid` para o link do checkout, mas não `gbraid`
  e `wbraid`, que o Google Ads usa no lugar do `gclid` em clique de iOS. Quem só aceitava o aviso de cookies no
  checkout chegava lá sem a origem do anúncio, e a conversão não voltava ao Google Ads.

Para importar no Google Ads (Metas → Conversões → Importar → Google Analytics 4): `purchase` como **principal** e
`generate_lead` como **secundária**. O `generate_lead` sai no envio, antes da resposta do `pagamentos.php`: conta
também quem foi recusado pelo servidor (o `checkout_erro` com `tipo=servidor` mostra quantos). Serve para
acompanhar, não para o lance. O `purchase` reúne curso e doação; separe pelo `item_category` (`Cursos presenciais`
ou `Doação`) nos relatórios do GA4.

O que a conferência também mostrou:

- O gtag manda os lotes de eventos (o `generate_lead` vai junto com `checkout_etapa` e `checkout_erro`) para
  `analytics.google.com/g/collect`, não só para `google-analytics.com`, com `fetch` em `keepalive`. A rota do
  Playwright não intercepta esse envio: quem conferir pela rota não vê o `generate_lead` e não deve concluir que ele
  falta. A `conferir_pixel.js` só bloqueia `google-analytics.com`.
- Cada evento sai uma vez para `G-HDYZZ5JZHF` e uma para `G-Z5NWV4RBTT` (seção "O que a verificação mostrou e não
  é problema"). Na importação para o Google Ads, escolha a propriedade `G-HDYZZ5JZHF`.
- As telas com `?t=<token>` (Parabéns, pendente, horários, obrigado da doação) mandam o endereço inteiro no
  `page_view` do GA4 e no `PageView` da Meta. Ver Pendências.

## Página de venda do curso Lei Lucas (`/escola-presencial/lei-lucas/`, 24/11/2026)

A página entra no mesmo funil da matrícula: os eventos têm os mesmos nomes e o mesmo `item_id`
(`primeiros-socorros-lei-lucas`), e o botão leva ao checkout, onde o `begin_checkout` e o resto continuam como estão.
O que a separa da matrícula nos relatórios é o `item_list_name` ("Página Lei Lucas") e o `via` do checkout
(`lp-lei-lucas-<local>`). Grupo de conteúdo: `escola`.

| Momento | Meta | GA4 |
| --- | --- | --- |
| Abre a página (depois do `info.php`, no máximo 2,5 s) | `ViewContent` (value = preço do estado; `eventID` repassado à API de Conversões) | `view_item` (value, `oferta`, `origem=pagina_lei_lucas`, items com `coupon=PRO12` no estado cupom) e `view_course_details` |
| Toca num botão de inscrição | (nada: o `InitiateCheckout` vem no checkout) | `select_item` e `click_enroll` (`local` = cabecalho, topo, conteudo, investimento, final ou barra; `oferta`) |
| Toca em "Dúvidas?" ou num atalho do chat | (o chat manda os dele) | `chat_atalho` (`local`) |
| Toca em "Pedir uma turma para a escola" | | `contact_company_training` (`local` = turma_fechada ou duvida_turma) |
| Toca em "Abrir no Google Maps" | | `como_chegar` |
| Cada seção aparece na tela (uma vez) | | `secao_vista` (`secao`, `pagina=lei_lucas`) |
| Começa ou termina um depoimento em vídeo (uma vez cada) | | `depoimento_video` (`video` = luciana, ana-claudia ou luciene; `acao` = inicio ou fim) |

**Conferência de 24/11/2026, com a página no ar.** Pela rede, sem nada chegar à Meta nem ao GA4 (cenários sem
escolha, rejeitar, aceitar e quem já tinha aceitado):

- Meta: nada sai sem consentimento nem com "Rejeitar". Com "Aceitar todos", `PageView` e `ViewContent` (value 140, BRL,
  `content_ids` com o slug), cada um com o `eventID` que o repasse à API de Conversões leva igual; o `fbclid` da chegada
  vira `fbc`. No checkout seguem `PageView` e `InitiateCheckout`.
- GA4: `page_view`, `view_item` (value 140, BRL, `coupon=PRO12`, lista "Página Lei Lucas"), `view_course_details` e
  `secao_vista` nas duas propriedades (G-HDYZZ5JZHF e G-Z5NWV4RBTT); as `utm_*` e o `gclid` chegam no endereço e seguem
  para o checkout, que manda `begin_checkout`. No tempo real da propriedade apareceram a página (pelo título),
  `view_item` e `begin_checkout`.
- Toque no botão: `select_item` (value 140, `local`) e `click_enroll` saem quando a página está sendo trocada pelo
  checkout. Nem a rota do Playwright nem o `Network.requestWillBeSent` enxergam esse envio, e com rota ativa ele se
  perde: parecia que os dois eventos não existiam, também na página de matrícula. Só apareceram com um proxy em cadeia
  que desvia os endereços de coleta do GA4 para um receptor local. Quem conferir cliques que levam a outra página deve
  usar esse caminho, ou olhar o relatório do GA4 no dia seguinte.
- **Faltava o segundo conjunto de dados da Meta** (`1580762603752102`, o que a conta de anúncios enxerga): a página foi
  gerada da `main`, antes de o branch do segundo conjunto ser juntado, e foi ao ar só com o primeiro. Corrigido no
  repositório (o branch do segundo conjunto foi juntado a este e a página regerada: os dois `fbq('init')`), com quatro
  cenários da página em `scripts/conferir_pixel.js` (19 de 19 com `--repositorio`). **Republicada no mesmo dia** e
  conferida no ar: 19 de 19, `PageView` e `ViewContent` da página nos dois conjuntos. Entre a primeira publicação e a
  correção (cerca de duas horas), a página só mandou eventos ao primeiro conjunto.
- Visto e não mexido: no checkout, `InitiateCheckout` e `begin_checkout` saem com value 249 mesmo com o cupom que leva a
  140 (o valor é o do carregamento, antes de o cupom ser aplicado); o `Purchase` leva o valor pago.
- Quatro visitas de teste chegaram ao GA4 de verdade (endereço com `conferir=1` ou `utm_source=teste-medicao`), com
  consentimento só de estatística: nada delas foi à Meta.

`oferta` é o estado da página: `cupom`, `tabela` ou `encerrada`. O value do `view_item` e do `select_item` é 140 com o
cupom valendo e 249 sem ele. Para ver `oferta` e `secao` nos relatórios, registre as duas como dimensões de evento no
GA4 (o registro não vale para trás).

## Etapa e erro no checkout e no cadastro de voluntário (24/10/2026)

Para saber onde as pessoas param entre o `begin_checkout` e o `add_payment_info` (de 19 a 23/10, 9 `generate_lead` e
nenhum "ok" do `pagamentos.php`). Só GA4, sem Meta, e sem dado pessoal: vai o nome do campo, nunca o que foi digitado.

| Evento | Quando | Parâmetros |
| --- | --- | --- |
| `checkout_etapa` | a pessoa entra num bloco do formulário (foco ou mudança), uma vez por bloco na visita | `etapa` (curso, dados, pagamento), `curso` |
| `checkout_erro` | o envio é recusado na validação do navegador | `tipo=validacao`, `campo` (o 1º recusado: curso, nome, cpf, email, telefone, cartao_*, requisitos), `curso`, `metodo`, `plano` |
| `checkout_erro` | o `pagamentos.php` não devolve "ok" | `tipo=servidor`, `http` (422, 429, 503…; 0 = sem conexão), `campo` e `motivo` da recusa (vazios quando não vêm), `curso`, `metodo`, `plano` |
| `cadastro_erro` | o cadastro de voluntário é recusado na validação do navegador | `form_id=voluntariado-cadastro`, `tipo=validacao`, `campo` (o 1º), `erros` (quantos) |
| `cadastro_erro` | o `api/voluntarios.php` não aceita a ficha | `form_id`, `tipo=servidor`, `http` (409, 422, 429…; 0 = sem conexão), `campo` |

O cadastro de voluntário já mandava `form_start` (começou a preencher) e, com a ficha aceita, o `CompleteRegistration`
da Meta e um `generate_lead` (`form_id=voluntariado-cadastro`). Esse `generate_lead` tinha o mesmo nome do envio do
checkout; desde 24/10/2026 a ficha aceita manda **`sign_up`** (`method=voluntariado`, `form_id`, `lead_source`), e os
eventos-chave são dois, separados: `generate_lead` (checkout) e `sign_up` (voluntariado). Até 24/10, o `generate_lead`
soma checkout, voluntariado e a doação de brinquedos de 05 e 06/10 (separe pelo `form_id`).

O bloco "curso" quase sempre já vem escolhido pela URL: o `checkout_etapa` com `etapa=curso` só sai se a pessoa mexer
nele. A chegada ao checkout continua sendo o `begin_checkout`.

**Dimensões no GA4** (personalizadas, de evento): `etapa`, `tipo`, `campo`, `http`, `motivo`, `curso`, `metodo`,
`plano` e `form_id`, registradas em 24/10/2026. O registro não vale para trás: os relatórios só têm esses valores a
partir daí. Lista completa das dimensões em "Dimensões registradas no GA4", abaixo.

## Chat de contato por e-mail (19/09, à noite)

| Momento | Meta | GA4 |
| --- | --- | --- |
| Abre o chat (uma vez por sessão) | (nada) | `contato_aberto` (pagina) |
| Mensagem enviada com sucesso | `Contact` (content_category = assunto, content_name = curso ou assunto) | `contato_enviado` (assunto, curso, pagina) |

Os links que o chat oferece depois do envio ("Fazer matrícula em …", "Ver cursos e matrícula") são
navegação interna sem UTM, para não reiniciar a sessão do GA4. O e-mail de recuperação do PIX leva
`utm_source=email&utm_medium=transacional&utm_campaign=pix-aberto` no botão "Concluir pagamento":
quem volta por ele aparece no GA4 como tráfego desse e-mail.
O lembrete único do PIX (2 a 20 h depois, `api/lib/recuperacao.php`) usa `utm_campaign=pix-lembrete`, para separar
as duas recuperações no GA4.

## Página de matrícula (05/10/2026, reconstrução)

A página foi reconstruída (README, "Página de matrícula reconstruída do zero"). Os eventos abaixo continuam; a tabela
da seção seguinte vale com estas mudanças: abrir um curso é o "Ver detalhes" do cartão, que abre a ficha numa janela
(dialog), e não mais um `<details>`. Eventos novos no GA4, todos pelo bloco de medição:

| Evento | Quando | Parâmetros |
| --- | --- | --- |
| `view_course` | o cartão do curso fica 50% visível (uma vez por curso) | curso, modo |
| `select_course` | clique em "Ver detalhes" | curso, local, modo |
| `view_course_details` | a ficha abre (junto do `view_item` e do ViewContent da Meta) | curso, origem (cartao, url), modo |
| `click_enroll` | clique num botão de matrícula (junto do `select_item`) | curso, local (cartao, detalhes, detalhes_fim, barra, final), modo |
| `select_category` | clique num chip do filtro | categoria, modo |
| `contact_company_training` | clique em "Solicitar uma turma" / "Peça uma turma" (o turmas.js manda também `turma_abrir`) | local, curso |
| `mapa_aberto` | clique em "Ver no mapa" (o mapa do Google só carrega aí) | — |

`click_whatsapp` e `view_next_classes` da especificação não existem: a página não tem WhatsApp (decisão D5 pendente) nem
seção de próximas turmas (sem fonte de datas).

## Página de matrícula (04/10/2026, redesenho)

O layout novo está descrito no README, seção "Página de matrícula: redesenho para conversão". Todos os eventos
passam pelo bloco de medição: sem "Aceitar", nada vai para a Meta.

| Momento | Meta | GA4 |
| --- | --- | --- |
| Chega com `?curso=<slug>` (anúncio) ou `#curso-<slug>`: uma vez | `ViewContent` + repasse à API de Conversões com o mesmo id | `view_item` (`origem=url`) |
| Abre "Ver detalhes" de um curso: uma vez por curso | `ViewContent` + repasse | `view_item` (`origem=detalhes`) |
| O catálogo ocupa 30% da tela: uma vez | (nada) | `view_item_list` (`item_list_id=matricula`, os cursos na ordem exibida) |
| O 1º botão de matrícula fica 50% visível por 1 s: uma vez | (nada) | `cta_matricula_visto` (`curso`, `local`, `modo`) |
| Clique em qualquer botão de matrícula | (nada: o `InitiateCheckout` sai no checkout) | `select_item` (`local` = ficha, cartao, detalhes, comparar, barra ou faq_final; `modo` = curso ou geral) |
| A barra fixa aparece pela 1ª vez (celular) | (nada) | `barra_fixa_vista` (`curso`) |
| Abre uma pergunta, uma vez por pergunta | (nada) | `faq_aberta` (`bloco` = pagina, curso, turmas ou comparar; `pergunta`; `curso`) |
| Uma seção ocupa 40% da tela: uma vez | (nada) | `secao_vista` (`secao`, `modo`) |
| Clique num atalho do chat | (nada) | `chat_atalho` (`local`, `curso`) |
| Clique num link para a plataforma da escola | `SaidaEscola` (`trackCustom`) | `saida_escola` (`local` = cabecalho, faq ou rodape; `curso`; `destino`) |

O endereço do checkout leva `via=<lugar do botão>` (fora de `utm_`, para não reiniciar a sessão). Ele aparece no
`page_location` do `begin_checkout`.

**Dimensões no GA4:** `curso`, `origem`, `local`, `modo`, `secao`, `pergunta`, `bloco`, `destino` e `tela` só foram
registradas em 24/10/2026; de 04 a 23/10 os valores chegaram, mas não aparecem nos relatórios (o registro não vale
para trás). Lista completa em "Dimensões registradas no GA4", abaixo.

**Para ler o antes e o depois:**

- compare as **taxas** (`select_item`/`page_view`, `begin_checkout`/`page_view`, `purchase`/`page_view`) das 2
  semanas antes e das 2 depois da publicação, por dispositivo e origem;
- `saida_escola`/`page_view` mostra quanto ainda sai para a escola.

**Na Meta:** o `ViewContent` passa a sair também ao chegar pelo anúncio com `?curso=`, então ele sobe. Anote a
data da publicação se alguma campanha otimizar por ele.

## Turmas sob demanda (04/10/2026)

| Momento | Meta | GA4 |
| --- | --- | --- |
| Pedido de turma fechada ou entrada na lista de interesse | `SubmitApplication` (content_category = `turma-fechada` ou `turma-lista`, content_name = curso) e o mesmo evento pela API de Conversões, com o mesmo id | `turma_pedido` (turma_tipo, curso, idioma, alunos) |
| Clique num botão ou link que abre o formulário | (nada) | `turma_abrir` (origem, curso) |

Não usa `Lead` de propósito: o `Lead` é do funil pago (envio do formulário do checkout).

## Doação de brinquedos para o Dia das Crianças (`/dia-das-criancas/`, 05 e 06/10/2026)

GA4 e Pixel da home (com o aviso de cookies), grupo de conteúdo `campanhas` (até 06/10, `eventos`). A página
manda à API de Conversões, com o mesmo id do Pixel, o ViewContent (pelo `medicao.php`, com a chave
`conteudo` = `dia-das-criancas-2026`) e o Contact do formulário de doação (pelo `contato.php`). A ação de
13/10 é fechada: desde 06/10 a página não tem agenda, e o Schedule (salvar na agenda) não sai mais.

| Momento | GA4 | Meta (Pixel e API de Conversões) |
| --- | --- | --- |
| Abre a página | `page_view` (grupo `campanhas`) | `PageView` e `ViewContent` (content_ids `dia-das-criancas-2026`), id `vc.…` |
| Quero doar (topo) | `dia_criancas_click` (acao `doar`) | `DiaCriancasClick` (só Pixel) |
| Como chegar à sede (topo) / abrir no mapa (como doar) | `dia_criancas_click` (acao `mapa-sede` / `mapa-doacao`) | `DiaCriancasClick` (só Pixel) |
| Compartilhar no WhatsApp / Copiar o link | `dia_criancas_click` (acao `whatsapp` / `copiar`) e `share` (method `whatsapp` / `link`) | `DiaCriancasClick` (só Pixel) |
| Ver as notícias | `dia_criancas_click` (acao `noticias`) | `DiaCriancasClick` (só Pixel) |
| Chega a uma seção (para quem, fotos, doações, compartilhe, notícias) | `dia_criancas_secao` (secao), uma vez cada | nada |
| Começa a preencher o formulário de doação | `form_start` (form_id `doacao-brinquedos`) | nada |
| Envia o formulário (gravado no servidor) | `generate_lead` (form_id `doacao-brinquedos`, lead_source `dia-das-criancas`) | `Contact` (categoria `brinquedos`), id `ct.…`, com nome, e-mail e telefone em hash no servidor |

O link compartilhado leva `utm_medium=compartilhamento&utm_campaign=dia-das-criancas`, com
`utm_source=whatsapp` (botão do WhatsApp) ou `utm_source=link` (botão de copiar). O formulário guarda a
origem da visita (utm, fbclid, gclid) só com a permissão de estatística, como o chat. Para medir conversão
no GA4, marcar `generate_lead` como evento principal ("key event"); no Gerenciador de Eventos, o Contact com
categoria `brinquedos` pode virar uma conversão personalizada.

## Guia do kit de emergência (`/kit-de-emergencia/`, 09/11/2026)

GA4 e Pixel da home (com o aviso de cookies), grupo de conteúdo `institucional`, como as outras páginas de
`scripts/gerar_institucional.py`. As duas páginas que complementam o guia, `/mochila-de-emergencia/` e
`/kit-de-primeiros-socorros/` (10/11/2026), seguem o mesmo padrão, com os mesmos eventos. Dois eventos próprios, só no GA4:

| Momento | GA4 |
| --- | --- |
| Toque num dos links da lista em PDF | `kit_baixar` (origem = `botao`, o botão vermelho, ou `lista`, o link abaixo da tabela; `mochila` ou `primeiros-socorros`, o link do PDF nas duas páginas complementares) |
| Guia do kit de primeiros socorros em PDF (11/11/2026, não publicado) | `primeiros_socorros_pedir`: a pessoa deixou o e-mail e o pedido foi aceito (origem = `pagina`, na página do guia; `materia`, na caixa das matérias de primeiros socorros). `primeiros_socorros_baixar`: toque no botão de baixar, na página (origem = `pagina`). Eventos novos: marcar como eventos principais no GA4 depois de publicar, se forem para contar como conversão |
| Quatro guias de 11/11/2026 (não publicados): mochila, Quando ligar 192, Verão seguro no Rio e plano familiar | Mesmo par do kit de primeiros socorros, um por guia: `mochila_pedir` e `mochila_baixar`; `quandoligar_pedir` e `quandoligar_baixar`; `verao_pedir` e `verao_baixar`; `planofamiliar_pedir` e `planofamiliar_baixar`. O `_pedir` sai quando o pedido é aceito (origem = `pagina`, na página do guia; `materia`, na caixa das matérias, com tipo = `mochila`, `quando-ligar-192`, `verao` ou `plano-familiar`); o `_baixar`, no toque do botão da página (origem = `pagina`). Na página da mochila, o link "Prefere o papel?" deixou de mandar `kit_baixar` com origem = `mochila`: agora leva à seção `#baixar` |
| Quatro guias de 12/11/2026 (não publicados): cuidador de idosos, Acidentes em casa, A Cruz Vermelha em uma página e checklist contra a dengue | O mesmo par, um por guia: `cuidador_pedir` e `cuidador_baixar`; `acidentes_pedir` e `acidentes_baixar`; `movimento_pedir` e `movimento_baixar`; `dengue_pedir` e `dengue_baixar` (origem = `pagina` ou `materia`; na caixa das matérias, tipo = `cuidador`, `acidentes`, `movimento` ou `dengue`). O `leilucas_pedir` passa a chegar também com origem = `materia` e tipo = `lei-lucas`, das três matérias de Lei Lucas que ganharam a caixa do kit |
| Terceira leva, 12/11/2026 (não publicada): oito guias | O mesmo par `_pedir` e `_baixar`, um por guia, com os prefixos `bombeirocivil`, `guiacursos`, `ajuda`, `rcp`, `intoxicacao`, `febre`, `pressao`, `queimaduras`. O `_pedir` chega com origem = `pagina`; nos três primeiros também com origem = `materia` (tipo = `bombeiro-civil`, `cursos` ou `ajuda`). O `_baixar`, só com origem = `pagina` |
| Guia do El Niño (no ar desde 24/11/2026) | O mesmo par: `elnino_pedir` (origem = `pagina`) e `elnino_baixar` (origem = `pagina`), na página `/el-nino/`. Junto com o `elnino_pedir` sai o evento comum `material_pedido` |
| Sete guias de profissão e curso, 27/11/2026 (não publicados) | O mesmo par `_pedir` e `_baixar`, um por guia, com os prefixos `cursosocorros` (`/curso-de-primeiros-socorros/`), `cursocuidador` (`/curso-de-cuidador-de-idosos/`), `profcuidador` (`/profissao-cuidador-de-idosos/`), `cursobombeiro` (`/curso-de-bombeiro-civil/`), `brigada` (`/brigada-de-incendio/`), `socorrista` (`/como-ser-socorrista/`) e `baba` (`/curso-de-baba/`). Os dois chegam com origem = `pagina`. Junto com o `_pedir` sai o evento comum `material_pedido`, que é o que o Google Ads conta |
| Toque na capa de um vídeo (o player do YouTube só carrega aí) | `video_start` (video_provider = `youtube`, video_title) |
| Pedido da lista por e-mail aceito, na caixa das matérias (ver abaixo) | `kit_pedir` (origem = `materia`; tipo = `emergencia` ou `primeiros-socorros`, a variante da caixa) |

**Manual de Identidade (11/11/2026).** A página `/manual-de-identidade/` pede o e-mail antes de mostrar o botão do PDF
(o pedido vai para a Redação, material `manual-de-identidade`):

| Momento | GA4 |
| --- | --- |
| Pedido do manual aceito (o botão de baixar aparece) | `manual_pedir` (origem = `pagina`) |
| Toque em “Baixar o manual em PDF” | `manual_baixar` (origem = `pagina`) |

**Páginas para instituições (11/11/2026).** `/lei-lucas-para-escolas/` e `/plano-de-contingencia/` seguem o modelo do
manual (materiais `lei-lucas-escolas` e `plano-de-contingencia` na Redação); `/empresas-e-orgaos-publicos/` não tem
material. Os botões que levam a escola, a empresa ou o órgão para a turma fechada ou para o chat também contam:

| Momento | GA4 |
| --- | --- |
| Pedido do kit Lei Lucas aceito | `leilucas_pedir` (origem = `pagina`) |
| Toque em “Baixar o kit em PDF” | `leilucas_baixar` (origem = `pagina`) |
| Pedido do roteiro do plano de contingência aceito | `contingencia_pedir` (origem = `pagina`) |
| Toque em “Baixar o roteiro em PDF” | `contingencia_baixar` (origem = `pagina`) |
| Toque em “Pedir uma turma…” (vai para o formulário de turma fechada) | `b2b_turma` (origem = `lei-lucas` ou `empresas`) |
| Toque em “Propor uma parceria” (abre o chat no assunto de parcerias) | `b2b_contato` (origem = `plano-de-contingencia` ou `empresas`) |

O pedido de turma em si continua sendo o `turma_pedido` da página de matrícula, e a mensagem do chat, o `contato_enviado`.
Para o Google Ads, as conversões que importam são `leilucas_pedir` e `contingencia_pedir` (lead de instituição) e o
`turma_pedido`: marcar como evento-chave no GA4 e importar só depois de ver os primeiros chegarem.

`origem` já é dimensão registrada. O `kit_baixar` conta o toque no link, não o arquivo aberto, e não depende da
medição otimizada de downloads da propriedade (se ela estiver ligada, o mesmo toque também gera um `file_download`).
**A caixa das matérias (09/11/2026).** Dezoito matérias de `/noticias/` (emergências, Defesa Civil e primeiros socorros
em casa) ganham, no fim do texto, a caixa “Receba a lista do kit de emergência no seu e-mail”. A caixa, a lista das
matérias e o envio são do Palácio Virtual (`lib/site/caixa-de-material.ts` e `lib/newsletter/materiais.ts`, no
repositório da Redação): a pessoa deixa o e-mail, recebe a mensagem com o botão “Baixar a lista em PDF” e o toque nele
confirma a inscrição na newsletter e abre o PDF deste repositório. O `kit_pedir` sai da página da matéria (a matéria é
a página do evento) e usa `origem` e `tipo`, que já são dimensões registradas. Quem confirmou aparece na lista da
Newsletter com a origem “Materia”. **A caixa só entra com o PDF no ar**: o botão do e-mail termina em
`/kit-de-emergencia/kit-de-emergencia-cruz-vermelha-rj.pdf`, e o Palácio confere esse endereço ao gerar cada página
(sem ele, a matéria sai sem a caixa). O endereço não pode mudar sem mudar lá.

A edição da newsletter foi redigida para levar ao guia com
`utm_source=newsletter&utm_medium=email&utm_campaign=kit-de-emergencia`: os downloads vindos do e-mail aparecem
cruzando o `kit_baixar` com a origem da sessão. Não publicado ainda (ver `scripts/publicacao-kit-pdf.txt`).

## Convite para apoiar nos guias (publicado em 19/11/2026)

Os 16 guias de saúde e emergência (lista `CONVITE_APOIO` em `scripts/gerar_institucional.py`; fora dela, de propósito,
`/onde-buscar-ajuda/`, os guias da escola e as páginas institucionais) ganham o convite em dois lugares: uma linha no
topo, logo depois do índice ("Doe a partir de R$ 5"), e o bloco "Este guia é gratuito" depois da seção do PDF
(`#baixar`), com "Doe agora" e "Seja voluntário no Rio". O bloco "Ajude a Cruz Vermelha" do fim não mudou e continua
sem medição. Só GA4, pelo `data-evento` que o gerador já tinha:

| Momento | GA4 |
| --- | --- |
| Toque em "Doe a partir de R$ 5" (linha do topo) ou em "Doe agora" (bloco do meio) | `apoio_doar` (origem = `<slug>-topo` ou `<slug>-meio`, por exemplo `queimaduras-meio`) |
| Toque em "Seja voluntário no Rio" (bloco do meio) | `apoio_voluntario` (origem = `<slug>-meio`) |

Os links levam a `/doe/?de=<slug>` (a doação grava `site · <slug> · doacao` como origem, `doe.js`) e a
`/voluntariado/cadastro/`. Se a visita chegou ao guia com `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`,
`utm_term`, `gclid` ou `fbclid` no endereço (anúncio), um script pequeno acrescenta esses parâmetros ao link no
clique, sem cookie e sem guardar nada: a página de doação grava a origem do anúncio (o `utm_source` vale mais que o
`de`), e o cadastro grava a origem quando a pessoa aceitou a estatística no aviso de cookies (`cadastro.js`). Sem
JavaScript, o link funciona igual, só sem os parâmetros. Exceção à regra do `doe.js` (link de dentro do site não leva
`utm_source`): aqui o link só repete os utm/gclid com que a visita chegou ao guia, sem criar origem nova. Conferido no
navegador em 19/11/2026 (servidor local).
`origem` já é dimensão registrada. Os dois eventos são novos: não marcar como evento principal (são cliques, não
doação nem ficha).

## Lista do kit para a família e WhatsApp na home (publicado em 29/11/2026)

**Lista do kit para a família, em `/kit-de-emergencia/`.** Com o PDF livre, só 1,4% de quem chegava pelo anúncio baixava
a lista: o PDF não era o que essa pessoa queria. Logo abaixo do título entra um questionário de um toque por resposta
(quantas pessoas moram na casa; bebê ou criança pequena; idoso ou pessoa com deficiência; animal de estimação) e a
página monta a lista da casa, com as quantidades (água: 6 litros por pessoa para 3 dias, e a conta de 4 litros por dia
ao lado). Itens e quantidades são os da tabela da seção `lista-emergencia`; os acréscimos, os da seção `cada-casa`
(`ITENS_DA_FAMILIA` e `EXTRAS_DA_FAMILIA`, em `scripts/gerar_institucional.py`; a geração para se a tabela mudar). Só
depois da lista aparece a caixa do e-mail, com outro título ("Guarde esta lista no seu e-mail, grátis"). O pedido leva
o campo `lista` (`4-1-0-1`), e a mensagem da Redação traz um link que reabre a página com a mesma lista
(`?lista=4-1-0-1#minha-lista`). As respostas não são gravadas em lugar nenhum. Sem JavaScript, o questionário não
aparece e a caixa fica como nos outros guias.

| Momento | GA4 |
| --- | --- |
| A lista aparece na tela | `kit_lista_montada` (origem = `pagina`; `email` quando a lista veio do link da mensagem). Evento novo: não marcar como principal (o contato é o `material_pedido`) |
| Pedido aceito, com a lista montada | `kit_pedir` e `material_pedido`, como antes |

Comparar `kit_lista_montada` com `material_pedido` (tipo = `kit-de-emergencia`) diz quantos montam a lista e quantos
deixam o e-mail. Meta para duas semanas: manter acima de 3% de e-mails por clique de anúncio; rever abaixo de 1,5%.

**Aceite único (06/12/2026).** Decisão da filial: uma caixa só em todo formulário. O que as seções abaixo descrevem
como "autorização própria" do WhatsApp e "duas autorizações" deixou de valer nas páginas novas: a home, as caixas dos
guias, o convite em janela e o cadastro de voluntário mostram **uma** caixa, obrigatória, com o texto
`TEXTO_DO_ACEITE_UNICO` do Palácio (`lib/newsletter/materiais.ts`; nas caixas de material, o `consentimento` do
material), que vale para o e-mail e, quando a pessoa informa o celular, para o WhatsApp. O pedido leva `aceite=unico`
(campo oculto nos formulários, para valer sem JavaScript) e não leva mais `consentimento_whatsapp`. Sem `aceite=unico`
o Palácio entende que a página é antiga: exige a autorização do WhatsApp à parte e grava os textos de antes, de modo
que site e Palácio podem ser publicados em qualquer ordem. No cadastro de voluntário a caixa única reúne também a
Política de Privacidade, a veracidade e o contato sobre a ficha (a API do site continua recebendo `consentimento`,
`veracidade` e `aceita_contato`), e a inscrição na newsletter passou a acontecer sempre depois da ficha aceita, com o
WhatsApp junto só quando o telefone é celular. Conferido em 390 px: uma caixa em cada formulário, sem rolagem lateral,
e os pedidos saem com `aceite: "unico"`. A Política de Privacidade (pt, en, es) descreve a mudança.

**WhatsApp na home.** O bloco "Receba novidades" ganha o campo opcional de WhatsApp e a autorização própria, como as
outras caixas. O bloco é escrito pela Redação (`lib/site/formulario-newsletter.ts`, que não reescreve uma home já
ligada): o mesmo trecho foi aplicado aqui. A home no ar estava mais nova que a deste repositório: a publicação partiu da cópia do ar
com o trecho novo, e `site/index.html` passou a ser essa mesma cópia (igual ao ar, byte a byte, em 29/11/2026).

- **Ordem de publicação:** primeiro a Redação (PR 421: o campo `lista` e as caixas das matérias), depois a página do kit
  e a home.
- Conferido em 29/11/2026 num Chromium de 390 px, servidor local, com o pedido à Redação simulado. Kit: questionário
  visível e caixa do e-mail escondida no começo; 4 pessoas com bebê e animal dão 18 itens e 24 litros de água; o pedido
  leva `lista = 4-1-0-1`; o link `?lista=1-0-1-0` abre a lista montada; link inválido abre o questionário; sem
  JavaScript, só a caixa. Home (cópia do ar com o trecho): autorização escondida sem número, envio barrado sem ela,
  pedido com `whatsapp` e `consentimento_whatsapp`. Sem erro de JavaScript nem rolagem lateral.

## WhatsApp nas caixas de material (publicado em 29/11/2026)

As 29 páginas com a caixa `inst-material` ganham, antes do botão, o campo opcional "Seu WhatsApp, com DDD" e uma
autorização própria, separada da do e-mail (o gerador põe os dois em toda caixa: `campo_whatsapp`, em
`scripts/gerar_institucional.py`). A autorização só aparece quando a pessoa começa a digitar o número, e só então é
obrigatória. O texto dela é, letra por letra, o `TEXTO_DO_CONSENTIMENTO_WHATSAPP` de `lib/newsletter/inscricao.ts`, na
Redação, que grava o número, o texto aceito, a hora e o IP.

| Momento | GA4 |
| --- | --- |
| Pedido aceito com o WhatsApp preenchido | além do evento próprio e do `material_pedido`, `whatsapp_deixado` (origem = `pagina`). Evento novo: não marcar como principal (o contato já conta no `material_pedido`) |

- **Ordem de publicação:** primeiro a Redação (migração `cvrj_newsletter_whatsapp` aplicada e o código no ar), depois
  estas páginas. Publicadas antes, o pedido funciona, mas a rota antiga ignora o número e ele se perde.
- Sem JavaScript, o campo e a autorização aparecem juntos e a rota confere os dois no servidor.
- Conferido em 29/11/2026 num Chromium de 390 px, servidor local, com o pedido à Redação simulado, em
  `/kit-de-emergencia/`, `/queimaduras/` e `/manual-de-identidade/`: autorização escondida sem número; com número e sem
  a autorização, o envio é barrado; com os dois, o pedido leva `whatsapp` e `consentimento_whatsapp`; sem número, nada
  muda. Sem ids repetidos, sem erro de JavaScript nem rolagem lateral. Publicação: `scripts/publicacao-whatsapp-caixas.txt`.

## Kit de emergência: o e-mail antes do PDF (publicado em 29/11/2026)

A página `/kit-de-emergencia/` era a única das páginas com PDF que entregava o arquivo sem pedir e-mail. É o destino da
campanha que mais gasta: de 30/10 a 28/11/2026, 2.088 cliques de anúncio e 30 toques no botão, nenhum contato. A seção
`#baixar` passa a ter a mesma caixa dos outros guias (`inst-material`, material `kit-de-emergencia`, que já existia na
Redação para a caixa das matérias), e a caixa do alto entra sozinha (`material_do_alto`). O aceite é, letra por letra, o
`consentimento` de `KIT_DE_EMERGENCIA` em `lib/newsletter/materiais.ts`.

| Momento | GA4 |
| --- | --- |
| Pedido da lista aceito, na página | `kit_pedir` (origem = `pagina`; até aqui só vinha com origem = `materia`) **e** `material_pedido` (origem = `pagina`, tipo = `kit-de-emergencia`) |
| Toque em "Baixar a lista em PDF", depois do pedido | `kit_baixar` (origem = `botao`, como antes) |

- O link "Prefere no papel?" da tabela deixou de mandar `kit_baixar` com origem = `lista`: leva à seção `#baixar`.
- **Google Ads:** importar só `material_pedido`. O `kit_baixar` passa a acontecer depois do pedido: importado junto,
  contaria a mesma pessoa duas vezes. O número de `kit_baixar` cai a partir da publicação (só baixa quem deixou o e-mail).
- O PDF continua público, no mesmo endereço (decisão 3 de `materiais.ts`): os botões das mensagens já enviadas e a caixa
  das matérias seguem funcionando.
- Arquivo novo: `site/kit-de-emergencia/capa-kit-de-emergencia.webp` (a folha 1 do PDF, 480 x 679).
- Conferido em 29/11/2026 num Chromium de 390 px, servidor local, com o pedido à Redação simulado: nenhum link visível
  para o PDF antes do pedido; pedido com `material = kit-de-emergencia`; os dois botões liberados; `kit_pedir` e
  `material_pedido` na fila; sem erro de JavaScript nem rolagem lateral. Publicação: `scripts/publicacao-kit-email.txt`.

## Todo cadastro de e-mail e WhatsApp manda `material_pedido` e conta no Google Ads (30/11/2026)

Em 30/11/2026 a lista da newsletter tinha 73 pessoas confirmadas (6 vindas da home, 67 de pedidos de material) e o
Google Ads não contava nenhuma: o `material_pedido` nunca foi importado (aparece lá como ação oculta) e duas caixas não
o mandavam. Agora **toda** caixa que grava um contato manda o mesmo evento, com o pedido aceito pela rota:

| Caixa | Onde mora o código | `material_pedido` |
| --- | --- | --- |
| Guias e materiais do site (`inst-material`) | `scripts/gerar_institucional.py` | já mandava (origem = `pagina`, tipo = o material) |
| Caixa de material das matérias | Redação, `lib/site/caixa-de-material.ts` | **novo**: origem = `materia`, tipo = o material |
| "Receba as notícias" das matérias (`newsletter_inscrever`) | Redação, mesmo script | **novo**: origem = `materia`, tipo = `newsletter` |
| Bloco da newsletter na home | `site/index.html` (modelo na Redação, `lib/site/formulario-newsletter.ts`) | **novo**: origem = `home`, tipo = `newsletter`; com número, também `whatsapp_deixado` (origem = `home`) |
| Convite em janela das páginas (02/12/2026) | `site/newsletter/popup.js` | origem = `popup`, tipo = `newsletter`, e `whatsapp_deixado` (origem = `popup`); manda também a conversão "Cadastro no site" |
| Novidades no cadastro de voluntário (02/12/2026) | `site/voluntariado/cadastro/cadastro.js` e `popup.js` | origem = `voluntariado`, tipo = `newsletter`, e `whatsapp_deixado`; **sem** a conversão (a ficha já conta como `sign_up`) |

O WhatsApp é opcional e vai na mesma inscrição do e-mail: conta uma vez só, pelo `material_pedido`. O
`whatsapp_deixado` serve para ver no GA4 quantos deixaram o número; não é conversão.

**No Google Ads: conversão direta pela tag, sem importar nada do GA4 (30/11/2026).** O responsável não conseguiu
importar o `material_pedido` pela tela, e a API do Google Ads não importa evento do GA4. Por isso a conversão foi
criada pela API e é enviada pelas próprias caixas:

- **Nome e ajustes:** "Cadastro no site (e-mail e WhatsApp)", ação `7923107007`, `send_to`
  `AW-18530820790/iEQbCL-JhMIdELbFl4RF`. Ação **principal**, meta "Enviar formulário de lead", contagem **uma por
  clique**.
- **De onde sai:** só com o pedido aceito pela rota (nunca ao abrir a página nem no erro), na caixa dos 29 guias
  (`scripts/gerar_institucional.py`) e nas caixas das matérias (Redação, `CONVERSAO_DO_GOOGLE_ADS` em
  `lib/site/caixa-de-material.ts`).
- **A home não manda:** lá a inscrição já conta pelo `newsletter_signup`, que é principal. Ele vem de
  `/assets/medicao-eventos.js`, que o `consentimento.js` do ar carrega desde 02/11/2026 em todas as páginas (também
  mede `whatsapp_click`, `email_click`, `curso_interesse`, `guia_lido` etc.). Os dois arquivos entraram no Git em
  30/11/2026, iguais aos do ar byte a byte (seção "Eventos de medição carregados pelo aviso de cookies", abaixo):
  publicar o `consentimento.js` do repositório já não desliga esses eventos.
- **Não importar** no Google Ads o `material_pedido`, os `…_pedir`, o `kit_baixar`, o `whatsapp_deixado` nem o
  `newsletter_inscrever`: contariam o mesmo cadastro de novo.

As 19 campanhas usam as metas da conta, então nenhuma precisa de ajuste próprio.

A tag do Google do site (`G-HDYZZ5JZHF`) já leva a conta do Google Ads `AW-18530820790` (o `page_view` sai para as
duas). A caixa chama `gtag('config', 'AW-18530820790', { send_page_view: false })` antes da conversão mesmo assim,
para não depender dessa ligação.

O que o Google Ads vai ver:
- **Guias:** usam o consentimento avançado (seção abaixo), então a conversão sai também sem escolha de cookies, como
  sinal sem cookie, que o Google usa para estimar as conversões quando há volume. Um a um, conta só quem aceitou: em 12
  a 29/11 foram 4.132 cliques nos anúncios e 544 visitas vindas deles no GA4 (13%).
- **Matérias:** o `gtag.js` só é baixado com "sim" (`lib/site/analytics.ts` na Redação), então só conta quem aceitou.

A contagem do Palácio continua sendo a real.

Conferido num Chromium de 390 px, com o `gtag.js` de verdade e os envios ao Google barrados no fim, para nada ser
contado:
- guia sem escolha de cookies, matéria com o kit e matéria com a caixa de notícias (essas duas com cookies aceitos):
  pedido aceito, **um** envio de conversão; recusado, nenhum.

Publicação: a home foi ao ar em 30/11/2026 (`scripts/publicacao-cadastro-google-ads.txt`); os 29 guias com a
conversão, no mesmo dia (`scripts/publicacao-conversao-google-ads.txt`). As matérias: PR da Redação no ar e páginas
regeradas pelo responsável na madrugada de 30/11/2026 (registro daquela sessão: 100 de 107 matérias com a conversão;
`alcoolicos-anonimos…` e `caps-e-capsi…` têm a caixa e ainda não foram regeradas).

## Por que o Google Ads conta menos cadastros que o Palácio (conferido em 30/11/2026, às 17h30 de Brasília)

Na tela da Newsletter, 30/11 tinha 9 inscrições; no Google Ads, 1 conversão. Conferido um a um: o Palácio pela hora e
pelo material (sem ler e-mail), o GA4 pela hora, pela origem da sessão e pelo `tipo` do `material_pedido`, o Google
Ads pela página de destino e pela hora.

| Hora (Brasília) | Material | No GA4 | No Google Ads |
| --- | --- | --- | --- |
| 00h58 | lista do kit de primeiros socorros | não aparece (sem "sim" nos cookies) | não conta um a um |
| 09h21 | cartaz Quando ligar 192 | `google / cpc` | **contou** (10h de Noronha, anúncio `quando-ligar-b`) |
| 09h39 | guia do bombeiro civil | `google / organic` | não é dele |
| 10h14 | guia da babá | `chatgpt.com` | não é dele |
| 10h19 | guia Como ser socorrista | `google / organic` | não é dele |
| 12h57 a 15h55 (4) | kit de primeiros socorros (2), bombeiro civil, Lei Lucas | o GA4 só tinha processado até as 12h | conferir no dia seguinte |

A conversão funciona: das inscrições que o GA4 já tinha processado, a única vinda de anúncio foi contada, na hora
certa. O que separa os dois números é do desenho, e não vai sumir:

1. **Origem.** O Google Ads só conta quem chegou por anúncio (janela de 30 dias). O Palácio conta todo mundo: busca
   orgânica, ChatGPT, Instagram, e-mail.
2. **Consentimento.** Um a um, só quem aceitou os cookies (4 das 5 inscrições da manhã aceitaram). Nos guias, quem
   não escolheu manda sinal sem cookie, e o Google pode estimar a conversão dias depois, se houver volume; nas
   matérias, sem "sim" nada sai.
3. **Fuso.** O Palácio usa Brasília; a conta do Google Ads, Noronha (1 h à frente: o "hoje" dela começa às 23h da
   véspera em Brasília); a propriedade do GA4, Rio Branco (2 h atrás).
4. **Data do clique.** A coluna Conversões do Google Ads põe a conversão no dia e na hora do clique, não do cadastro.
5. **Atraso.** O GA4 levava mais de 5 h para processar o dia; o Google Ads leva até cerca de 3 h para mostrar a
   conversão da tag.
6. **Quem já está na lista** e pede outro material não ganha linha nova no Palácio (o gráfico conta pela criação da
   linha), mas a caixa manda a conversão; se veio de anúncio, o Google Ads conta (uma por clique).

O número comparável ao do Google Ads é "inscrições vindas de anúncio, de quem aceitou os cookies". O Palácio não grava
a origem da visita na inscrição, então hoje esse número só sai cruzando com o GA4, como acima.

## Origem da visita nas caixas de e-mail (preparado em 30/11/2026; ainda não publicado)

Para o número comparável ao do Google Ads sair do próprio Palácio, sem cruzar com o GA4, toda caixa que grava um
contato manda junto a origem da visita, com a mesma regra do chat e do cadastro de voluntário: **só com "sim" para
estatística** no aviso de cookies (`window.cvrjMedicao.ler()`).

| Escolha no aviso | O que o pedido à rota leva a mais |
| --- | --- |
| página sem o aviso | nada (o Palácio grava "não informou") |
| sem escolha, ou "não" para estatística | `medicao: false` |
| "sim" para estatística | `medicao: true` e `visita`: `utm_source`, `utm_medium`, `utm_campaign`, `utm_content` do endereço (ou da `mcp_origem` que o checkout guardou na sessão) e `clique` = `google` (gclid, gbraid ou wbraid no endereço) ou `meta` (fbclid) |

O identificador do clique não sai do navegador: vai só "google" ou "meta". A função é uma só, `FUNCAO_ORIGEM_DA_VISITA`
(Redação, `lib/newsletter/origem-da-visita.ts`), e o site tem cópias dela, texto por texto, na caixa dos guias
(`scripts/gerar_institucional.py`), na home (`site/index.html`) e no convite em janela (`site/newsletter/popup.js`, desde
02/12/2026): mudou lá, muda aqui. Ela não grava nada no navegador.

No Palácio, a rota confere de novo (origem sem `medicao: true` é descartada, e o banco também a recusa) e grava em
`newsletter_inscritos` `medicao_aceita` e `visita_fonte`, `_meio`, `_campanha`, `_conteudo` e `_anuncio`. Na aba
"Inscritos", o quadro "De onde vieram" mostra, nos últimos 7 dias, o total, quem aceitou a medição e quem veio de
anúncio do Google: **esta última coluna é a que se compara com a conversão "Cadastro no site"**. O que ainda separa os
dois é de desenho: o Google Ads conta no dia do clique, no fuso de Noronha, horas depois, e conta também quem clicou
num anúncio dias antes e voltou por outro caminho (o Palácio registra a visita do dia da inscrição).

A política de privacidade, nas três línguas, mudou junto: a linha "Newsletter" (que ainda falava do link de
confirmação de 72 horas, fora desde 19/11, e não citava o WhatsApp) e a linha "Origem da visita".

Publicação, nesta ordem: a migração `20261130204000` e o PR da Redação; depois `scripts/publicacao-origem-da-visita.txt`
(a política, a home e os 29 guias); por fim "Regerar as páginas das matérias" no Palácio. Conferência no navegador e
validações: cabeçalho da lista.

## Um evento só para os pedidos de material: `material_pedido` (publicado em 21/11/2026)

As 20 páginas que entregam um material depois do e-mail (a caixa `inst-material` de `scripts/gerar_institucional.py`:
os guias de saúde e emergência com PDF, o kit Lei Lucas, o roteiro do plano de contingência, o guia do bombeiro civil,
o guia dos cursos, o cartaz da Cruz Vermelha e o manual de identidade) mandam, quando o pedido é aceito, **dois**
eventos ao GA4: o próprio de cada material, como antes, e um comum a todos. Publicado em 21/11/2026, com a
autorização do responsável (`scripts/publicacao-material-pedido.txt`).

| Momento | GA4 |
| --- | --- |
| Pedido do material aceito, na página do material | o evento próprio (`mochila_pedir`, `quandoligar_pedir`, `leilucas_pedir`…, origem = `pagina`) **e** `material_pedido` (origem = `pagina`, tipo = o campo `material` do formulário, por exemplo `quando-ligar-192`) |

Por quê: o Google Ads só conta como conversão o que é importado, um a um, na tela dele (o evento principal do GA4 vira
ação de conversão), e a propriedade do GA4 aceita 30 eventos principais (já eram 23 em 20/11/2026). Com um nome só,
uma única importação cobre todos os materiais, os de hoje e os que vierem. O evento próprio continua para ver cada
material em separado no GA4; `origem` e `tipo` já são dimensões registradas.

- **GA4:** `material_pedido` marcado como evento principal em 21/11/2026 (propriedade 544248603). Na lista de
  importação do Google Ads ele só aparece depois de o Google propagar a marcação (a ajuda fala em 24 a 48 horas).
- **Google Ads:** desde 30/11/2026 nada do GA4 é importado para os cadastros: a conversão vai direto pela tag (seção
  acima). **Não** importar o `material_pedido` nem os `…_pedir` de cada material (`mochila_pedir`, `leilucas_pedir`,
  `contingencia_pedir`): contariam o mesmo pedido duas vezes. O `kit_baixar` também fica de fora: desde 29/11 o kit
  de emergência pede o e-mail antes do PDF.
- A caixa das matérias (gerada pelo Palácio Virtual, `origem = materia`) não mandava `material_pedido` até 30/11/2026;
  agora manda (seção acima).
- Sem JavaScript o pedido funciona igual, pela página de resposta da Redação, e nenhum dos dois eventos sai.

Conferido num Chromium com tela de celular, em 20/11/2026 no servidor local e em 21/11/2026 no ar, com o pedido à
Redação simulado (nada gravado) e os envios de medição barrados: a fila da página recebe o evento próprio e o
`material_pedido`, com `tipo` certo. As 20 páginas no ar ficaram iguais ao repositório, byte a byte.

## Pagar tudo, passo 5: venda de tudo à vista ligada (10/10/2026)

A função da escola v2 foi aplicada pelo dono no SQL Editor (responde `matricula_rapida_versao() = 3`). Publicados: o
`chat.js` com as três respostas novas, o `turmas.js`, as seis telas do checkout com a opção "Taxa de inscrição +
matrícula, à vista" já marcada, /reembolso/ e /termos/ (PT, EN, ES) com data de 10/10/2026, o `api/config-pagar-tudo.php`
(PLANO_COMPLETO e ESCOLA_MATRICULA_PAGA ligados, PARCELAS_MAX 1, venda sem turma desligada) e, por último, a página nova
no padrão da escola. O `.htaccess` da API passou a negar também `config-*.php` com hífen no nome (403).
**A partir daqui o Purchase e o InitiateCheckout passam a valer até R$ 279 em vez de R$ 99** (o valor sem juros):
anotar no Gerenciador de Eventos e evitar mudar verba e público na mesma semana. Um CPF fictício de teste paga R$ 2
(R$ 1 de taxa + R$ 1 de matrícula) no lugar do preço real; os demais pagam o preço real. Parcelado e venda sem turma
continuam desligados até o jurídico (decisão do dono).

## Pagar tudo, passos 2 e 3 publicados (09/10/2026, 16h30 a 16h45 de Brasília)

Código novo da matrícula no ar com todas as chaves desligadas (`config-pagar-tudo.php` ainda não existe no
servidor): o checkout continua vendendo só a taxa de inscrição (R$ 99) e o servidor recusa a opção "taxa +
matrícula" com 422 (`motivo: desligado`). Banco do site migrado pelo `db.php` novo (colunas do plano, parcelas e
espera). Duas mudanças pequenas que já valem:
- o `Lead` do site passa a levar `content_category: taxa-inscricao` (antes, `matricula-cursos-presenciais`):
  conversões personalizadas ou públicos que filtrem pela categoria antiga precisam ser revistos no Gerenciador;
- o assunto do e-mail do PIX "só a taxa" passa a "Falta só o PIX para concluir sua inscrição em {curso}".
A página `/matricula-cursos-presenciais/` não mudou. Próximos: função da escola (v2), teste real de R$ 2 e a página
nova com a venda de tudo à vista (passos 1, 4 e 5 de `scripts/publicacao-pagar-tudo-passo*.txt`).

## Modo de consentimento avançado do Google (02/11/2026)

Decisão do responsável. O gtag.js passa a ser baixado em toda visita (bloco de medição da home, copiado para
todas as páginas), com o Consent Mode em `denied` até a pessoa escolher. Sem "sim" para estatística (sem escolha
ou com "Rejeitar"), ele não grava `_ga` nem guarda identificador e manda só sinais da visita e dos eventos
(`page_view`, `generate_lead`, `checkout_etapa` etc.), que o GA4 e o Google Ads usam para estimar os totais. Com
"sim", mede com cookies, como antes. O Pixel da Meta e o repasse à API de Conversões não mudaram: só com "sim"
para marketing.

- A escolha já gravada entra no `<head>`, antes do `gtag('config')`; o `url_passthrough` leva o `gclid` pelo
  endereço quando não há cookie de anúncio. A chave `ga-disable-G-HDYZZ5JZHF` saiu (cortaria os sinais sem cookie).
- O gtag.js é baixado só pelo bloco, uma vez por página. O `consentimento.js` não baixa o gtag.js; desde 02/11/2026
  ele carrega o `/assets/medicao-eventos.js` onde há `window.gtag` (seção abaixo).
- **Continua só com consentimento:** o `purchase` do curso (Parabéns) e o da doação (`/doe/obrigado/`), porque
  dependem da marca `mcp_purchase_…`/`doe_purchase_…` no `localStorage` (categoria "Estatística e marketing" na
  Política de Cookies); e a origem da visita (`utm_*`, `gclid`) gravada com a inscrição. Quem rejeitou entra no
  `generate_lead` sem cookie, mas não no `purchase`. Mudar isso é outra decisão (a marca no navegador sem
  permissão precisaria de base própria).
- Conferido no Chromium em 02/11/2026 (home e checkout, Google e Meta interceptados): sem escolha e com
  "Rejeitar", gtag.js uma vez, nenhum `_ga`, nenhum fbevents.js; com "Aceitar todos", gtag.js uma vez, `_ga`
  gravado e fbevents.js baixado.

## Convite da newsletter em janela: `site/newsletter/popup.js` (publicado em 02/12/2026)

Pedido do Matheus: um pop-up para as pessoas se cadastrarem na newsletter, nas páginas do site e no fim do cadastro de
voluntário (esse, em [docs/voluntariado.md](voluntariado.md)), com o WhatsApp sempre junto do e-mail.

- **Onde**: arquivo feito à mão, carregado em toda página que tem o chat (`scripts/chat_widget.py`, `tags()`, logo
  depois do `chat.js`), com o hash do conteúdo na URL e cache de um ano (`site/newsletter/.htaccess`). Não abre sozinho
  em matrícula, checkout, escola, doação, cadastro de voluntário, conferência, verificação, bio e links, políticas,
  gestão, financeiro, pedido de documentos, bazar, nas páginas em inglês e espanhol, nem onde já há caixa de e-mail
  própria (`.inst-material`, os guias: a caixa deles também inscreve). Uma página pode se excluir com `data-sem-convite`.
- **Quando**: depois de a pessoa responder ao aviso de cookies (com o aviso na tela, espera; sem resposta, não abre),
  com 8 s na página e metade dela lida, ou 25 s; nunca com o chat, o menu, o painel de cookies ou outra janela abertos,
  com a pessoa digitando, ou com o "Receba novidades" da home na tela. Uma vez por pessoa: visto ou fechado, só volta
  30 dias depois; inscrito (por ele, pela home ou por um guia), nunca mais. O estado fica no armazenamento local
  `cvrj_newsletter`, listado na política de cookies como necessário.
- **O que pede**: nome (opcional), WhatsApp com DDD e e-mail, os dois obrigatórios, e as duas autorizações, cada uma com
  o texto letra por letra do Palácio (`TEXTO_DO_CONSENTIMENTO_WHATSAPP` e `TEXTO_DO_CONSENTIMENTO`). O número é conferido
  no navegador com a mesma regra da rota (celular com DDD). A janela é um `<dialog>` modal: o foco vai para o título (o
  teclado do celular não sobe sozinho), fecha no ×, em "Agora não", no Esc e no toque no fundo escuro; alvos de 44 px ou
  mais; a página não rola atrás dela.
- **Pedido**: `POST /api/newsletter/inscrever` do Palácio, com `origem = popup` e a origem da visita (só com "sim" para
  estatística). Quem já está na lista pelo e-mail recebe o WhatsApp na linha dela, se ainda não houver número.
- **Medição**: `newsletter_convite` (acao = `aberto` ou `fechado`, origem = `popup` ou `voluntariado`; evento novo, não
  marcar como principal), e, com a inscrição aceita, `material_pedido`, `whatsapp_deixado` e a conversão "Cadastro no
  site" do Google Ads (`AW-18530820790/iEQbCL-JhMIdELbFl4RF`), como a caixa dos guias. Comparar `newsletter_convite`
  aberto com `material_pedido` (origem = `popup`) dá a taxa do convite.
- **Conferido** em 02/12/2026 num Chromium de 390 px, servidor local, relógio controlado e a rota do Palácio simulada
  (nada gravado), em `/quem-somos/`, `/historia/`, `/`, `/queimaduras/`, `/privacidade/` e `/voluntariado/cadastro/`: não
  abre com o aviso de cookies sem resposta; abre depois dele; não abre antes de 8 s; abre com metade lida aos 8 s; não
  envia com telefone fixo, sem WhatsApp ou sem as duas autorizações; o pedido leva origem, aceites, WhatsApp e a origem
  da visita; saem `material_pedido`, `whatsapp_deixado` e a conversão; Esc e toque fora fecham; visto, não volta antes de
  30 dias e volta depois; inscrito, nunca mais; não abre nas páginas excluídas, com o chat aberto nem com o formulário da
  home na tela; inscrição pela home conta como inscrito; sem rolagem lateral nem erro de JavaScript (30 verificações).
  **Não testado**: iPhone real, a conversão chegando ao Google Ads e uma inscrição de verdade na tela da Newsletter.

## Eventos de medição carregados pelo aviso de cookies: `medicao-eventos.js` (no ar desde 02/11/2026, no Git desde 30/11/2026)

Em 02/11/2026, às 17h40 de Brasília, depois da publicação do consentimento avançado (seção acima), o
`consentimento.js` do ar foi trocado por fora do repositório. Ganhou um trecho, no fim, que carrega
`https://cruzvermelhariodejaneiro.org/assets/medicao-eventos.js?v=20261102a` em toda página com o bloco de medição
(`window.gtag`), inclusive as da Redação, sem mexer nos geradores. Os dois arquivos ficaram só no servidor até
30/11/2026, quando foram baixados do ar (HTTP, sem credencial) e entraram no Git iguais byte a byte (conferido com
`cmp`):

| Arquivo | Modificado no ar | Tamanho | sha256 (início) |
| --- | --- | --- | --- |
| `site/consentimento/consentimento.js` | 02/11/2026, 20:40:55 UTC | 23.095 bytes | `aa2c7b7e3e` |
| `site/assets/medicao-eventos.js` | 02/11/2026, 20:40:35 UTC | 6.000 bytes | `45e025a78c` |

O `medicao-eventos.js` manda ao GA4 só o nome do evento, a página e o texto e o destino do link clicado: nada que
identifique a pessoa. Sem "sim" para estatística, vai sem cookie, como o resto. Vários desses eventos são principais
no GA4 e conversões importadas no Google Ads (o `newsletter_signup`, por exemplo: seção de 30/11, acima), então mudar
ou tirar um deles muda a contagem das campanhas. O cabeçalho do arquivo descreve cada um:

| Evento | Quando sai |
| --- | --- |
| `newsletter_signup` | inscrição aceita no "Receba novidades" da home (observa `#newsletter-recado`: texto sem `data-erro`) |
| `guia_lido` | 75% de uma matéria (`article.news-article`) rolada |
| `cbfi_interesse` | clique em link para `/cbfi/` |
| `curso_interesse` | clique em link para `/matricula-cursos-presenciais/` (o curso do link, se houver, vai em `curso`) |
| `voluntariado_interesse` | clique em link para `/voluntariado/` ou para o cadastro de voluntário (`destino`) |
| `email_click`, `phone_click` | clique em link `mailto:` ou `tel:` |
| `maps_click` | clique em link do Google Maps |
| `whatsapp_click` | clique em link `wa.me` ou `whatsapp.com` |

Para mexer:

- Os dois são feitos à mão. O `scripts/consentimento.py` não gera o `consentimento.js`: só carimba o hash dele na
  tag da home e das páginas mantidas à mão. `site/assets/` continua fora do Git (fotos); o `.gitignore` abre exceção
  só para o `medicao-eventos.js`.
- Mudou o `medicao-eventos.js`: troque também o `?v=20261102a` no fim do `consentimento.js` (o `/assets/` fica 7
  dias em cache) e publique os dois.
- **A tag do aviso ficou com o hash antigo.** As páginas do ar (e as 118 do repositório) pedem
  `consentimento.js?v=e48ee91603`, o hash da versão sem o trecho; o arquivo de hoje dá `aa2c7b7e3e`. Por isso o
  `consentimento.py` não foi rodado em 30/11/2026: ele trocaria a tag na home, nas cinco páginas mantidas à mão e no
  Impacto das Cores (e os geradores copiariam a troca), e o repositório deixaria de ser igual ao ar. Na próxima
  mudança do aviso, rodar o `consentimento.py` e os geradores, como sempre, e publicar as páginas com a tag nova.
  Até lá, quem baixou o aviso por essa tag antes da troca (02/11, entre a publicação do consentimento avançado e as
  17h40) guarda no navegador a versão sem o trecho (cache de um ano, `immutable`) e não manda esses eventos.

## Carregamento adiado (19/09, à noite)

Os scripts `gtag.js` e `fbevents.js` passaram a carregar depois do `load` da página, em momento
ocioso (`requestIdleCallback`, no máximo 2,5 s). O trecho que cria as filas (`dataLayer` e o stub
`fbq`) continua no `<head>`, então `gtag('config')`, `fbq('init')`, `PageView` e qualquer evento
disparado antes ficam guardados e saem quando os scripts chegam. Conferido ao vivo depois da
mudança: PageView na home, matrícula, checkout, equipe e 404; InitiateCheckout, Lead,
AddPaymentInfo e Purchase no funil, com os mesmos parâmetros.

## Pixel travado de 27/09 a 02/10/2026 (corrigido)

Com o aviso de cookies (27/09), o bloco de medição passou a começar com `fbq('consent', 'revoke')`
antes do `fbq('init')`, e o `fbevents.js` só é baixado depois do "Aceitar todos". Nessa ordem a fila
do Pixel trava. Quando o script chega, a fila já tem `revoke`, `init`, `PageView` e, só no fim, o
`grant`. O Pixel processa o `revoke` e espera o consentimento para seguir com o `init`, mas o `grant`
está atrás na mesma fila e nunca é lido. O script baixava, e nenhum evento saía, nem para quem aceitou.

- **Como apareceu:** no Gerenciador de Eventos (conjunto `2224500131617302`), os PageView caíram de
  cerca de 200 por dia (18 a 25/09) para 1 a 3 por dia (30/09 e 01/10). Na matrícula, o Consultor de
  Dados de Anúncios (Pixel Helper) mostrava "instalado, mas não disparado". O app da Punção cria o
  `fbq` só depois do consentimento e não tinha o problema: a queda dele é a do próprio consentimento.
- **Correção (02/10):** a linha saiu do bloco da home e das 63 páginas que o copiam, e um comentário
  no lugar explica por quê. O `revoke` antes do `init` não faz falta, porque sem permissão o
  `fbevents.js` nem é baixado. Quem retira a permissão depois de dar continua passando por
  `fbq('consent', 'revoke')` (em `cvrjMedicao.aplicar`), e nessa hora o Pixel já está carregado e
  obedece.
- **Conferência:** `scripts/conferir_pixel.js` roda num Chromium, com os envios à Meta e ao GA4
  abortados. Ele exige PageView, ViewContent e InitiateCheckout depois de aceitar, e nada sem escolha,
  com "Rejeitar" ou depois de retirar a permissão. Antes da correção, 9 de 11 cenários falhavam no ar;
  com as páginas corrigidas (`--repositorio`), 11 de 11 passam. A conferência de 27/09 só olhava o
  download do script, e por isso o problema passou.
- **Publicado em 02/10/2026, por volta das 8h55:** as 61 páginas de `scripts/publicacao-pixel.txt`,
  depois de copiar as do ar. Conferido em seguida: as 61 estão iguais ao repositório, byte a byte, e
  `scripts/conferir_pixel.js` passou nos 11 cenários no ar.
- **GA4:** não foi afetado. O gtag processa a fila em ordem, com o Consent Mode.
- **O que esperar:** só quem aceita marketing é medido (LGPD). Os números ficam abaixo dos de antes de
  27/09, quando o Pixel saía para todo mundo.

## API de Conversões da Meta (02/10/2026)

O servidor do site manda à Meta os mesmos eventos do Pixel, com o mesmo id (`event_id` = `eventID`). A Meta
junta os dois num só (deduplicação, até 48 h). Quem tem bloqueador de anúncio continua medido, e os eventos
da inscrição chegam com nome, e-mail e telefone em hash, o que melhora a qualidade da correspondência.

| Evento | De onde sai no servidor | id (igual ao do Pixel) | Dados da pessoa |
| --- | --- | --- | --- |
| PageView | `api/medicao.php` (repasse do bloco de medição) | `window.cvrjIdPageView` | não (IP, navegador, _fbp/_fbc) |
| ViewContent | `api/medicao.php` (página de matrícula) | `vc.…` | não |
| InitiateCheckout | `api/medicao.php` (checkout) | `ic.…` | não |
| Lead | `api/pagamentos.php`, com a inscrição criada | `lead.…` (vai no corpo da inscrição) | nome, e-mail, telefone em hash |
| AddPaymentInfo | `api/pagamentos.php`, cobrança aceita | `<id da compra>-pagamento` | idem |
| Purchase | `mcp_pos_pagamento` (postback, consulta de status ou cartão aprovado) | `<id da compra>` (também o `order_id` e, no GA, o `transaction_id`) | idem, com os sinais guardados |

O **id da compra** (`c.` + 32 caracteres) é um hash do token da inscrição (`mcp_meta_id_da_compra`), e as
páginas o recebem de `status.php` como `id_compra`. O token abre a inscrição (e-mail, PIX e, depois do
pagamento, o link de criar senha na escola) e não pode aparecer no Gerenciador de Eventos nem no GA. Até a
revisão de 02/10 à tarde, o Pixel e o GA recebiam o próprio token.
| Contact | `api/contato.php` (chat e formulário de doação do Dia das Crianças) | `ct.…` (vai no corpo da mensagem) | nome, e-mail e telefone (se houver) em hash |
| ViewContent da página do Dia das Crianças (o Schedule ainda é aceito, mas a página não o manda desde 06/10) | `api/medicao.php`, com `conteudo` (os dados saem de `MCP_MEDICAO_CONTEUDOS`) | `vc.…` | não |

- **Consentimento:** só com marketing ligado (`m=1` no cookie `cvrj_consentimento`) **e** a revisão atual do
  texto do aviso no cookie (`r=2`; `MCP_META_REVISAO` em `api/lib/meta.php` e `REVISAO` em
  `site/consentimento/consentimento.js`). Só o aviso atual grava o `r`. Um "sim" sem ele não vale para o
  servidor: veio do texto anterior (que dizia que nome, e-mail e telefone nunca iam à Meta), do aviso da
  Punção (que grava o mesmo cookie em `.cruzvermelhariodejaneiro.org`) ou de um `consentimento.js` antigo
  guardado no cache. O aviso pergunta de novo a essa pessoa, e o painel "Personalizar" abre com o marketing
  desligado (nada pré-marcado). O Pixel no navegador segue como antes. Enquanto o aviso pergunta de novo, o
  bloco de medição segura os repasses dessa página (`pendentes`) e os manda depois do "sim", com os mesmos
  ids. Os outros sites leem só `v`, `e` e `m` e ignoram o `r`. Um `t` mais de um dia no futuro, ou um `r` com
  mais de dois dígitos, também não vale. Mudou o texto do que vai à Meta: sobe os três números juntos
  (`MCP_META_REVISAO`, `REVISAO` no aviso e `REVISAO` no bloco de medição da home). A primeira versão (14h50) usava o `t` do cookie e uma data de corte, e isso não dizia
  qual texto a pessoa viu.
- **O que nunca vai:** CPF (os Termos das Ferramentas de Negócios proíbem números de documento), mensagem do
  chat, dados do cartão e o token das páginas de acompanhamento (o `t=` sai do endereço; os ids são o id da
  compra). O `external_id` é o SHA-256 do token, que só liga os eventos da mesma inscrição e não o revela.
- **O que fica guardado na inscrição:** a escolha de marketing feita ao se inscrever, a data dela e a
  revisão do texto (`meta_marketing`, `meta_marketing_em`, `meta_revisao`, prova do consentimento) e, só com
  "sim", o IP, `_fbp`, `_fbc` e a identificação do navegador (`meta_ip`, `meta_fbp`, `meta_fbc`, `meta_ua`).
  Os quatro últimos servem só ao Purchase confirmado sem navegador: saem quando ele é aceito pela Meta ou, no
  máximo, em 8 dias (faxina na rotina de 15 minutos, antes das outras tarefas). O Purchase usa esse IP, não o
  IP de segurança da inscrição, e só sai com `meta_revisao` atual.
- **Depois da inscrição, a permissão só pode ser retirada, nunca dada:** quem abre o link da inscrição
  pendente (`status.php`) ou refaz o PIX com o mesmo CPF (`pagamentos.php`, antes da reconsulta) com "não"
  no cookie apaga o "sim" e os sinais, e a troca fica em `mcp_eventos` (`meta_escolha`, com a escolha
  anterior). Um "sim" de quem abre o link não vale, porque o link pode estar com outra pessoa: a mãe que
  paga, a secretaria. Depois do pagamento, nada muda. O link "como o aluno vê" do painel leva `painel=1` e
  não dispara o Purchase do Pixel.
- **Uma compra, um Purchase:** o servidor manda o Purchase na hora do pagamento, e a Meta só junta com o do
  Pixel em 48 h. A tela Parabéns não manda o do Pixel quando o pagamento tem mais de 24 h (outro navegador,
  o e-mail de confirmação, a página de horários) nem quando vem do painel.
- **Freios do repasse (`medicao.php`):** 120 por minuto no site inteiro, e por IP (o /64 no IPv6) 20 por
  minuto e 120 em 10 minutos. Acima disso, os eventos de página ficam só com o Pixel. Quando o teto do site é
  atingido, fica `meta_capi_aviso` `teto` e uma linha no log, no máximo a cada 10 minutos. As contagens usam
  o índice `(tipo, criado_em)` e leem no máximo algumas centenas de linhas. Corpo inválido (evento em lista, id com
  quebra de linha) responde 204 e não vai a lugar nenhum.
- **fbclid longo:** o `_fbc` do navegador vai inteiro (até 600 caracteres; os anúncios de hoje passam de
  200). O fbc montado a partir do fbclid do endereço só vai até 254 caracteres: as páginas e o banco guardam
  255, e um fbclid cortado não pode ir (a Meta proíbe mexer nele).
- **A inscrição nunca depende da Meta:** a escolha e os sinais (`meta_*`) são gravados num UPDATE à parte,
  depois do INSERT da inscrição, porque a cobrança já existe no provedor. Se esse UPDATE falhar (um valor
  estranho no cookie, uma coluna nova que ainda não chegou ao banco), a inscrição fica gravada, a escolha
  fica vazia e o Purchase não sai.
- **Nunca atrapalha o aluno:** os eventos vão para uma fila e saem depois da resposta
  (`fastcgi_finish_request`/`litespeed_finish_request`), com tempo curto. Um evento de site sem a
  identificação do navegador não entra na fila, porque a Meta recusaria o lote inteiro.
- **Acompanhamento:** cada envio de uma inscrição fica em `mcp_eventos` (`meta_capi` com o HTTP, ou
  `meta_capi_falha` com a mensagem da Meta, como token inválido). Dos repasses anônimos, só as falhas, uma a
  cada 10 minutos. Quando a Meta avisa que a versão da API está vencendo (`x-ad-api-version-warning`), fica
  `meta_capi_aviso` e uma linha no log de erros, uma vez por dia.
- **Versão:** `v25.0`, a atual da Marketing API. A Conversions API segue esse calendário, e a v24 vence em
  06/10/2026. Para trocar sem publicar código, use `META_CAPI_VERSAO`.
- **Para ligar:** crie `api/config-meta.php` no servidor (veja o README) com `META_CAPI_TOKEN`. Para
  conferir na aba "Testar eventos" do Gerenciador, use também `META_CAPI_TESTE` com o código da aba, e tire
  depois. Um `config-meta.php` com erro de digitação desliga só a API de Conversões; o checkout segue.
- **Publicado em 02/10/2026, por volta das 14h50 (Brasília):** os 75 arquivos de `scripts/publicacao-capi.txt`,
  depois de copiar os do ar (iguais à versão anterior do repositório). A migração rodou na primeira consulta
  (sem 503), `conferir_publicacao.sh` e `conferir_pixel.js` passaram no ar, e o aviso volta a perguntar só a
  quem tinha ligado o marketing antes de 14h53 (`REVISAO` = `MCP_META_CONSENTIMENTO_DESDE` = 1790963580).
  Sem o token no servidor, a parte do servidor está desligada: o repasse responde 204 e nada é guardado.
- **Revisão adversarial (02/10, à tarde)**, com quatro revisores (segurança, LGPD, especificação da Meta e
  regressões) e um verificador para cada achado. Confirmados e corrigidos: o token ia à Meta como
  `event_id`/`order_id`; quem tinha o link dava o "sim" no lugar do aluno; o "sim" do aviso da Punção ou de
  um aviso antigo valia como o do texto novo; "Personalizar" abria com o marketing pré-marcado; o painel
  sobrescrevia a prova do consentimento; a retirada no PIX refeito não valia; o Purchase do Pixel contava
  duas vezes depois de 48 h; o repasse não tinha teto global; havia o 500 com evento em lista e os padrões
  aceitavam `\n` no fim; o fbclid longo perdia o fbc; e `config-meta.php` não estava no `.gitignore`. Na
  segunda rodada (regressões): as colunas `meta_*` estavam no INSERT feito depois da cobrança (um `r=999` ou
  uma coluna nova ausente derrubava a inscrição com o PIX já gerado); quem era perguntado de novo perdia o
  repasse da página em que respondia; e o teto do site se esgotava sem registro.
  Os verificadores não confirmaram dois achados como defeito, mas eles também mudaram: o IP do Purchase
  passou a ser guardado à parte (`meta_ip`), e a faxina ganhou um try próprio.
- **Correções publicadas em 02/10/2026, às 15h37 (Brasília):** os 70 arquivos de
  `scripts/publicacao-capi-revisao.txt`, depois de copiar os do ar (os 70 eram iguais ao `355d3ae`, a
  publicação das 14h50). A migração rodou na primeira consulta (`status.php` respondeu 404, sem 503);
  `conferir_publicacao.sh` deu "Tudo certo", os PHP e os estáticos no servidor são iguais ao repositório,
  byte a byte, `conferir_pixel.js` passou nos 12 cenários no ar e o aviso, no ar, pergunta de novo a quem
  tem "sim" sem `r` e grava `r=2`. Quem aceitou entre 14h50 e 15h37 (o aviso ainda não gravava o `r`) é
  perguntado mais uma vez. A parte do servidor continua desligada até o token.
- **Testes:** `php scripts/testar_checkout.php` (normalização, hash, consentimento com `r`, id da compra,
  fila, URL limpa), `scripts/testar_meta_integracao.php` (36 cenários de ponta a ponta com MariaDB local e
  uma Meta, uma Unicopag e uma Resend falsas, incluindo o link aberto por outra pessoa, o PIX refeito, os
  freios, o `r=999` e a coluna ausente) e `scripts/conferir_pixel.js` (no navegador, o mesmo id no Pixel e
  no repasse, também para quem responde ao aviso de novo; nada sem permissão).

## Vendas de 03/10 sem Compra no Gerenciador (auditoria de 04/10/2026)

As duas vendas de 03/10 (20h21 e 20h23, cartão, "Taxa de inscrição — Primeiros Socorros Básico") caíram na
conta **CVB** da Únicopag, a da **plataforma da escola**. O checkout deste site cobra pela conta "Matricula
automatica", com o produto "<Curso> — Inscrição" (`api/pagamentos.php`), e não teve venda nesse dia. A página
de matrícula leva à escola pelo link "Veja este curso na plataforma da escola" de cada curso. O caminho exato
das duas pessoas não aparece: as transações chegam sem origem nem campanha.

Nenhum caminho avisava a Meta dessas compras:

- **O Pixel da escola está travado**, com o mesmo defeito corrigido aqui em 02/10: o bloco de medição da escola
  (`escola.cursoscruzvermelha.org`, todas as páginas conferidas no ar em 04/10) tem `fbq('consent', 'revoke');`
  antes do `fbq('init', '2224500131617302')`, e o `fbevents.js` só é baixado depois do "Aceitar". A fila para no
  `revoke` e nenhum evento sai, nem de quem aceitou. Correção, no repositório da escola: apagar só essa linha.
  O `aplicar()` do mesmo bloco já chama `fbq('consent', c.marketing ? 'grant' : 'revoke')` com o Pixel carregado.
- **O pagamento da escola acontece na página da Únicopag**, que o Pixel não vê. Quem avisa é a API de Conversões
  da Redação (ARQUITETURA §8.6), que lê as vendas da Únicopag. Em 04/10 ela ainda não estava ligada.
- **A API de Conversões deste site estava sem o token** (`config-meta.php`). Isso não afetou essas duas
  vendas. O token entrou no servidor em 04/10, às 17h26 (Pendências, item 4).

Conferência das páginas no ar (sitemaps e páginas do funil, 83 endereços): todas as deste domínio têm o bloco
corrigido, menos duas, ambas geradas pela Redação:

- `/acervo/` (publicada em 24/09) está **sem** medição nenhuma. Ela volta com "Atualizar as páginas do acervo", na área Acervo da Redação.
- `/transparencia/` (26/09) está com o **bloco antigo**, que baixa o Pixel e o GA4 sem perguntar. Ela volta
  com "Atualizar a página no site", na área Transparência da Redação.

A Redação não pode mandar as vendas da conta "Matricula automatica": o aviso deste site promete que nome, e-mail
e telefone só vão à Meta com o marketing ligado, e a compra seria contada duas vezes (o id do Pixel é o id da
compra, o da Redação é `unicopag:<hash>`). Por isso matheusmacedo-create/redacao-cruzvermelhariodejaneiro#296 dá à
Redação a escolha das contas (só a CVB marcada) e tira o CPF do envio. Migração aplicada, PR mesclado e publicado em
04/10; o envio foi ligado às 17h01, só para a conta CVB (página padrão `https://escola.cursoscruzvermelha.org/`).

## O que a verificação mostrou e não é problema

- **Cada hit do GA4 sai duas vezes**, para `analytics.google.com` (`G-HDYZZ5JZHF`) e para
  `www.google-analytics.com` com **`G-Z5NWV4RBTT`**. Esse segundo ID não está no código: é um
  destino ligado à Google tag (Administrador → Fluxos de dados → Google tag → Gerenciar →
  Destinos). Ou é uma segunda propriedade sua de propósito, ou sobrou de alguma configuração;
  vale conferir. Dentro de cada propriedade não há contagem dupla.
- Eventos personalizados do GA4 saem em lote alguns segundos depois do `page_view`; é o
  comportamento normal do gtag.
- A página de matrícula e o checkout mudavam a URL (`?curso=`) a cada curso escolhido, e tanto o
  GA4 (medição aprimorada) quanto o Pixel contam mudança de histórico como nova visualização de
  página: gerava um `page_view`/`PageView` extra por clique. Removido em 19/09; a URL só muda por
  navegação real.
- O Pixel não envia nada quando detecta navegador automatizado; em navegador comum envia
  `PageView` e os eventos normalmente (conferido com o sinal de automação desligado).

## Dimensões registradas no GA4 (conferido em 24/10/2026)

Todas personalizadas, de escopo Evento, com o nome igual ao do parâmetro. Um parâmetro novo só aparece nos relatórios
depois de registrado aqui, e o registro não vale para trás. Limite da propriedade: 50.

| Desde | Dimensões |
| --- | --- |
| 03/10/2026 | `assunto`, `payment_type` |
| 24/10/2026 | `curso`, `metodo`, `plano`, `form_id`, `origem`, `local`, `modo`, `secao`, `pergunta`, `bloco`, `destino`, `tela`, `etapa`, `tipo`, `campo`, `http`, `motivo`, `link_id` |

## Pendências

1. **Escola**: GA4 `G-HDYZZ5JZHF` em todas as páginas (hoje a home não tem GA4 e `/cursos` usa
   outra propriedade) e aceitar o parâmetro `_gl` do linker (configuração `linker` no gtag da
   escola com `cruzvermelhariodejaneiro.org`). O site principal já decora os links para a escola.
2. **Vercel**: GA4 em `doar.` e `puncaovenosav1.`; Pixel `Donate`/`Purchase` na confirmação da
   doação, com `value` e `currency`.
3. **Redação**: Pixel nas notícias, termos e privacidade. Feito: em 04/10 as 19 matérias, o índice, termos e
   privacidade estavam com o bloco corrigido. Faltam `/acervo/` e `/transparencia/` (seção de 04/10).
4. **API de Conversões**: feita em 02/10/2026 (seção acima). Token no servidor desde 04/10/2026, 17h26
   (`config-meta.php`, criado pelo conector da Hostinger; responde 403 pelo navegador). É o token do conjunto de
   dados (permissão `read_ads_dataset_quality`): envia eventos, mas não lê o pixel (`GET /{pixel}` dá "Missing
   Permission"). Ele passou pela conversa em que foi configurado: trocar por um novo quando possível.
5. **Correspondência avançada no navegador** (e-mail e telefone em hash no `fbq('init')` de quem deu
   permissão): o servidor já manda esses dados na inscrição; no navegador, é opcional.
6. **Redação**: o modelo das notícias (`lib/site/analytics.ts`) tinha a mesma linha que travava o
   Pixel; corrigido em matheusmacedo-create/redacao-cruzvermelhariodejaneiro#287. Depois do merge,
   usar o "Regerar". Em 02/10, só o índice `/noticias/` tinha o bloco que trava; 17 das 19 matérias
   estavam sem Pixel, e uma matéria e `/transparencia/` tinham o bloco antigo, que baixa o Pixel
   sem perguntar.
7. **Escola**: feito em 04/10 (matheusnsp/ESCOLA_CRUZ_VERMELHA#77, publicado às ~18h20). O `revoke` saiu de
   antes do `init`, e a conferência no navegador mostrou o PageView depois do "Aceitar todos". A política da
   escola passou a citar as compras avisadas à Meta (legítimo interesse, com oposição). Antes da correção, o Pixel
   da escola não mandava nada. A política de privacidade da escola diz que à Meta vão só as páginas vistas, e só
   com permissão. Antes de ligar a API de Conversões da Redação para a conta CVB, ela precisa dizer também que
   a compra (nome, e-mail e telefone em código) vai à Meta, e com qual base legal.
8. **Token no endereço** (visto em 24/10/2026): Parabéns, pendente, horários e o obrigado da doação abrem com
   `?t=<token>`, e o GA4 (`page_view`, `dl`) e o Pixel (`PageView`) recebem o endereço inteiro. O token abre a
   inscrição ou a doação. Caminho: no gtag dessas telas, `page_location` sem o `t` (gerado por `gerar_checkout.py`
   e `gerar_doe.py`); no Pixel, não carregar nessas telas ou tirar o `t` da barra depois de ler.
