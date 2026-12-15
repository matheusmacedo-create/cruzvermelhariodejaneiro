# Cruz Vermelha Brasileira – Rio de Janeiro · site institucional e ligação com a escola

Revisão para Ad Grants de 19/10/2026: [correções, testes e roteiro de publicação](docs/revisao-ad-grants-2026-10-19.md). Novas inscrições sem contribuição de divulgação, identificação da escola no checkout, doação sem promessa futura e imagem móvel versionada. A documentação abaixo preserva o histórico anterior; consulte a revisão para o estado desta entrega.

Opcionais do checkout em 17/11/2026: [custos de processamento de 5% e divulgação de 10% do valor do curso, também com cupom](docs/checkout-opcionais-2026-11-17.md). A contribuição para divulgação removida na revisão para Ad Grants voltou, agora em percentual.

Este repositório guarda a parte **institucional (social)** da presença digital da
CVB-RJ: as páginas estáticas do site principal `cruzvermelhariodejaneiro.org`, o kit de
SEO da escola e os scripts para publicar. A Redação, a intranet e os demais sistemas são
projetos separados e têm seus próprios repositórios.

## Mapa do ecossistema (levantado em 16/09/2026)

| Endereço | O que é | Onde roda | Observações |
| --- | --- | --- | --- |
| `cruzvermelhariodejaneiro.org` (e `www`) | Site institucional: home, doação, equipe, campanha do agasalho, notícias, termos, privacidade (`cursos.html` saiu do ar em 18/09/2026 e responde 301 para a matrícula) | Hostinger, hospedagem compartilhada (conta `u448697994`, plano Business, LiteSpeed, SSL ativo com redirecionamento HTTPS) | HTML estático. As páginas mantidas à mão estão em `site/`. `noticias/`, `termos/`, `privacidade/`, `sitemap.xml` e `robots.txt` são gerados pela **Redação** via FTP. |
| `cruzvermelhariodejaneiro.org/matricula-cursos-presenciais/` | **Matrícula cursos presenciais**: catálogo dos 7 cursos publicados na escola, inscrição de R$ 99, cabeçalho e rodapé da home | Hostinger, mesma pasta do site (`public_html/matricula-cursos-presenciais/`) | Página gerada por `scripts/gerar_matricula_presencial.py` a partir de `cursos.json` (sincronizado do catálogo da escola por `scripts/sincronizar_catalogo.py`). Definição do produto em `docs/briefing-matricula-cursos-presenciais.md`. |
| `escola.cursoscruzvermelha.org` | **Escola de Educação e Saúde CVB-RJ**: catálogo de cursos, turmas, matrícula, login de alunos | Render (`escola-cruz-vermelha-1.onrender.com`), atrás da Cloudflare | App Node/Express (cookie `escola.sid`). Domínio **separado de propósito**, por resiliência após uma queda do domínio principal. Também responde em `escola.cruzvermelhariodejaneiro.org` (CNAME já existente). |
| `cursoscruzvermelha.org` (raiz e `www`) | Domínio da escola | DNS na Hostinger, mas em **outra conta** (não aparece nesta) | A raiz mostra a página "Parked Domain" da Hostinger com `robots.txt` bloqueando tudo. Só o subdomínio `escola.` está em uso. |
| `redacao.cruzvermelhariodejaneiro.org` | Redação: central de comunicação, publica notícias no site principal | Vercel (Next.js) + Supabase | Projeto separado (`redacao-cruzvermelhariodejaneiro`). Regenera `sitemap.xml` e `robots.txt` do site principal a cada notícia publicada. |
| `doar.cruzvermelhariodejaneiro.org` | Página de doação | Vercel | |
| `projetocores.cruzvermelhariodejaneiro.org` | Landing page "Impacto das Cores" | Hostinger (`public_html/projetocores/`) | Aponta para a página de doação. |
| `puncaovenosav1.cruzvermelhariodejaneiro.org` | Landing page do curso de Punção Venosa | Vercel | Projeto `puncaovenosa-fullautomatic`. |
| `links.` e `link.cruzvermelhariodejaneiro.org` | "CVB Links", central de links em PHP/MySQL | Hostinger (`public_html/links/` e `/link/`) | `links.` está redirecionando para `install.php` (instalador exposto, ver "Pontos de atenção"). `link.` mostra a página padrão. |
| `cruzvermelhariodejaneiro.com` / `.online` / `cruzvermelhaitaguai.org` | Domínios registrados na mesma conta | Hostinger | `.online` estacionado; `.com` e `cruzvermelhaitaguai.org` com pasta vazia. |
| E-mail `@cruzvermelhariodejaneiro.org` | Caixas na Hostinger Mail; envios transacionais via Resend (`@`, `noticias.`, `info.`, `parceria.`) | Hostinger + Resend | DMARC em `p=none` (só monitoramento). |

Search Console: o domínio `cruzvermelhariodejaneiro.org` já está verificado por registro TXT
(`google-site-verification`), o que cobre todos os seus subdomínios. A escola
(`escola.cursoscruzvermelha.org`) precisa de verificação própria.

## Como o site principal se liga à escola

Já no ar (16/09/2026):

1. **Atalho curto**: `https://cruzvermelhariodejaneiro.org/escola` responde **301** para
   `https://escola.cursoscruzvermelha.org/` (redirecionamento criado na Hostinger). Serve
   para posts, bio das redes, impressos e WhatsApp.
2. **Apelido sob o domínio principal**: `https://escola.cruzvermelhariodejaneiro.org/` já
   servia a escola (CNAME para o Render, com HTTPS). Fica como caminho alternativo; o
   endereço oficial continua sendo `escola.cursoscruzvermelha.org` (ver `escola/`).

Publicados na Hostinger em 16/09/2026, com a fonte em `site/` (ver `site/README.md`):

3. **Links diretos por curso** em `cursos.html`: cada card ganha o botão "Ver turmas e
   inscrever-se" apontando para a página do curso na escola, além do link "Plataforma da
   Escola" no menu e no rodapé e do aviso de que datas e valores atualizados ficam na
   plataforma.
4. **Home** (`index.html`): os três destaques de curso e os três cards menores passam a
   apontar para a página exata do curso na escola (antes todos iam para a home da
   plataforma); "Ver todos os cursos" vai para o catálogo; o rodapé ganha "Escola de
   Educação e Saúde".
5. **Dados estruturados (JSON-LD)**: a home declara a instituição (`NGO`) com a escola como
   `subOrganization`, e `cursos.html` declara a lista de cursos (`Course`) com `url` na
   escola e `provider` ligado à instituição. Isso diz ao Google que os dois domínios são a
   mesma organização. O par simétrico para a escola está em `escola/head-seo.html`.
6. **Canonical** nas duas páginas editadas (`www` e apex servem o mesmo conteúdo).

> **18/09/2026:** `cursos.html` saiu do ar (estava desatualizada e confundia quem ia se matricular).
> Responde **301** para `/matricula-cursos-presenciais/`, que passou a ser a vitrine de cursos do
> domínio e carrega a lista de cursos em JSON-LD (`Course`). Os itens 3 e 5 acima ficam como
> histórico; os menus de `doacao.html` e `campanha-agasalho.html` passaram a apontar "Cursos"
> para a plataforma da escola, como a home.

## Sitemaps e indexação

Desde 19/09/2026 o domínio tem um **índice de sitemaps**:
`https://cruzvermelhariodejaneiro.org/sitemap-index.xml`. É o único endereço a enviar no Google
Search Console (propriedade de domínio `cruzvermelhariodejaneiro.org`, verificada por DNS, que cobre
todos os subdomínios). Ele aponta para três arquivos:

| Arquivo | Conteúdo | Fonte |
| --- | --- | --- |
| `sitemap-paginas.xml` | 8 páginas fixas do domínio principal, com `lastmod` real (`Last-Modified` do servidor), `changefreq`, `priority` e as imagens de cada página (37, com título tirado do `alt`) | `scripts/gerar_sitemaps.py` |
| `sitemap-subdominios.xml` | landing pages `doar.`, `projetocores.` e `puncaovenosav1.` (11 imagens) | idem |
| `sitemap.xml` | páginas fixas + notícias, sempre atual (a Redação regenera a cada notícia); **fonte única das notícias** | Redação; não editar aqui |

Regras do gerador: confere ao vivo cada URL e cada imagem (só entra o que responde 200); deixa de
fora página com `noindex` ou com canonical apontando para outro endereço; nunca inventa `lastmod`
(sem fonte confiável, omite); ignora logotipos, logos de parceiros e pixels de rastreio. Os arquivos
validam contra os XSD oficiais (sitemaps.org e extensão de imagem do Google). Para
regenerar e publicar:

```
python3 scripts/gerar_sitemaps.py
scripts/publicar_hostinger.sh site/sitemap-index.xml site/sitemap-paginas.xml site/sitemap-subdominios.xml
```

e limpar o cache. Vale rodar de novo quando uma página fixa mudar ou quando entrarem notícias (o
`sitemap.xml` da Redação já cobre as novas). O `sitemap-noticias.xml` saiu do índice em 19/10/2026:
fora do ar ele ficava defasado e listava notícias diferentes das do `sitemap.xml`.

Ficam fora do índice, de propósito: `www.` (canonical no apex); `escola.cruzvermelhariodejaneiro.org`
(apelido da escola, cujo canonical é `escola.cursoscruzvermelha.org`); `redacao.` (ferramenta
interna); `links.` e `link.` (instalador exposto e página padrão); `cursos.html` e `/escola` (301);
as três telas do checkout (`noindex`) e a API; e `/verificar/`, escondida de propósito (ver
"Verificação de documentos em `/verificar/`").

- **Escola**: fica em outro domínio (`cursoscruzvermelha.org`), então não pode entrar no índice
  até a escola estar verificada na **mesma conta** do Search Console. Não tinha `robots.txt` nem
  `sitemap.xml` (ambos 404 ainda em 19/09) nem `canonical`, e o mesmo conteúdo aparece em três
  hosts. O kit em `escola/` resolve isso; leia `escola/README.md`. Enquanto o kit não for para o
  Render, existe a cópia `https://cruzvermelhariodejaneiro.org/sitemap-escola.xml` (10 URLs, fonte
  em `site/sitemap-escola.xml`), para enviar à parte depois da verificação. Regenerar quando
  entrarem cursos novos: `python3 scripts/gerar_sitemap_escola.py`.
- **`robots.txt`** do domínio é regravado pela Redação a cada notícia e aponta para os dois mapas
  (`sitemap-index.xml` e `sitemap.xml`). `site/robots.txt` tem o mesmo conteúdo: mudou um, mudar o
  outro (em `lib/site/sitemap.ts`, na Redação), senão a próxima notícia desfaz a mudança.

## Próximos passos

1. No app da escola (Render): copiar `escola/robots.txt` e `escola/sitemap.xml` para a
   pasta pública, ou instalar `escola/seo.js` (canonical + robots + sitemap dinâmico).
2. Search Console: na propriedade do domínio principal, enviar
   `https://cruzvermelhariodejaneiro.org/sitemap-index.xml`. Depois, adicionar a propriedade
   `https://escola.cursoscruzvermelha.org/` (verificação por meta tag no layout do app) e enviar
   o sitemap da escola.
3. Publicar no Instagram/Facebook e na bio o atalho `cruzvermelhariodejaneiro.org/escola`.

## Política de Privacidade: inscrição na newsletter pela conversa do WhatsApp (publicado em 15/12/2026)

Pedido do Matheus: "ter os dois fluxos, um de disparo e outro de nutrição de leads que entraram em contato e se
cadastram para receber mais mensagens", com a inscrição só pelo WhatsApp, sem pedir e-mail.

- **O que é do Palácio** (PR #460 de lá, migração `cvrj_newsletter_so_whatsapp`): quem escreve ao número da
  newsletter e não está na lista recebe o convite, cujo texto é a autorização e aponta para `/privacidade/`; o toque
  em "Quero receber" inscreve só com o número.
- **O que mudou aqui:** a seção "Newsletter" da Política de Privacidade, em português, inglês e espanhol (o que fica
  da inscrição pela conversa, o registro dos botões tocados, a entrega e a leitura, como sair) e a Kapso entre os
  intermediários do WhatsApp e nas transferências para fora do Brasil. Revisão da privacidade: 15/12/2026.
- **Publicado em 15/12/2026, por volta das 18h40**, com o OK do Matheus: `scripts/publicacao-newsletter-whatsapp.txt`
  (o cabeçalho tem o roteiro e o desfazer). As mesmas páginas levaram o texto da foto do cartaz da Campanha do
  Desengasgo (`scripts/publicacao-foto-do-cartaz.txt`), que estava pronto desde 14/12 e não tinha ido ao ar.
- **Contrato com o Palácio:** mudou o texto do convite (`CONVITES_DA_NEWSLETTER` em
  `lib/newsletter/whatsapp-regras.ts` de lá) no que ele promete ou coleta, muda a seção "Newsletter" daqui.

## Carimbo de tempo com autoridade de reserva em `/verificar/` e `/gestao/` (10/12/2026) — NÃO publicado

A FreeTSA passou a responder 500 a todo pedido de carimbo, e os lotes de 06 a 09/12 da trilha ficaram
sem o `.tsr` (o resto de cada lote, assinatura, Bitcoin e arquivos, saiu normalmente). O Palácio ganhou
reserva: tenta a FreeTSA e, se ela falhar, a DigiCert e depois a Sectigo (`lib/auditoria/tsa.ts` e
`docs/auditoria-publica.md` de lá). Um carimbo de reserva não se confere com os certificados da FreeTSA,
então o texto daqui mudou junto:

- **`/verificar/`** (`scripts/gerar_verificar.py`), passo 3 de "Como conferir sem depender da Cruz
  Vermelha": diz que a autoridade de costume é a FreeTSA e que há reserva, ensina a ver no próprio
  arquivo quem emitiu (`openssl ts -reply ... -token_out` e `openssl pkcs7 -print_certs`) e dá os dois
  comandos de conferência: o da FreeTSA, como antes, e o das reservas, com as raízes do sistema
  operacional (`-CAfile /etc/ssl/certs/ca-certificates.crt`). Para macOS e Windows, onde esse arquivo não
  fica nesse lugar, a página ensina a baixar a raiz da própria autoridade (DigiCert Trusted Root G4;
  USERTrust RSA Certification Authority, para a Sectigo, convertida de DER para PEM) e usar o arquivo em
  `-CAfile` (acréscimo de 10/12, apontado na revisão do PR 214).
- **`/gestao/`** (`scripts/gerar_gestao.py`): o selo "Relógio independente" diz "pela FreeTSA, com
  DigiCert e Sectigo de reserva". O gerador também atualizou os números da corrente (77 lotes).

Conferido: os dois comandos novos rodados aqui com carimbos de verdade da DigiCert e da Sectigo
(`Verification: OK`), e as duas páginas em 390 px. Lista de publicação:
`scripts/publicacao-carimbo-reserva.txt`. **Publicar só depois que o Palácio estiver com a reserva em
produção**; antes disso o texto promete o que o sistema ainda não faz.

## Aceite único publicado (10/12/2026)

Com o OK do Matheus, os 69 arquivos de `scripts/publicacao-aceite-unico.txt` foram ao ar por volta das 17h24: uma caixa
só em todos os formulários do site, política de 06/12/2026 e `politicas.json` atualizado no servidor. A home do ar voltou
a ser a do repositório. Exceção: `/gestao/` foi enviada na versão do commit `e04be93` (só a tag do convite), porque a do
repositório já traz o texto do carimbo de reserva, que espera a publicação de `scripts/publicacao-carimbo-reserva.txt`.
O cabeçalho da lista traz o que foi e o que não foi conferido.

## Banners da Campanha do Desengasgo na home, em rodízio semanal (publicado em 10/12/2026)

Pedido do Matheus: "faça alguns banners da campanha de desengasgo e vá alterando no decorrer das próximas semanas".

- **Quatro banners**, no desenho dos banners das turmas: o cartaz grátis (`/desengasgo/#cartaz`), "Tem bar ou
  restaurante?" (`/desengasgo/#participar`), "Sua empresa pode apoiar" (`/desengasgo/#apoiar`) e "Alguém engasgou?"
  (`/rcp-e-manobra-de-heimlich/#engasgo`). Artes, fonte e calendário em `docs/criativos/banners-desengasgo/`.
- **Rodízio automático:** os quatro levam `data-rodizio` no carrossel da home (`#hp-banners`), e o script deixa só o da
  vez, na frente dos banners das turmas. A vez muda a cada 7 dias, contados de 10/12/2026, sem publicar de novo.
- O script do carrossel também passa a marcar o primeiro banner que sobra como `eager` e `fetchpriority="high"` (antes,
  vencido o primeiro, o da frente ficava `lazy`), e os botões dizem "Banner", não "Curso". Saiu da página o banner da
  Lei Lucas de 09/12, vencido.
- Os textos repetem a página `/desengasgo/`, que é do Palácio: mudou lá (prazo da lei, regulamento, tamanhos do
  cartaz), muda nas artes.
- Conferido no Chromium, a 390 px e 1366 px, com o relógio em 10/12, 17/12, 24/12, 31/12, 07/01 e 10/02: um banner da
  campanha por semana, na ordem, nenhuma imagem faltando, sem erro de JavaScript e sem rolagem lateral.
- **Fotos reais:** os banners de estabelecimento, apoio e passo a passo usam fotos de aulas na sede, as mesmas da
  página de matrícula (`aula-engasgo-bebe-instrutor`, `aula-salao-cruz`, `aula-manobra-heimlich`). As pastas do
  computador do Matheus não estavam liberadas para a sessão, e o Drive da filial não tinha fotos do assunto.
- **Publicado em 10/12/2026, por volta das 17h18**, com o OK do Matheus: `scripts/publicacao-banners-desengasgo.txt`
  (16 imagens e a home), cache limpo, conferido no ar. **A home enviada foi a do ar com só os banners por cima**, porque
  a do ar ainda não tinha o aceite único (não publicado): o cabeçalho da lista explica. A credencial temporária saiu de
  `POST /api/hosting/v1/files/upload-urls` da API da Hostinger (corpo com `username` e `domain`), sem ecoar valores.

## Banners das turmas de janeiro de 2027 na home (publicado em 05/12/2026)

Pedido do Matheus, com a lista de próximas turmas do painel do Palácio: "atualize todos os banners do site".

- **Home**: o carrossel passa a ter Lei Lucas 09/12 (o que já estava), Primeiros Socorros 08/01, Lei Lucas 14/01,
  Complementação Cuidador de Idosos 15/01, Punção Venosa 16/01 e Curativos 30/01. Saíram os de 28/11, 02/12 e 05/12.
  Artes e fonte em `docs/criativos/banners-turmas-jan-2027/` (o LEIAME explica cada uma).
- **Turmas**: o `oferta.json` não tinha janeiro, porque a sincronização diária estava parando sem gravar. Dois motivos:
  a escola passou a escrever "Escolha a sua turma" em algumas páginas (corrigido em `scripts/sincronizar_turmas.py`,
  com teste) e trocou o endereço do curso de Cuidador de Idosos (abaixo). Sincronizado à mão, sem esse curso: entraram
  08/01, 14/01 e 30/01, e a turma de Punção Venosa de 05/12 foi adiada pela escola para 16/01 (o mesmo id).
- **Pendente, não feito aqui**: a escola trocou "Cuidador de Idosos (Curso Livre)", de 160 horas, por "Complementação
  Cuidador de Idosos (Curso Livre)", de 100 horas e R$ 900, só para quem já tem certificado com menos de 160 horas. O
  `scripts/sincronizar_catalogo.py` traria o curso com outro slug (`complementacao-cuidador-de-idosos`), o que mexe em
  links, guias e pedidos já feitos, e pede decisão. Enquanto isso o `sincronizar_turmas.py` continua parando nesse curso
  (404), o site segue oferecendo o curso antigo em fila de espera, e o banner da Complementação leva à página da Escola.
  A mesma sincronização mostra a taxa de inscrição de volta em Curativos e na Lei Lucas na escola.
- Conferido: `testar_checkout.php` (907, 0 falhas), `testar_pagar_tudo.php` (320, 0 falhas),
  `sincronizar_turmas.py --teste`, `validar_jsonld.py` (0 erros) e a home no Chromium a 390 px e 1366 px (seis banners,
  nenhuma imagem faltando). Publicação: `scripts/publicacao-banners-turmas-jan-2027.txt`.
- **Publicado em 05/12/2026, por volta das 15h28**, com o OK do Matheus: 24 arquivos, cache limpo,
  `conferir_publicacao.sh` "Tudo certo." e `api/info.php` com as turmas de janeiro. O checkout no ar vinha de um branch
  publicado em 30/11 e nunca mesclado (`claude/charming-shannon-trxygq`: aviso da ÚnicoPag no PIX e questionário de
  horários desligado); ele foi trazido para este branch, para a publicação não apagar o aviso. As outras telas da
  matrícula (parabéns, pendente, pagar a matrícula etc.) não foram regeradas nem publicadas.

## Campanha do Desengasgo: o centro da campanha em `/desengasgo/` (04/12/2026; política publicada, página ainda não)

Pedido do Matheus: o centro da Campanha do Desengasgo, com a captação de empresas parceiras e a prestação de contas
(quem apoia, quantas pessoas foram alcançadas, os próximos meses, até o fechamento). A campanha acompanha a Lei
nº 15.556, de 27/11/2026, que obriga bares, restaurantes e lanchonetes a manter cartaz com as manobras de desobstrução
das vias aéreas ([texto no Planalto](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/L15556.htm)). O
regulamento ainda não saiu: nenhum cartaz é chamado de "oficial".

- **A página `/desengasgo/` não é deste repositório.** É gerada e gravada pelo Palácio Virtual (tela "Campanha do
  Desengasgo", só para a administração), a partir do que a equipe lança lá: apoiadores, entregas, cronograma, uso do
  dinheiro, metas e fechamento. Não escreva nessa pasta daqui. Ela só existe no ar depois da primeira publicação pela
  tela; daí em diante, cada lançamento regera a página. O Palácio também a põe no `sitemap.xml`.
- **Sem pagamento na página.** A empresa deixa o contato num formulário (pedido de proposta) e a equipe fecha por
  contrato. O formulário manda para `/api/publico/campanha/proposta` do Palácio.
- **Daqui, nesta entrega:** só a Política de Privacidade (PT/EN/ES, revisão 04/12/2026), que passou a descrever o pedido
  de proposta. Lista: `scripts/publicacao-desengasgo-privacidade.txt` (antes ou junto da primeira publicação da página).
- **Publicado em 04/12/2026**, com o OK do Matheus: as três páginas da política (cache limpo, `conferir_publicacao.sh`
  "Tudo certo."). No Palácio, a migração entrou em produção e o PR 434 foi mesclado no mesmo dia. A página `/desengasgo/`
  só vai ao ar quando a administração apertar "Publicar a página no site" na tela da campanha.
- **Fica para depois de a página estar no ar:** os links para ela em `/rcp-e-manobra-de-heimlich/`, em
  `/empresas-e-orgaos-publicos/` e nas campanhas da home (antes disso dariam 404).
- **Cadastro de estabelecimentos, QR e mapa (segunda rodada, política publicada em 05/12/2026):** o dono do bar,
  restaurante ou lanchonete se cadastra na própria `/desengasgo/` ou pelo WhatsApp da filial, confirma por um toque
  (e-mail ou WhatsApp), só entra no mapa depois da primeira leitura do QR, recebe o comprovante de participação e o QR do cartaz dele, e
  cada leitura do QR conta um acesso. Os endereços `/desengasgo/c/<código>` (QR) e `/desengasgo/p/<código>`
  (comprovante) são redirecionados ao Palácio pelo `.htaccess` que ele grava na pasta: **estão impressos nos cartazes
  e não mudam**. O mapa (OpenStreetMap) só carrega no toque. Quem marca as novidades entra na newsletter com a origem
  `desengasgo`. Daqui, de novo, só a Política de Privacidade (mesma lista de publicação). O comprovante não atesta
  cumprimento da lei, e o cartaz em PDF com o QR entra quando a arte existir.
- Palácio: branch `claude/elegant-wozniak-cfvejq`, migração `20261204120000_cvrj_captacao_campanha.sql` (seis tabelas
  `captacao_*`). Detalhes em `ARQUITETURA.md` §7.41 e `docs/ECOSSISTEMA.md` de lá.

## Novidades da filial no cadastro de voluntário e convite da newsletter em janela (publicado em 02/12/2026)

Pedido do Matheus: mandar a newsletter também aos voluntários e criar um pop-up para as pessoas se cadastrarem. Decisões
dele: **só os próximos voluntários** (quem já se cadastrou não autorizou), o pop-up **no fim do cadastro e para os
visitantes do site**, e **o WhatsApp sempre junto do e-mail** ("e-mail nesse nicho não é muito forte").

- **Cadastro de voluntário**: caixa opcional e desmarcada "Quero receber as novidades da filial no WhatsApp e no e-mail",
  com a autorização do WhatsApp para o celular da ficha; quem não marca vê o convite em janela no fim, com os dados da
  ficha já preenchidos. A inscrição vai do navegador ao Palácio, à parte da ficha (origem `voluntariado`).
- **Convite em janela** (`site/newsletter/popup.js`, feito à mão, carregado junto do chat por `scripts/chat_widget.py`):
  uma vez por pessoa, depois da resposta ao aviso de cookies e de metade da página lida (ou 25 s), fora de matrícula,
  checkout, doação, cadastro, políticas, outras línguas e páginas com caixa de e-mail própria. Pede nome (opcional),
  WhatsApp e e-mail, com as duas autorizações (origem `popup`). Manda a conversão "Cadastro no site" do Google Ads.
- **Palácio** (branch `claude/busy-dijkstra-9mlmos`): migração `cvrj_newsletter_origem_voluntariado_popup` **aplicada em
  produção em 02/12/2026**, com a autorização do responsável; a rota grava as duas origens novas e o WhatsApp de quem já
  estava na lista pelo e-mail. PR matheusmacedo-create/redacao-cruzvermelhariodejaneiro#433, no ar em 02/12/2026.
- **Política de Privacidade e de Cookies** (PT/EN/ES, revisão 02/12/2026): item "Novidades da filial" na seção
  Voluntariado, a linha "Newsletter" e o armazenamento local `cvrj_newsletter`.
- Detalhes, medição e o que foi conferido: [docs/voluntariado.md](docs/voluntariado.md) ("Novidades da filial no cadastro
  e convite do site") e [docs/rastreamento.md](docs/rastreamento.md) ("Convite da newsletter em janela"). Lista de
  publicação: `scripts/publicacao-newsletter-convite.txt` (Palácio no ar primeiro).
- **Publicado em 02/12/2026, por volta das 11h55**, com o OK do Matheus: 59 arquivos, cache limpo, `conferir_publicacao.sh`
  "Tudo certo." e os três sitemaps regerados e publicados. Foram junto o ícone do X no rodapé (f344a5e), que faltava no
  resto do site, e, antes, o branch recebeu o "CBFI sem data" (PR 203, já no ar), para não voltar a "janeiro de 2027".
  O que foi conferido no ar e o que não foi está no cabeçalho da lista.

## Guia do verão no Rio: `/guia-do-verao-no-rio/` (02/12/2026, rascunho, NÃO publicado)

Guia de orientação para chuva forte, calor extremo e ressaca na cidade do Rio (alertas, sirenes, deslizamento,
alagamento, calor, mar, depois da chuva, telefones), no molde do guia das chuvas do site de Petrópolis. O texto vem do
`guia.md` do pacote "2026-11-24 Chuvas de verão RJ" da Consciência, sem reescrita.

- Entrada nova em `site/institucional.json`, gerada por `scripts/gerar_institucional.py guia-do-verao-no-rio`.
- **Rascunho de verdade:** a entrada tem `"noindex": true` (robots `noindex, nofollow`, sem o chat de contato) e fica
  fora do menu, do sitemap (`gerar_sitemaps.py` usa lista manual), de `GUIAS` e de `CONVITE_APOIO`; nenhuma página aponta
  para ela. `"barra_emergencia": true` liga o quadro "Em perigo" em destaque, os telefones clicáveis e a barra fixa
  "Emergência: 199 / 193".
- Antes de abrir ao público: reconferir o Plano Verão 2026/2027 da Defesa Civil (sirenes, pontos de apoio, canais,
  estágios), os telefones da Light e da Naturgy e o prognóstico do INMET; decidir menu e sitemap, tirar o `noindex` e
  rever a sobreposição com `/verao-seguro/` e `/el-nino/`. Publicar é outro passo (`scripts/publicar_hostinger.sh`).

## CBFI sem data depois da turma de 28/11 (publicado em 01/12/2026)

A turma do CBFI de 28/11/2026 passou e `/cbfi/`, `/voluntariado/` e `/cursos-gratuitos/` ainda levavam, no HTML, o
texto dela ("Próxima turma do CBFI, na sede. Ela está aberta a quem se cadastrar no voluntariado agora…"). Conferido no
ar em 01/12: com JavaScript, o visitante já via o texto de janeiro de 2027 (o script de `scripts/cbfi.py` troca desde
29/11); sem JavaScript, e no JSON-LD do FAQ de `/cbfi/` e `/voluntariado/`, continuava a turma.

- **Sem data** (Matheus, 01/12/2026: "não coloque data ainda"): o texto de depois da turma em `site/institucional.json`
  deixa de citar janeiro de 2027. A próxima turma e as novas entradas "ainda não têm data", e a equipe do voluntariado
  chama os cadastrados pelo WhatsApp quando elas abrirem. `/cbfi/` e `/voluntariado/` passam a "Atualizado em
  01/12/2026".
- **Regeradas** por `gerar_institucional.py` depois de 28/11, as três páginas ficam só com esse texto, sem o script da
  troca e sem o link para `/cbfi/` que só existia no texto da turma. As outras páginas do gerador saem iguais.
- **Ainda com janeiro de 2027**: a API (`MCP_VOL_PROXIMAS_ENTRADAS` em `api/lib/voluntarios.php`: e-mail de
  confirmação, tela de sucesso, ficha repetida, aviso à equipe), `/voluntariado/cadastro/`
  (`gerar_voluntariado_cadastro.py`), a home e o chat (`faq-home.json`, `chat.js`) e a `/bio/` (`gerar_bio.py`). Para
  tirar a data de lá também, mudar esses textos e publicar a API e as páginas juntas.
- **Quando houver data**: citá-la nos textos de depois da turma em `institucional.json` (e nos lugares acima) ou, para
  uma turma nova com a troca automática, seguir "Outra turma" em "CBFI de 28/11/2026".
- Publicação: `scripts/publicacao-cbfi-sem-data.txt`, **publicada em 01/12/2026, às 08h53**, com o OK do Matheus.
  Foi junto o ícone do X no rodapé (f344a5e), que está na `main` e não estava no ar, para o arquivo no ar ficar igual
  ao do Git: até o resto do site ser publicado, o X aparece no rodapé só dessas três páginas. Cache limpo,
  `conferir_publicacao.sh` "Tudo certo." e os três sitemaps regerados e publicados (o estado e o que foi conferido
  estão no cabeçalho da lista).

## Quem recebe o PIX: ÚnicoPag no checkout (publicado em 30/11/2026)

Pedido do Matheus: dizer em todos os checkouts que o PIX é processado pela ÚnicoPag, a intermediária do pagamento, para
quem paga não estranhar o nome que aparece no app do banco.

- **Painel do QR code** (checkout, "Processando…" e "Pagar a matrícula"): caixa "Quem recebe este PIX", logo abaixo do
  botão de copiar. Diz que a ÚnicoPag é a instituição de pagamento que intermedeia as inscrições da escola, que o app do
  banco **pode** mostrar a ÚnicoPag em vez da Cruz Vermelha, que ela repassa o valor ao recebedor (O-CVB Filial Rio de
  Janeiro Ensino Ltda, CNPJ 67.733.551/0001-35, o mesmo de "Venda e recebimento") e pede para conferir o valor antes de
  confirmar. `avisoQuemRecebe()` em `static/checkout.js` e `static/matricula.js` (o mesmo texto nos dois).
- **Formulário**: uma linha embaixo de "Venda e recebimento" no checkout (`PROCESSADOR` em `scripts/gerar_checkout.py`) e
  no fim do formulário de "Pagar a matrícula".
- **E-mails com o código PIX**: o "Falta só o PIX" e o lembrete trazem o mesmo parágrafo depois do código
  (`mcp_email_b_quem_recebe_pix()` em `api/lib/email.php`). O `mcp_bloco_pix()` não mudou, porque o e-mail da doação
  também o usa.
- **Fora, de propósito: a doação.** Em `/doe/`, o PIX é da Donaty desde 21/10/2026; só o cartão é da ÚnicoPag, e o FAQ
  "A doação é segura? Quem processa o pagamento?" já explica isso. Dizer ÚnicoPag no PIX da doação seria falso.
- **O que o texto não diz**: o nome exato que o banco mostra (varia e não foi conferido num PIX real), "autorizada pelo
  Banco Central" e o CNPJ da ÚnicoPag, que não estão confirmados no repositório nem em fonte pública. Se a ÚnicoPag
  confirmar esses dados, dá para acrescentar.
- **Testes**: `testar_checkout.php` 895/0, `testar_doacao.php` 70/0; telas conferidas em 390 px com a API simulada
  (sem rolagem lateral, sem erro de JavaScript). A versão do aceite muda sozinha (é o hash do `checkout.js`).
- **Publicado em 30/11/2026** (20h36 UTC), com o OK do Matheus, na ordem de `scripts/publicacao-quem-recebe-pix.txt`. Cache
  limpo; `conferir_publicacao.sh` "Tudo certo."; as três telas do ar abertas em 390 px com a caixa e a linha à vista.
- **Desvio no `email.php`**: o do ar não tinha a mudança do commit `b888a6e` (18/11, "Desliga o questionário de dias e
  horários"), que **nunca foi publicado inteiro**: `mcp_horarios_ativo()` não existe no `api/lib/horarios.php` do ar, e
  `api/horarios.php`, `api/lib/secretaria.php` e `api/painel.php` também diferem do Git. Publicar o `email.php` do Git
  derrubaria o e-mail de pagamento confirmado. Foi publicado o do ar com só esta mudança. **Resolvido no mesmo dia**: o
  `b888a6e` foi publicado inteiro às 20h46 UTC (seção abaixo) e o `email.php` do ar voltou a ser igual ao Git.

## Questionário de horários desligado no ar (publicado em 30/11/2026)

O commit `b888a6e` (18/11/2026, "Desliga o questionário de dias e horários do aluno") estava só pela metade no ar: o
`checkout.js` e as telas foram junto com o checkout reformulado de 24/11, mas a parte do servidor não. Publicada em
30/11/2026, às 20h46 UTC, com o OK do Matheus ("pode publicar o questionário desligado também"), na ordem de
`scripts/publicacao-horarios-desligado.txt` (`lib/horarios.php` primeiro).

- **Antes**: `api/lib/horarios.php`, `api/lib/secretaria.php`, `api/painel.php` e `api/horarios.php` do ar eram
  exatamente a versão de `b888a6e^`; o `email.php` era o do Git sem o interruptor. Agora os cinco são iguais ao Git.
- **O que mudou para o aluno**: o e-mail de pagamento sai sem o convite "Responda em 30 segundos", não há lembrete de
  horários (rotina nem botão da ficha) e o link antigo `horarios/?t=` mostra "Não é preciso responder mais nada aqui. A
  secretaria da Escola fala com você por e-mail sobre turma, data e horário." com o botão "Ver minha inscrição".
- **No portal da secretaria**: o contador "sem horários" some e a ficha diz que o questionário está desligado. As
  respostas antigas continuam em "Horários dos alunos".
- **Religar sem deploy**: `'HORARIOS_ATIVO' => true` no `api/config.php` do servidor.
- **Conferido**: os cinco no servidor iguais ao Git; cache limpo; `conferir_publicacao.sh` "Tudo certo." (que agora
  espera 410 em `api/horarios.php`); a tela `horarios/` do ar em 390 px com o recado, sem erro de JavaScript.

## Checkout reformulado para converter mais (publicado em 24/11/2026)

De cerca de 290 pessoas que chegaram ao checkout em 27/10 a 24/11/2026, 50 começaram a preencher, 33 enviaram e 24
pagaram; no celular, o primeiro campo ficava a mais de uma tela do topo e o aceite obrigatório era o erro mais comum. A
tela foi reorganizada (curso do link numa linha, topo mais baixo, erro junto do campo, aceite colado ao botão, cupom e
opcionais mais enxutos), sem mexer no servidor nem no pagamento: o primeiro campo foi de 1.013 px para 495 px e o botão
de 3.252 px para 2.507 px. No mesmo dia, o parcelamento no cartão em até 12x passou a valer também com cupom (código e
páginas publicados; **ligado em 25/11/2026 com `PARCELAS_MAX = 12` no servidor e a Unicopag em 1,89% ao mês**, depois de
duas tentativas em 24/11 desfeitas porque a conta cobrava 2,99% sobre o total). Diagnóstico, mudanças,
testes e listas de publicação: [docs/checkout-reformulacao-2026-11-24.md](docs/checkout-reformulacao-2026-11-24.md).

## Página de venda do curso Lei Lucas: `/escola-presencial/lei-lucas/` (publicada em 24/11/2026)

Pedido do Matheus: uma página única vendendo o curso Primeiros Socorros Lei Lucas pelo preço promocional de R$ 140,00,
num endereço próprio ("cruzvermelhariodejaneiro.org/escolapresencial/leilucas, algo assim"). Ficou em
`/escola-presencial/lei-lucas/`, com hífen como o resto do site; `/escolapresencial/leilucas` responde 301 para lá
(`site/.htaccess`), e `/escola-presencial/` sozinha leva à vitrine dos cursos.

- **Gerador**: `scripts/gerar_escola_presencial.py`. Nenhum dado novo: curso e preço de tabela vêm do `cursos.json`, a
  turma do `oferta.json` (09/12/2026, 9h às 17h), o preço e o prazo da promoção da linha do `PRO12` em
  `api/lib/cupons.php`, e título, promessa, resposta sobre a lei, fotos das aulas, modelo do certificado e "como a
  escola sustenta a filial" do `gerar_matricula_presencial.py`. A trava de vocabulário da matrícula
  (`PALAVRAS_PROIBIDAS`) vale aqui também, mais "vagas limitadas", "últimas vagas" e "certificado internacional".
- **O botão** leva ao checkout de sempre, com o cupom já aplicado:
  `/matricula-cursos-presenciais/checkout/?curso=primeiros-socorros-lei-lucas&via=lp-lei-lucas-<local>&cupom=PRO12`
  (as `utm_*`, `fbclid`, `gclid`, `gbraid` e `wbraid` da chegada seguem junto). Nada muda no checkout nem no banco.
- **Três estados**, em `<html data-oferta>`: `cupom` (preço da promoção), `tabela` (cupom esgotado ou vencido: R$ 249,00,
  botão sem cupom) e `encerrada` (inscrições da turma fechadas, ou a turma do `info.php` não é mais a da página: sem
  botão de compra, com "Ver as próximas turmas"). O relógio do navegador decide antes da primeira pintura e o
  `info.php` corrige; "restam N cupons" é o número do servidor e não aparece sem resposta. Se o valor do cupom mudar no
  `cupons.php` sem a página ser regerada, os preços da tela seguem o `info.php`.
- **Atenção, cupons**: em 24/11/2026 restava 1 dos 14 cupons `PRO12`, e o limite subiu para **24** no mesmo dia (pedido
  do Matheus; `cupons.php` publicado, `info.php` conferido: restam 11). Com o cupom esgotado a página passa sozinha ao
  preço de tabela. Para vender mais vagas a R$ 140,00, aumentar de novo o `'limite'` do `PRO12` e publicar o `cupons.php`.
- **Depoimentos** (24/11/2026, pedido do Matheus): a seção "O que dizem os alunos" traz quatro comentários que a Escola
  já publica em `escola.cursoscruzvermelha.org/#depoimentos` (pesquisa de satisfação ao fim de cada turma), copiados
  palavra por palavra, com o nome abreviado, o curso e a nota: um de quem fez a Lei Lucas, em destaque, e três de
  Primeiros Socorros Básico, cada um com o nome do curso que a pessoa fez. Nada foi inventado, resumido nem trocado de
  curso (lista `DEPOIMENTOS` no gerador; com menos de 2, a seção some). **Antes de publicar**, confirmar com a Escola que
  a autorização dada na pesquisa cobre este site (regra D8 da matrícula: depoimento só com autorização registrada).
- **Depoimentos em vídeo** (24/11/2026, pedido do Matheus: "acrescente um vídeo de depoimento... busque e coloque"):
  no alto da seção de depoimentos, "Alunas contam como foi", com três vídeos curtos (Luciana, Ana Cláudia e Luciene,
  19 a 23 s, 4:5), gravados pela filial na sede e já legendados para o carrossel do Instagram. Vieram da conta de
  anúncios da Meta e foram recodificados sem as faixas laterais (cerca de 1,5 MB cada; origem e comando em
  `docs/criativos/pagina-lei-lucas/LEIAME.md`). O vídeo só é baixado quando a pessoa toca (`preload="none"`, só a capa
  antes), um toca por vez e cada um tem a legenda em texto (`.vtt`) para leitor de tela. Medição: `depoimento_video`
  (`video`, `acao` = inicio ou fim). Lista `VIDEOS` no gerador; vazia, o bloco some. A autorização de imagem das três
  alunas fica com a filial. **Publicado em 24/11/2026**: vídeos, capas, legendas, o `.htaccess` da pasta (`.vtt` como
  `text/vtt`) e a página; cache limpo. No ar: página idêntica ao Git em `d4bb1ba`, os três `.mp4` idênticos, servidos
  como `video/mp4` com pedido parcial (206); num Chromium em 390 px os três tocam (576 x 720), um por vez, sem erro.
  Lighthouse com os vídeos: acessibilidade 100, boas práticas 100, desempenho 84, salto de layout 0,004.
- **Avaliação de 24/11/2026** (Lighthouse 12, celular, página servida daqui com o resto vindo do ar, 5 rodadas):
  desempenho 84 a 92 (LCP 1,4 a 1,9 s; o que pesa é o gtag, de terceiros, como no resto do site), acessibilidade 100,
  boas práticas 100, SEO 69 só pelo `noindex`, que é de propósito. O salto de layout caiu de 0,06 para 0,004: a etiqueta
  do topo passou a ter duas linhas fixas no celular, "Começa em N dias" nasce antes da primeira pintura e o selo do cupom
  reserva a altura. A barra fixa do celular passou a aparecer sempre que o botão do cartão está fora da tela (ele fica
  abaixo da primeira tela), menos com o aviso de cookies aberto. O que falta é dado, não código: mais depoimentos de quem
  fez a Lei Lucas, quem dá a aula, o que levar e como é o almoço num dia de 8 horas.
- **Fora da busca**: `noindex, follow` e fora dos sitemaps, como a `/bio/` (é página de campanha; a vitrine que o Google
  conhece continua sendo a matrícula). Para indexar: `INDEXAR = True` no gerador e incluir no sitemap.
- **Medição** (GA4 e Pixel, com o aviso de cookies da home): `view_item`/`ViewContent` ao abrir (com o repasse à API de
  Conversões), `select_item` e `click_enroll` nos botões, com `item_list_name` "Página Lei Lucas", `oferta` (o estado) e
  `coupon` no item; detalhes em `docs/rastreamento.md`. Grupo de conteúdo do GA4: `escola`.
- **Imagem de compartilhamento**: `og-lei-lucas.jpg` (1200x630, sem data e sem preço), fonte em
  `docs/criativos/pagina-lei-lucas/`.
- **Conferido em 24/11/2026**, num Chromium com a página servida daqui e o resto vindo do ar: 390, 768 e 1280 px sem
  rolagem lateral e sem erro de JavaScript; os três estados com o `info.php` simulado (cupom valendo, esgotado e turma
  fechada); barra fixa do celular, chat e eventos; sem JavaScript a página mostra a promoção sem o número de cupons; todos os
  links e imagens respondem 200; JSON-LD válido (`validar_jsonld.py`); o link do botão abre o checkout real com
  "Cupom PRO12 aplicado: R$ 140,00 com tudo incluso". **Não testado:** as três regras novas do `.htaccess` (não há
  Apache/LiteSpeed aqui) e um pagamento de verdade vindo da página.
- **Republicado em 24/11/2026 com os dois conjuntos de dados da Meta** ("sim, pode republicar com os dois pixels"): a
  primeira publicação tinha ido só com o primeiro; o segundo (`1580762603752102`, o da conta de anúncios) entrou no
  repositório depois. Só o `index.html` da página, cache limpo, página no ar idêntica ao Git em `d129786`, e
  `scripts/conferir_pixel.js` no ar: 19 de 19, com cada evento nos dois conjuntos. Conferência completa da medição em
  `docs/rastreamento.md`.
- **Publicado em 24/11/2026**, com a autorização do Matheus ("publique a página, você tem autorização"), na ordem de
  `scripts/publicacao-escola-presencial.txt`: imagem, página e, por último, o `.htaccess` da raiz. Antes, cópia do que
  estava no ar: os dois arquivos da página eram novos e o `.htaccess` do servidor era igual ao do Git em `ebf1995`, só
  com fim de linha CRLF (o publicado agora vai com LF). Cache limpo pela API da hospedagem. Conferido no ar: `index.html`
  idêntico ao do Git em `a7c644d`; a imagem responde 200 em 1200x630 (a hospedagem a recomprime: 84 KB no ar, 86 KB
  aqui); home, matrícula, `/doe/`, `/noticias/` e `info.php` continuam em 200 e o 404 próprio continua;
  `/escolapresencial/leilucas` (com ou sem barra, com ou sem hífen em cada parte) responde 301 para o endereço oficial
  levando a query junto, e `/escola-presencial/` responde 302 para a matrícula. Num Chromium em 390 px, pelo endereço
  sem hífen: estado `cupom`, "restam 2 cupons", 4 depoimentos, sem erro de JavaScript, sem imagem quebrada e sem rolagem
  lateral; o botão abriu o checkout com "Cupom PRO12 aplicado: R$ 140,00 com tudo incluso". Nenhum pagamento foi feito.
  Os depoimentos foram ao ar por decisão do responsável; a confirmação com a Escola (regra D8) continua valendo.
  Desfazer: apagar os dois arquivos da página e republicar o `.htaccess` de `ebf1995` (passos na lista de publicação).
- **Quando a turma ou o cupom mudarem** (`oferta.json`, `cupons.php`): rodar o gerador e publicar o `index.html`. Sem
  turma aberta ou com o cupom vencido, o gerador se recusa a gravar.

## Convite para apoiar no alto dos guias (publicado em 19/11/2026)

Aprovado pelo responsável em 19/11/2026, junto com a volta dos anúncios dos guias: em 30 dias, das 595 visitas que entraram por guia ou
notícia (439 de anúncio), só 2 abriram a página de doar e 1 o cadastro de voluntário, porque o único convite ficava no
fim, de 8 a 27 telas abaixo no celular. Nos 16 guias de saúde e emergência (lista `CONVITE_APOIO` em
`scripts/gerar_institucional.py`), o convite agora aparece também:

- numa linha leve logo depois do índice: "Guia gratuito da Cruz Vermelha Brasileira Rio de Janeiro. Quer apoiar este
  trabalho? Doe a partir de R$ 5.";
- num bloco curto depois da seção do PDF (`#baixar`), "Este guia é gratuito", com "Doe agora" e "Seja voluntário no
  Rio" (o voluntariado é presencial, só para quem mora na cidade do Rio e tem 18 anos ou mais: a nota diz isso).

O bloco "Ajude a Cruz Vermelha" do fim continua igual. Ficam de fora `/onde-buscar-ajuda/` (suicídio e violência), os
guias da escola (cursos e bombeiro civil) e as páginas institucionais. Medição (`apoio_doar`, `apoio_voluntario`) e
repasse da origem do anúncio para `/doe/` e para o cadastro em `docs/rastreamento.md`. Estilo e script vão dentro de
cada página (só nas 16). Lista de publicação: `scripts/publicacao-convite-apoio.txt`.

## Um evento só para os pedidos de material (publicado em 21/11/2026)

Para o Google Ads contar como resultado quem pede um guia, cada evento do GA4 tem de ser importado, um a um, na tela
do Google Ads, e o GA4 aceita 30 eventos principais. Em vez de um por guia, as 20 páginas com a caixa de material por
e-mail (`inst-material`, em `scripts/gerar_institucional.py`) passam a mandar, junto com o evento próprio
(`mochila_pedir`, `quandoligar_pedir`…), o evento comum `material_pedido` (origem = `pagina`, tipo = o material). Nada
muda na tela nem no pedido à Redação: é uma linha no script da caixa. No Google Ads importam-se só `material_pedido` e
`kit_baixar`. Publicado em 21/11/2026, com a autorização do responsável. Detalhes em
`docs/rastreamento.md`. Lista de publicação: `scripts/publicacao-material-pedido.txt`.

Publicado em 19/11/2026, às 14h57 (horário de Brasília), a partir de `3ef19af`, pela lista acima, por pedido do
responsável ("sim, pode religar os guias e publicar no site"). Antes do envio, a cópia do ar das 16 páginas era igual,
byte a byte, ao Git em `2b4f74a`. Depois: cache limpo pela API da hospedagem e as 16 páginas conferidas por HTTP, iguais
ao repositório; `/onde-buscar-ajuda/`, `/quem-somos/` e `/voluntariado/` sem o convite. Num celular simulado (390 px), no
ar: a linha fica a 1,3 tela e o bloco a 4,6 telas no guia do kit de emergência (o convite antigo ficava a 27), sem
rolagem horizontal nem erro de página, e o toque em "Doe agora" numa visita com `utm_*` abriu `/doe/` com `de` e os
`utm_*`. Não testado: doação de verdade, chegada dos eventos ao Analytics, iPhone real. Junto, na conta de anúncios:
grupos "Kit de emergência" e "Mochila de emergência" religados e orçamento da campanha de US$ 10 para US$ 150 por dia.
Desfazer: `scripts/desfazer_publicacao.sh 2b4f74a scripts/publicacao-convite-apoio.txt` e limpar o cache.

## Quatro guias gratuitos com pedido de e-mail (11/11/2026, NÃO publicado)

Pedido do Matheus: mais materiais em PDF para as matérias capturarem e-mail. No padrão de
`docs/padrao-guias-gratuitos.md` (página, PDF de 2 folhas + fontes, entrega pela Redação, dois eventos no GA4):

| Página | PDF | Caixa nas matérias de |
| --- | --- | --- |
| `/mochila-de-emergencia/` (já no ar; ganha a seção `#baixar`) | lista para marcar | sirene da Defesa Civil e sinais de deslizamento |
| `/quando-ligar-192/` | cartaz: o que dizer ao 192, teste SAMU, sinais de infarto, engasgo | AVC, infarto, engasgo (adulto e bebê) e desmaio |
| `/verao-seguro/` | calor forte, sinais de alerta no corpo e praia | onda de calor, insolação, afogamento e helicóptero na praia |
| `/plano-familiar-de-emergencia/` | ficha para a família preencher | plano familiar, alertas da Defesa Civil e estágios da cidade |

Materiais e caixas em `lib/newsletter/materiais.ts` e `lib/site/caixa-de-material.ts`, na Redação (PR do mesmo branch):
de 18 para 27 matérias com caixa. Ordem de publicação e pendências de revisão em `scripts/publicacao-guias-novembro.txt`.

## Terceira leva de guias gratuitos (12/11/2026, NÃO publicado)

Três guias para as matérias que ainda não tinham caixa e cinco tirados das buscas mais fortes do Google no Brasil
(Planejador de palavras-chave, média de 12 meses):

| Página | PDF | Caixa nas matérias |
| --- | --- | --- |
| `/guia-do-bombeiro-civil/` | guia do bombeiro civil no Rio de Janeiro | as 6 matérias de bombeiro civil, brigada e Lei Kiss |
| `/guia-dos-cursos/` | quadro dos cursos presenciais e para quem é cada um | as 8 matérias de curso (nas que são advertorial a caixa não aparece) |
| `/onde-buscar-ajuda/` | cartaz de telefones e serviços gratuitos no Rio | Setembro Amarelo, CAPS, DEAM Digital e Alcoólicos Anônimos |
| `/rcp-e-manobra-de-heimlich/` | cartaz da massagem cardíaca e do desengasgo | nenhuma (pedido só na página; buscas "manobra de heimlich", 33 mil/mês, e "rcp", 27 mil) |
| `/intoxicacao-alimentar/` | cozinha segura, o que fazer e sinais de alerta | nenhuma (busca "intoxicação alimentar", 60 mil/mês, 165 mil em dezembro) |
| `/febre-em-crianca/` | o que fazer, sinais de alerta e ficha da febre | nenhuma (busca "febre em criança", 22 mil/mês) |
| `/pressao-alta-e-pressao-baixa/` | como medir, o que fazer e diário da pressão | nenhuma (buscas "pressão baixa o que fazer", 18 mil/mês, e "pressão alta o que fazer", 10 mil) |
| `/queimaduras/` | cartaz do que fazer e do que não fazer | nenhuma (buscas "queimadura de segundo grau", 4 mil/mês, e "queimadura de sol", 27 mil em dezembro) |

Na Redação: 76 matérias na lista de caixas de material. Ordem de publicação e pendências em
`scripts/publicacao-guias-novembro-3.txt`.

## Segunda leva de guias gratuitos (12/11/2026, NÃO publicado)

Mesmo pedido e mesmo padrão da leva de 11/11:

| Página | PDF | Caixa nas matérias de |
| --- | --- | --- |
| `/cuidador-de-idosos/` | rotina do dia, ficha dos remédios e sinais de alerta | banho no leito, Alzheimer, lesão por pressão, caderneta da pessoa idosa e sobrecarga do cuidador |
| `/acidentes-em-casa/` | cartaz: picada de cobra, de escorpião e choque elétrico | as três matérias desses assuntos |
| `/cartaz-da-cruz-vermelha/` | os 7 princípios, os emblemas, o Movimento e a linha do tempo | 19 matérias de história, Movimento, direito humanitário e emblemas |
| `/checklist-dengue/` | a vistoria semanal da casa, sintomas e sinais de alarme | prevenção da dengue |

Na Redação, o kit Lei Lucas para escolas ganha caixa em três matérias de Lei Lucas: 58 matérias com caixa de material.
Ordem de publicação e pendências em `scripts/publicacao-guias-novembro-2.txt`.

## Páginas para instituições: escolas, órgãos públicos e empresas (publicadas em 11/11/2026)

Pedido do Matheus: alcançar escolas, empresas e governo pelo Ad Grants. Três páginas novas, geradas por
`scripts/gerar_institucional.py` a partir de `site/institucional.json` (trilha Início › Página):

| Página | Para quem | O que oferece | Busca que mira |
| --- | --- | --- | --- |
| `/lei-lucas-para-escolas/` | diretores e coordenadores de escolas e creches | o que a Lei 13.722/2018 pede, passo a passo, **kit em PDF** (checklist, ficha dos capacitados, cartaz) e o pedido de turma fechada do curso Lei Lucas | "lei lucas" (~18 mil/mês no Brasil) |
| `/plano-de-contingencia/` | Defesa Civil municipal, secretarias, escolas e comunidades | o que o plano precisa ter, **roteiro em PDF** (perguntas e ficha de quem faz o quê) e o convite para propor parceria | "plano de contingência defesa civil" (~260/mês) |
| `/empresas-e-orgaos-publicos/` | RH, segurança do trabalho, gestores públicos | turmas fechadas (as Turmas sob demanda de 04/10), parcerias pelo chat e os materiais gratuitos | porta de entrada dos dois materiais |

- **Os PDFs só aparecem depois do e-mail**, como o Manual de Identidade: materiais `lei-lucas-escolas` e
  `plano-de-contingencia` em `lib/newsletter/materiais.ts`, na Redação (PR do mesmo branch). Gerados por
  `scripts/gerar_guia_pdf.py`, no padrão dos guias (`guias/<slug>.json`), que também grava a capa de cada um.
- **Nada de serviço novo.** As turmas fechadas são as de sempre (15 a 30, mesmo valor por pessoa, na sede) e as parcerias
  vão pelo chat, assunto "Doações, Campanha do Agasalho e parcerias". A venda aparece só no fim, dizendo quem vende
  (a escola, O-CVB Filial Rio de Janeiro Ensino Ltda), como pede o Ad Grants.
- **Medição** em `docs/rastreamento.md`: `leilucas_pedir`, `contingencia_pedir`, os `_baixar`, `b2b_turma` e `b2b_contato`.
- **Antes de publicar**, reconferir no Planalto os fatos das leis (o proxy deste ambiente não abriu planalto.gov.br) e,
  com a filial, a situação do CNPJ (constava INAPTO na revisão de 19/10/2026), que pesa em qualquer parceria com órgão
  público. Ordem e lista em `scripts/publicacao-instituicoes.txt`.

## Voluntariado: novas entradas em janeiro de 2027 (18/10/2026)

Pedido do Matheus: avisar que só haverá novas entradas em janeiro e que o contato é só nessa época, para ninguém
ficar esperando resposta antes. O texto é um só, em `MCP_VOL_PROXIMAS_ENTRADAS` (api/lib/voluntarios.php) e
`PROXIMAS_ENTRADAS` (scripts/gerar_voluntariado_cadastro.py): "janeiro de 2027". Onde mudou:

- `/voluntariado/cadastro/`: aviso no topo, etapa "Ficha de entrevista", tela de sucesso e a frase de prazo do
  `cadastro.js` (a API devolve `prazo` = "janeiro de 2027");
- `/voluntariado/`: aviso no início da primeira seção, etapa 2 do passo a passo e uma pergunta nova na FAQ da página
  (`site/institucional.json`, regerada só esta página);
- e-mail de confirmação ao voluntário (passo 1 e pré-cabeçalho), aviso à equipe, mensagem de ficha repetida e o
  painel de voluntários;
- home (card 2 e linha da idade mínima), resposta da FAQ "Como ser voluntário" e o `chat.js` (respostas sincronizadas
  com a FAQ; `chat_widget.py` atualizou o hash nas páginas manuais). `scripts/testar_voluntarios.php` confere o texto.
- Publicado e conferido no ar. `doacao.html` ficou de fora: a do ar é uma versão antiga da página de doação, que
  está fora do ar de propósito.
- **Em janeiro**: trocar o texto nas duas constantes (ou tirar o aviso) e republicar as mesmas páginas.

## Bazar solidário: página `/bazar/` (11/11/2026)

Pedido do Matheus: uma página para arrecadar roupas e itens domésticos em bom estado para o bazar.

- **Página nova `/bazar/`** (`site/institucional.json`, slug `bazar`, gerada por `gerar_institucional.py bazar`; trilha
  Início › Bazar solidário): onde e quando entregar, o que recebemos, o que não recebemos, como preparar a doação, para
  onde vai e perguntas. Sem fontes oficiais: o gerador deixa de fora a caixa "Fontes oficiais" quando a lista está vazia.
  Entrou na lista do `gerar_sitemaps.py` e a Campanha do Agasalho passou a poder aparecer em "Veja também".
- **Não publicada.** Local e horário de entrega são os da sede já publicados para donativos (segunda a sexta, 10h às
  17h); a lista de itens, o destino (venda a preços acessíveis, renda para a filial) e a falta de datas do bazar estão
  em `notas_internas` da página, para a coordenação confirmar antes.
- **Home**: terceiro card em "Campanhas ativas" (`site/index.html`), com o ícone `hand-holding-heart` no lugar da foto
  (o sprite da home ganhou o símbolo, por `scripts/icones.py`). Trocar por foto quando houver uma do bazar.
- **Registro de doações e aviso por WhatsApp** ([docs/bazar.md](docs/bazar.md)): a seção "Avise o que você vai doar" manda
  para `api/bazar.php`, que grava em `mcp_bazar_doacoes`, manda e-mail à equipe e avisa a responsável do bazar pelo
  WhatsApp (Kapso, modelo `bazar_doacao_nova`). O aviso **só sai com o modelo aprovado na Meta** e conferido; até lá
  fica pendente (48 h) e a rodada do `lembretes.php` tenta de novo. O modelo foi enviado à Meta em 11/11/2026 e estava
  em análise. O celular de destino fica só no servidor (`WHATSAPP_BAZAR_AVISO`). Teste:
  `scripts/testar_bazar_integracao.php` (64 verificações).
- Conferida em 390 px (sem rolagem lateral, botão de 59 px de altura). Publicação: `scripts/publicacao-bazar.txt`.

## CBFI de 28/11/2026 e volta automática para janeiro (27/10/2026)

Pedido do Matheus: uma página para ser "o link do CBFI" na divulgação, a turma de **28/11/2026** aberta a quem se
cadastrar agora e, depois dela, as comunicações de volta para "novas entradas em janeiro de 2027", sem publicar de novo.

- **Página nova `/cbfi/`** (`site/institucional.json`, slug `cbfi`, gerada por `gerar_institucional.py`; trilha
  Início › Voluntariado › CBFI): próxima turma (quando, onde, custo, para quem), botão para o cadastro, o que é o CBFI,
  como participar e perguntas. O horário não é publicado: vai por e-mail para quem for chamado. Entrou na lista do
  `gerar_sitemaps.py`.
- **Onde a data aparece**: aviso e etapas de `/voluntariado/cadastro/`, aviso, passo a passo e FAQ de `/voluntariado/`,
  passo do CBFI em `/cursos-gratuitos/`, cards e linha do voluntariado na home, FAQ "Como ser voluntário" (home e chat,
  campos `resposta_cbfi`/`links_cbfi` de `site/faq-home.json`), FAQ e um botão "CBFI" na `/bio/`, e-mail de confirmação,
  aviso à equipe, frase da tela de sucesso (campo `aviso` da API) e mensagem de ficha repetida.
- **A troca**: as páginas levam os dois textos (`<span data-cbfi="ate">` e `<span data-cbfi="depois" hidden>`) e um
  script que, a partir de 29/11 pela data de Brasília, esconde o da turma; sem JavaScript fica o da turma. O chat
  escolhe a resposta pela data (`rc`/`ate` em `chat.js`) e a API, por `mcp_vol_cbfi_aberto()`. Fonte única nas páginas:
  `scripts/cbfi.py`; na API: `MCP_VOL_CBFI_DATA`. `scripts/testar_voluntarios.php` confere os dois lados da data.
- **Depois de 28/11** (opcional, para limpar o HTML): rodar de novo `gerar_voluntariado_cadastro.py`,
  `gerar_institucional.py cbfi voluntariado cursos-gratuitos`, `gerar_bio.py`, `gerar_faq_home.py`, `chat_widget.py` e
  republicar; com a data passada eles gravam só o texto de janeiro. **Outra turma**: trocar a data em `scripts/cbfi.py` e
  em `MCP_VOL_CBFI_DATA`, os textos com "28/11" em `institucional.json`, `faq-home.json`, `site/index.html` e
  `gerar_bio.py`, e gerar de novo.
- **Contato pelo WhatsApp** (Matheus, 27/10/2026): a equipe do voluntariado chama os cadastrados pelo WhatsApp, no
  telefone da ficha, e não por e-mail. Vale para os textos da turma e para os de janeiro; o e-mail de confirmação
  continua saindo (é ele que leva o protocolo) e mostra o telefone informado. O campo de telefone do cadastro pede, de
  preferência, um celular com WhatsApp. A página de cadastro e os e-mails seguem sem o número e sem link de WhatsApp (o
  gerador e `testar_voluntarios.php` conferem).
- Home: idade mínima corrigida para 18 anos e fim da frase sobre menores no card do termo de adesão.
- Publicação: `scripts/publicacao-cbfi.txt`.

## Atendimento inteligente do chat (10/11/2026, NÃO publicado)

O chat "Fale com a gente" passa a responder primeiro: a pessoa escreve ou dita o que procura, o site responde na hora
com o que já está publicado (FAQ da home e catálogo de cursos), registra a pergunta e só abre chamado por e-mail quando
a resposta não resolve ou o caso precisa de gente. O chamado chega com a categoria, os dados próprios daquele tipo de
pedido (empresa e quantas pessoas, situação do pagamento, curso feito...) e a conversa. Tudo em
[docs/atendimento.md](docs/atendimento.md): a pesquisa de mercado, a decisão, o custo, a pendência de privacidade e a
publicação.

- **Responde** por IA (Claude, pela API da Anthropic, só com a base publicada) quando há chave em `api/config-ia.php`;
  sem chave, com erro ou demora, por busca por palavras. Se o `api/atendimento.php` cair, o chat volta ao roteiro de botões.
- **Registra** cada pergunta em `mcp_buscas`, sem identificar quem perguntou, com o desfecho (resolveu, não resolveu,
  virou chamado). O portal da secretaria ganhou "O que procuram" (`painel.php?v=procuras`): perguntas sem resposta,
  respostas mais usadas, assuntos e planilha. É a pauta da FAQ: resposta escrita na `site/faq-home.json` passa a valer no chat.
- **Voz** como opção: microfone para ditar e "Ouvir" em cada resposta, com o que o aparelho já tem.
- Testes: `php scripts/testar_atendimento.php` e `scripts/testar_atendimento_integracao.php` (banco local).
- Publicar: `scripts/publicacao-atendimento.txt`.

## Voluntariado: cadastro sem domingo (10/11/2026)

Pedido do Matheus: tirar o domingo dos dias em que a pessoa pode atuar. A opção saiu de `/voluntariado/cadastro/`
(`DIAS` em `gerar_voluntariado_cadastro.py`). A API guarda `dom` em `MCP_VOL_DIAS` só para mostrar as fichas antigas
(portal, PDF, CSV, Redação); ficha nova que chegue com domingo (página em cache) entra sem ele. Publicação:
`site/matricula-cursos-presenciais/api/lib/voluntarios.php` e `site/voluntariado/cadastro/index.html`.

## Coordenação: fichas de fora do Rio numa aba própria (10/11/2026)

Pedido do Matheus, para a coordenadora desqualificar mais fácil quem mora fora da capital. No link dela
(`api/coordenacao.php`):

- **Aba "De fora do Rio"** (`?ver=fora`): as fichas que esperam decisão e são de fora da cidade do Rio
  (`mcp_voluntario_fora_da_capital`, a mesma regra do cadastro e do e-mail à equipe). Elas saem de "Para decidir".
- **Selo "Mora fora do Rio"** no cartão e em "Onde mora", na ficha.
- **Recusar**: motivo novo "Mora fora da cidade do Rio", que já vem marcado nessas fichas, com a mensagem pronta
  (presencial, 24 idas à sede em 6 meses, procurar a Cruz Vermelha da sua cidade). Depois de decidir, a "próxima ficha"
  fica no mesmo grupo.
- O tutorial ("Como usar") e os áudios gravados ainda falam em três abas e quatro motivos: falta regravar
  (`scripts/gerar_audios_coordenacao.sh`).
- Teste: `scripts/testar_coordenacao_integracao.php` (MariaDB local). Publicação: só `api/coordenacao.php`.

## Voluntariado: só para quem mora na cidade do Rio (09/11/2026)

Pedido da coordenação do voluntariado, depois de uma ficha de Cachoeiras de Macacu: o voluntariado é presencial, na sede,
no Centro do Rio, e só para quem mora na capital; quem mora em outro município procura a Cruz Vermelha de lá. E a data
de 28/11 não é para aparecer em lugar nenhum.

- **Aviso**: no topo de `/voluntariado/cadastro/` (`SO_CAPITAL` em `gerar_voluntariado_cadastro.py`) e na dica do campo
  Cidade; no início de `/voluntariado/` e numa pergunta nova da FAQ dela; em "Para quem" e na FAQ de `/cbfi/`
  (`site/institucional.json`).
- **Presença** (Matheus, no mesmo dia): os avisos dizem que é preciso ir 24 vezes à sede em 6 meses. Não barrar: só avisar.
- **Cidade de fora**: o `cadastro.js` mostra um aviso logo abaixo do campo quando a cidade não é "Rio de Janeiro" ou o
  estado não é RJ (`foraDaCapital`). **A ficha não é barrada**; o e-mail à equipe destaca "Mora fora da cidade do Rio de
  Janeiro" (`mcp_voluntario_fora_da_capital`, a mesma regra).
- **Data de 28/11**: saiu do e-mail à equipe e do painel de fichas, os dois lugares onde ainda aparecia (as páginas e o
  e-mail ao voluntário já não a traziam desde 04/11). `MCP_VOL_CBFI_DATA` continua só para decidir a volta a janeiro.
- Home, `/bio/` e chat não mudaram. Publicação: `scripts/publicacao-voluntariado-capital.txt`.

## Voluntariado: selfie obrigatória no cadastro (27/10/2026)

Pedido do Matheus: pedir ao voluntário uma selfie, só para a equipe reconhecê-lo na entrevista e no CBFI (nasceu
opcional e passou a ser obrigatória no mesmo dia). Campo obrigatório em `/voluntariado/cadastro/`; a foto é reduzida (800 px), regravada sem metadados (sai a
localização do celular), guardada em `mcp_voluntarios_selfies` e vista só na ficha do portal, que tem o botão "Apagar a
selfie"; some com a ficha no expurgo de 12 meses. Política de Privacidade (PT/EN/ES) com a selfie, revisão 27/10/2026, e
a ficha passa a gravar a revisão da própria política. Detalhes em [docs/voluntariado.md](docs/voluntariado.md), "Selfie
opcional". A tabela nasce sozinha na primeira requisição depois de publicar o `db.php` (`MCP_DB_VERSAO` nova).
Publicação: `scripts/publicacao-selfie.txt`.

No mesmo dia, a confirmação (tela e e-mail) passou a dizer que a coordenadora do voluntariado chama pelo WhatsApp para
explicar como será a entrevista (sem citar a sede) e que o cadastro ainda não é a aprovação: quem for aprovado recebe um
código de aprovação da coordenação. Ver "Contato e aprovação" em [docs/voluntariado.md](docs/voluntariado.md).

## Voluntariado: código de aprovação em QR code (27/10/2026)

O portal gera o código de aprovação ao aceitar a ficha (ou pelo botão, nas já aceitas) e mostra o QR code, com envio
pelo WhatsApp, download do QR e cancelamento. O QR abre `cruzvermelhariodejaneiro.org/conferir/?c=<código>`, a mesma
conferência das declarações do ponto, que mostra "Aprovação no voluntariado" com nome, CPF mascarado, data e se vale.
Tabela nova `mcp_voluntarios_aprovacoes` (criada sozinha, `MCP_DB_VERSAO` nova). Detalhes em
[docs/voluntariado.md](docs/voluntariado.md), "Código de aprovação em QR code". Publicação: `scripts/publicacao-aprovacao.txt`.

## Portal da transparência com visual novo (17/10/2026)

Pedido do Matheus: deixar `/transparencia/` mais bonita, a partir dos melhores portais do mercado. Três agentes
pesquisaram (ONGs brasileiras: Todos pela Educação, ChildFund, MSF Brasil; Cruz Vermelha e ONGs internacionais:
Cruz Roja Española, charity: water, Wikimedia, Oxfam; UX: NN/g, GOV.UK, USWDS). Modelo escolhido, híbrido:

- estrutura em 4 grupos (Cruz Roja Española): Institucional e jurídico, Governança, Prestação de contas, Atividades,
  cobrindo as 10 categorias; navegação lateral fixa no computador e em botões no celular;
- topo com compromisso, 4 números (documentos, seções com documento, dias seguidos de selo lidos ao vivo de
  `/verificar/lotes/indice.json`, última publicação) e faixa com as provas da trilha (charity: water);
- destaque do documento mais recente; documentos em lista com "Baixar PDF (tamanho)", "Verificar autenticidade",
  SHA-256 encurtado com botão de copiar e dados completos recolhidos (NN/g, GOV.UK);
- categorias vazias sempre ditas, com link para o pedido de documentos; parcerias (Lei 13.019, art. 11) sempre
  visíveis ("nenhuma parceria em vigor"); "Como conferir" em 3 passos; cartões "Quem publica" e "Precisa de mais?".

O gerador é da Redação: PR matheusmacedo-create/redacao-cruzvermelhariodejaneiro#307 (mesclado; tsc, eslint,
build e CI verdes). A página no ar foi regerada com esse código e os dados do banco (aviso de cookies e chat
recolocados como a Redação faz) e publicada; conferida no Chromium em 1280 e 390 px. A página de canais oficiais
não mudou.

## Ata notarial: versão pública tarjada no portal (17/10/2026)

O PDF da escritura pública de ata notarial de 02/02/2026 no portal `/transparencia/` expunha CPF, CNH, filiação,
nascimento, endereço e e-mail pessoal do presidente, os CPFs dos dirigentes, as assinaturas e o código do
e-notariado. A pedido do Matheus, foi trocado por uma versão pública:

- **Tarja**: cada página virou imagem (300 dpi), recebeu 46 tarjas (camada de texto, OCR dos CPFs nas páginas
  digitalizadas e regiões das assinaturas conferidas à mão) e entrou num PDF só de imagens (200 dpi, 8 páginas com
  capa explicativa e faixa "VERSÃO PÚBLICA" em todas). OCR no PDF final: nenhum CPF, CNH, e-mail, endereço ou código
  do e-notariado. SHA-256 `a3669180c1d6…`. O script e o original ficaram fora do repositório (têm os dados) e
  foram apagados do ambiente de trabalho.
- **Publicação pelo caminho da Redação** (mesmas funções do banco, em nome da conta do Matheus):
  `transparencia_salvar_documento` (documento novo "Escritura pública de ata notarial (versão pública)"), PDF no
  Storage `transparencia` (política temporária só para aquele caminho), `transparencia_registrar_versao`, PDF em
  `/transparencia/arquivos/…-a3669180c1d6.pdf`, `transparencia_publicar_versao` (código da trilha
  `5KD6P26P1RCAA797MF65H3VJ5M`, vigente), `transparencia_retirar_documento` no antigo, com motivo (o código antigo
  responde "retirado"), PDF antigo apagado do site (404) e `transparencia_marcar_removidos`. A página foi regerada
  com `paginaDaTransparencia` da Redação; o diff contra a página no ar mostrou só as mudanças esperadas (data, bloco da
  ata e o parágrafo com os links do PR #305).
- **Pendência**: a política temporária `tmp_envio_ata_versao_publica` em `storage.objects` está neutralizada
  (`with check (false)`, não permite nada), mas o `drop policy` trava no gatilho `sql_drop` do Supabase pelo MCP.
  Apagar pelo SQL Editor do Supabase: `drop policy tmp_envio_ata_versao_publica on storage.objects;`.

## Como funciona a nossa gestão (`/gestao/`, 17/10/2026)

Página que explica, com diagrama, gráfico e uma demonstração, como a filial registra os documentos oficiais
e o papel da criptografia e da IA. `scripts/gerar_gestao.py` grava `site/gestao/index.html`.

- **Seções**: o caminho de um documento (5 passos); demonstração da impressão digital (SHA-256 calculado no
  navegador com `crypto.subtle`, o texto não sai do aparelho e não gera evento); os três selos de cada dia
  (RFC 3161/FreeTSA, Bitcoin/OpenTimestamps, Ed25519); a corrente ao vivo; o que já funciona; onde entra a IA
  (ajuda a construir e manter, não decide, não aprova, não assina, não é a base da confiança); o que prova e o que
  não prova.
- **A corrente ao vivo** lê `/verificar/lotes/indice.json` no navegador e desenha os três últimos lotes (cada um
  apontando para o resumo do anterior), a grade de todos os dias (verde com ícone = selado; tracejado = hoje;
  borda vermelha = dia sem lote) com dica ao passar o mouse e uma tabela equivalente. O gerador embute a cópia do
  índice do dia da geração, usada se a leitura falhar. Conferido em 17/10: nos 23 manifestos, `anterior` é o
  `compromisso` do dia anterior, e todos têm `.sig`, `.tsr` e `.ots` publicados.
- GA4 (grupo `institucional`), Pixel com o aviso de cookies e o chat, como as páginas comuns.
- Link na home (linha de links da seção de transparência) e no `gerar_sitemaps.py`.
- Regerar quando mudarem o cabeçalho, o rodapé ou o CSS da home (o gráfico se atualiza sozinho).
- O portal `/transparencia/` (Redação) ganha os links para esta página e para o pedido de documentos no PR
  matheusmacedo-create/redacao-cruzvermelhariodejaneiro#305; aparece no site quando o portal for regravado.

## Pedido de documentos (`/pedido-de-documentos/`, 17/10/2026)

Canal para pedir a íntegra de um documento da filial (ou um que não está publicado). Regras do Matheus:
tudo por e-mail, quem pede comprova quem é e diz para que quer, e a página avisa quem pode receber o quê.

- **Página**: `scripts/gerar_pedido_documentos.py` grava `site/pedido-de-documentos/index.html`. Antes de pedir
  (portal da transparência e certidão no cartório), tabela "quem pede / o que comprovar / o que pode receber",
  formulário com upload (até 4 arquivos PDF/JPG/PNG, 8 MB cada, 16 MB somados) e como os documentos são tratados.
  Sem GA4, Pixel, Google Fonts nem chat (recebe documento de identidade), como `/verificar/`.
- **Endpoint**: `api/documentos.php` (multipart) + `api/lib/documentos.php` (incluído só por ele). Valida campos,
  tipo real do arquivo pelos primeiros bytes, limites, origem, armadilha e freio (5 por IP e 3 por e-mail por hora).
  Grava o pedido em `mcp_contatos` com `assunto = 'documentos'` (sem tabela nova; protocolo, painel e resposta do
  atendimento valem igual). **Os comprovantes não são gravados**: vão anexados só ao aviso à equipe
  (`EMAIL_CONTATO`, responder-para = quem pediu); no banco fica o resumo com nome e tamanho dos arquivos. Se o
  aviso à equipe falhar, o pedido vira `arquivado`/`falhou` e a pessoa recebe 502 para enviar de novo.
- **O aviso à equipe** traz o motivo, os anexos, o que a pessoa precisa comprovar e o que pode ser enviado ao perfil
  dela (`mcp_doc_orientacao`), mais o lembrete do cartório. Prazo prometido: 20 dias (`MCP_DOC_PRAZO`).
- As listas de documentos e de perfis existem no PHP e no gerador; o gerador trava se não baterem.
- **Política de Privacidade** (PT/EN/ES): nova atividade "Pedido de documentos" e o prazo de guarda; revisão 17/10/2026.
- **Home**: link "Pedir a íntegra de um documento" na linha de links da seção de transparência.
- Testado localmente (MariaDB + Resend falso + PHP embutido + Chromium): envio completo, arquivo disfarçado,
  arquivo grande, mais de 4 arquivos, sem motivo, sem declaração, órgão sem nome, outra origem, freio por e-mail,
  falha do e-mail à equipe (502) e o formulário no navegador em 1280 e 390 px, sem pedido a terceiros.
- **Pendências**: (1) o link no portal `/transparencia/` está no PR #305 da Redação (aparece quando o portal for regravado);
  (2) trocar a ata notarial do portal por versão tarjada (CPF, CNH, endereço e e-mail pessoal do presidente estão
  legíveis hoje), como versão nova na Redação, quando o fluxo estiver pronto (decisão do Matheus em 17/10);
  (3) conferir o `upload_max_filesize`/`post_max_size` da Hostinger com um envio real.

## Home reorganizada (publicada em 16/10/2026)

Pedido do Matheus: personalizar a home com as novidades e organizar a escola num bloco só, focado em Primeiros
Socorros e Lei Lucas, mais um banner "Leve a Cruz Vermelha para a sua empresa" no estilo do bloco da CVB-MG.
- Sai o carrossel acima do hero (o slide do El Niño era evento interno encerrado). Entram faixa de identidade com
  fontes, "Por onde você quer começar?", voluntariado em 4 etapas, Movimento/Princípios/emblema, transparência
  atualizada, área única da escola (#cursos) e o banner de empresas (#parceiros), com recorte do instrutor e da
  aluna da foto da aula de Heimlich sobre o salão nobre (assets/otim/empresas-*). Cartazes de curso saíram.
- FAQ: campo "home": false em site/faq-home.json (13 perguntas visíveis; as de curso seguem no chat).
  gerar_matricula_presencial.py tolera a ausência do seletor de cursos na home.
- Publicação: home + 4 imagens, depois de conferir que a home no ar era igual à versão anterior do Git; conferido
  por HTTP e no Chromium (1280 e 390 px), sem erro nem imagem quebrada. Cópia do ar guardada antes.
- Fotos novas (16/10, mais tarde): topo com a turma do CBFI de 10/10 no salão nobre, foto do voluntariado trocada e galeria
  "A filial em ação" com 6 fotos de ações, tiradas da pasta do Drive enviada pelo Matheus. Publicado e conferido.
- Banner de empresas (16/10): a montagem com recorte saiu a pedido do Matheus; entrou a foto inteira da aula de
  Heimlich, sem tinta, em moldura branca com legenda (assets/otim/empresas-heimlich-480/720.webp). Publicado e conferido.
- Pendências: confirmar Agasalho, Impacto das Cores e logos de parceiros; homes EN/ES; chat com o fluxo antigo do
  voluntariado; "em implantação" em /quem-somos/, /base-legal/ e llms.txt.

## Cadastro de voluntários no próprio site e ligação com o Google Drive (publicado em 16/10/2026)

Pedido do Matheus: "crie o formulário do voluntário e comece a guardar a ficha em nosso banco" e "temos agora 100 tera do
Google, faça a ligação de todo o nosso projeto com o Drive". O formulário externo (Spotform) sai de todo o site.

- **Página** `/voluntariado/cadastro/` (gerador `scripts/gerar_voluntariado_cadastro.py`, script `cadastro.js`): etapas
  (cadastro, entrevista, CBFI, termo de adesão), formulário em seções, validação no navegador igual à da API, envio em
  JSON e, sem JavaScript, POST comum com redirect. UTMs só com consentimento de estatística, como no chat.
- **API** `api/voluntarios.php` + `api/lib/voluntarios.php`: 16 anos ou mais, CPF opcional, armadilha, 5 fichas por IP
  por hora, 2 por e-mail por dia, ficha repetida em 30 dias recusada com aviso. Grava em `mcp_voluntarios` com a data e
  a versão do consentimento, gera o protocolo `VOL-aammdd-NNNN`, avisa a equipe (`EMAIL_VOLUNTARIADO`, ou
  `EMAIL_CONTATO`) e confirma à pessoa. A ficha manda `CompleteRegistration` à API de Conversões com o mesmo id do Pixel.
- **Portal** `painel.php?v=voluntarios`: lista com situação, busca e planilha sem CPF; ficha com histórico, notas, PDF e
  as ações (em análise, entrevista, aceitar, recusar, arquivar, reabrir). Aceitar cria o colaborador no ponto da sede
  com vínculo de voluntário, de onde sai o termo de adesão.
- **LGPD**: fichas não aceitas são apagadas depois de 12 meses (rotina diária em `comparecimentos.php`), com o PDF e a
  linha da planilha no Drive. Política de Privacidade revista em pt, en e es (revisão 2026-10-16).
- **Google Drive** (`lib/google_drive.php`, `lib/drive_espelho.php`, rotina `api/drive.php`): conta de serviço; PDF de
  cada ficha em `Voluntariado/Fichas` e linha na planilha "Fichas de voluntários"; exportação diária sem CPF em
  `Secretaria/Exportações`; cópia do banco em `Backups/banco`; espelho de `public_html/assets` em `Site/assets`.
  Só funciona depois de criar `config-google.php` no servidor: passo a passo em `docs/google-drive.md`.
- **Documentação**: `docs/voluntariado.md` (fluxo, situações, pedido de exclusão) e `docs/google-drive.md`.
- **Testes**: `scripts/testar_voluntarios.php` (113), `testar_voluntarios_integracao.php` (57),
  `testar_voluntarios_portal_integracao.php` (25) e `testar_drive.php` (93), todos passando com MariaDB local;
  `testar_avisos_integracao.php` e `testar_ponto_integracao.php` seguem passando. As 2 falhas de `testar_checkout.php`
  (T24, `PLANO_COMPLETO_HTML`) já existiam antes desta rodada.
- **Publicação (16/10/2026, com o OK do Matheus)**: os 35 arquivos de `scripts/publicacao-voluntarios.txt`, depois
  de conferir que os 27 que já existiam no ar eram idênticos ao commit 5e2e602. Cópia do que estava no ar guardada antes
  do envio. Conferido depois: os 35 idênticos no servidor, as 20 páginas estáticas servidas iguais por HTTP,
  `scripts/conferir_publicacao.sh` sem falha, a armadilha da API respondendo 422, origem externa recusada, módulos e
  rotinas com 403, e as páginas abertas no Chromium sem erro em 1280 e 390 px. Uma sonda temporária, apagada em
  seguida, confirmou no banco de produção a versão nova e as 4 tabelas. Sitemaps regenerados com a página nova.
- **Pendências do Matheus**: montar o Google Cloud, o Drive compartilhado, a planilha e o `config-google.php` no
  Workspace da filial (o Drive ligado a esta sessão é o da Unicopag) e criar o cron do `drive.php` no hPanel. Até lá, o
  formulário e o portal funcionam e nada vai para o Drive.

## Páginas institucionais com vida: imagens nas 7 páginas de texto (publicado em 16/10/2026)

- **Pedido do Matheus (15/10):** "existe mais parte da nossa história que está sem referência visual, direito internacional por
  exemplo... faça uma revisão completa nessas páginas e veja o que é possível acrescentar de imagem para não ficar apenas
  texto, faça o site ter vida"; e "ao terminar publique tudo".
- **Resultado:** /quem-somos/ (13 figuras), /principios-fundamentais/ (13), /movimento-internacional/ (16),
  /direito-internacional-humanitario/ (14), /base-legal/ (14), /cursos-gratuitos/ (12) e /voluntariado/ (12): 94 figuras, nenhum
  texto cortado (só legendas e frases curtas de ligação). Três fontes de imagem: (1) **fotos próprias da filial já no ar**
  (home, Dia das Crianças, equipe e o acervo de /historia/; inventário de 138 em
  `docs/institucional/fotos-proprias-no-ar-2026-10-15.json`, com crédito "Acervo do Centro de Memória e Documentação da
  Cruz Vermelha Brasileira" nas históricas); (2) **30 imagens do Wikimedia Commons** com licença conferida na API (Comitê dos
  Cinco de 1863, Dufour, Moynier, Dunant em 1901, sedes do CICV e da Federação, Haia 1899, assinatura das Convenções de 1949,
  encomendas da Cruz Vermelha a prisioneiros de guerra, Stalag X B, Escudo Azul e sinal da proteção civil em uso, Itamaraty,
  Catete, Planalto, Congresso, Palácio Tiradentes, Palácio Pedro Ernesto, Praça da Cruz Vermelha, Nilo Peçanha, Jean Pictet,
  Sociedades Nacionais de Fiji, Filipinas, Chile, França, Tunísia e Irã, cartaz de 1914-1918; inventário em
  `docs/institucional/institucional-imagens-inventario-2026-10-15.json`); (3) **diagramas próprios em SVG**
  (`site/assets/institucional/desenhos/`): linha do tempo do DIH, linha do tempo da base legal, estrutura do Movimento,
  organização federativa da CVB, caminho do voluntário em cinco passos e ícones dos sete princípios, cada um com versão
  vertical para o celular via `<picture>`.
- **Gerador:** classes `inst-figura-media` (600 px) e `inst-figura-lado` (flutua à direita, 42%; bloco no celular), além das
  da página do emblema. `/emblema/` foi republicada só por causa do CSS.
- **Como foi feito:** fluxo de 26 agentes (6,2 milhões de tokens): 2 curadores do Commons, 2 ilustradores, 7 redatores
  (um por página), 8 críticos (licenças, pertinência, marcação, texto intacto, consistência entre páginas; 86 achados) e 7
  corretores. Decisões do fluxo: fotos de terceiros de /historia/ (fachada noturna e relevo) e cartazes de curso fora;
  foto com crianças só as já publicadas em /dia-das-criancas/; medalhas e obras recentes fora; Jean Pictet entrou (CC BY-SA
  da Fondation des Archives de la Famille Pictet); Stalag X B entrou com legenda sóbria (foto do CICV marcada "publication
  without restrictions"). As 28 fotos próprias referidas que não existiam na cópia local foram baixadas do ar (idênticas).
- **Validação:** JSON-LD 0 erros nas 8 páginas; HTML balanceado; 94 `<img>` com alt, width/height e lazy; todo src/srcset
  existe; sem `style=`; Playwright em 1280 nas 7 páginas (local e ao vivo): nenhuma imagem quebrada, sem erro de JS, sem
  resposta 4xx, sem rolagem horizontal.
- **Publicado em 16/10/2026:** `scripts/publicacao-institucional-imagens.txt` (60 arquivos: 8 páginas + 52 assets novos em
  `assets/institucional/`; as fotos próprias e as do emblema já estavam no ar). Cópia do ar em `/tmp/no-ar-institucional`
  (8 páginas idênticas a `6d29371`), TUS, cache, conferência por HTTP (60 idênticos), sitemaps regenerados do ar (26
  imagens institucionais e 452 fotos próprias indexadas) e conferidos. Credencial TUS apagada.
- **Pendências:** foto limpa da equipe (a de abertura de /quem-somos/ é um cartão de rede social com moldura); foto própria
  da fachada do Palácio; versões de 960 px das fotos do gabinete (473 px) e da pedra fundamental (520 px);
  /quem-somos/ ainda atribui "no Rio de Janeiro" (1908) ao Estatuto, que só dá a data (o Rio vem de /historia/).

## Página do emblema: os símbolos do Movimento com imagens públicas (publicada em 15/10/2026)

- **Pedido do Matheus:** deixar `/emblema/` "mais completa", com "imagens de logo e tudo", e "todos os símbolos que a
  Cruz Vermelha usa no mundo explicando toda essa parte de simbolismos com imagens reais públicas".
- **Página nova (13 seções, 45 figuras, 1 tabela, 8 perguntas, 27 fontes; cerca de 3.350 palavras com legendas):** De onde
  vem o emblema (Solferino, Dunant, 1863, 1864, bandeira suíça) · Como o emblema deve ser desenhado (art. 5º do Regulamento
  de 1965/1991, transcrito no Estudo do CICV de 2011: duas barras cruzadas no meio, nada acrescentado, sem tocar as bordas,
  vermelho livre, fundo branco; "braços iguais são costume, não regra") · Uso protetor e indicativo, com fotos reais de cada
  um · Os emblemas usados no mundo (cruz, crescente, cristal, leão e sol; cristal com cruz/crescente/combinação/estrela;
  estrela vermelha de Davi; tabela Emblema/Quem usa/Base no Brasil; o que significam; emblema digital) · Emblema e logotipo
  (CICV e Federação só descritos; veículo do CICV em foto CC0; logotipo da filial) · A Cruz Vermelha Brasileira e o emblema
  (FEB 1944, hospital de Curitiba, sede de Porto Alegre) · Quem pode usar no Brasil (+ arts. 53 e 54 da Convenção I) ·
  Não confunda: símbolos da saúde (bastão de Esculápio em vermelho, estrela da vida, cruz verde, ISO 7010 E003) · Outros
  sinais do DIH (proteção civil, bens culturais, forças perigosas) · Como reconhecer o uso indevido (3 desenhos) · Avise ·
  PL 8.754/2017 · Créditos das imagens.
- **Imagens:** 21 desenhos oficiais em SVG do Wikimedia Commons (domínio público/CC0; formas simples), 16 fotos e obras
  históricas e atuais do Commons (domínio público, CC0, CC BY 2.0/4.0, CC BY-SA 3.0/4.0; cada licença conferida na API do
  Commons, originais reduzidos a 960/480 px em WebP) e 8 desenhos próprios (proporções certas e erradas, uso protetor e
  indicativo, farmácia, kit e aplicativo). Crédito: as CC BY/CC BY-SA levam autor, link do arquivo e link da licença na
  legenda (com "redimensionada pela filial", como pede a 4.0); as de domínio público/CC0 ficam na seção final, um link
  por arquivo. Inventário completo (58 imagens avaliadas, com autor, licença e o que mostra, inclusive as não usadas) em
  `docs/institucional/emblema-imagens-inventario-2026-10-15.json`. `site/assets/emblema/` (64 arquivos, 3,1 MB) fica fora
  do Git, como todo `site/assets/`; os 38 arquivos não usados foram tirados da pasta (o inventário diz de onde baixar).
  Imagem de compartilhamento própria: `site/assets/otim/og-emblema.jpg` (três emblemas + logotipo, fonte Inter).
- **Gerador (`scripts/gerar_institucional.py`):** `<figure class="inst-figura">`, galerias `inst-figuras` (ícones) e
  `inst-figuras-fotos`, `inst-figura-emblema` (ícone centralizado a 170 px), `inst-figura-logo` (540 px); toda `<img>`
  ganha `loading="lazy"`; `imagem_og` e `atualizado` por página; figuras entram no JSON-LD (`WebPage.image` e
  `primaryImageOfPage`). As outras 7 páginas institucionais só mudam pelo CSS novo e pelo cartão "O emblema" (lead novo).
- **Como foi feito:** dois fluxos de agentes (15 agentes, 3,7 milhões de tokens): pesquisa de normas com citação literal
  (Regulamento de 1991 via Estudo do CICV, Convenção I arts. 38/44/53/54, Protocolo III arts. 2º-3º, Lei 3.960, Estatuto,
  manual do SAMU, Federal Register da NHTSA, CFF, ISO 7010 via STN EN ISO 7010:2023, Decretos 849/1993 e 44.851/1958),
  três curadorias no Commons, dois ilustradores, redator, 5 revisores adversariais (84 achados, todos tratados) e 2
  corretores. Decisões: nada de "cruz de braços iguais" ou "sem contorno" como regra (não existe na norma); a estrela
  do SAMU é vermelha e laranja, não azul; a cruz verde não tem lei no Brasil (o CFF recomenda desde 2024); o emblema
  digital "ainda não existe juridicamente"; logotipos do CICV e da Federação não reproduzidos (só descrição e uma foto
  CC0 do veículo do CICV). Ficaram de fora: a medalha da Liga (obra de Jacques Devigne, protegida; só a foto era CC), a foto
  da fachada do Palácio (licença não documentada; segue em /historia/), uma foto do Magen David Adom com o cristal (não
  há no Commons com licença livre), o link do Regulamento na International Review (WAF do CICV bloqueia a conferência).
- **Validação:** JSON-LD 0 erros; HTML balanceado (45 figure/figcaption, 193 links); 47 `<img>` com alt, width/height e
  lazy; 65 arquivos de imagem existem; sem `style=`; 70 links externos (54 respondem 200; 12 do Commons deram 429 por
  limite de taxa na conferência, 4 dão 403 a robôs: icrc.org, iso.org, redcross.org.uk); Playwright em 1280 e 390: sem
  erro de JS, sem rolagem horizontal, nenhuma imagem quebrada depois do carregamento preguiçoso (as capturas de página
  inteira mostram galerias vazias só porque o lazy loading ainda não tinha disparado).
- **Publicado em 15/10/2026 (OK do Matheus):** `scripts/publicacao-emblema.txt` (74 arquivos: a página, as 7 outras
  institucionais, llms.txt, og-emblema.jpg e os 64 assets). Cópia do ar em `/tmp/no-ar-emblema` (9 arquivos, idênticos a
  `a91584e`; 65 novos em `novos.txt`), envio por TUS, cache limpo, conferência por HTTP: 74 idênticos ao local, SVG/WebP/JPG
  com o content-type certo; Playwright na página ao vivo: 48 imagens carregadas, nenhuma quebrada, sem erro de JS, sem
  resposta 4xx. `gerar_sitemaps.py` lido do ar: `sitemap-paginas.xml` ganhou as imagens da página; os 4 sitemaps
  publicados e conferidos. Credencial TUS apagada. Risco jurídico
  declarado: a foto de Shams Pahlavi (leão e sol) está em domínio público pela idade (publicada antes de 1956), mas a
  ficha do Commons não traz o ano; se o jurídico preferir, trocar pelo selo de 1969, que já está na página.
- **Pendências:** /quem-somos/ também diz "fundada em 5 de dezembro de 1908, no Rio de Janeiro" com a mesma atribuição
  imprecisa (o Estatuto dá só a data; o Rio vem de /historia/); foto própria da fachada do Palácio com o emblema.

## Google Ad Grants: segunda recusa e correções (19/10/2026)

O pedido foi recusado de novo (15/10 e 19/10/2026). A tela do Google diz: "Faça alterações para aumentar a
**velocidade** de carregamento do site e oferecer uma **navegação clara**. Inclua **conteúdo significativo e
atualizado**, além de **calls-to-action**." Quatro etapas de código (home e textos; doação e páginas que vendem; cookies,
chat e idiomas; esta, de regeração e medição) respondem a cada ponto. Nada foi publicado, nenhum push, nenhuma escrita no
banco: a publicação é a lista de `scripts/publicacao-ad-grants-2.txt`.

### Decisões do Matheus (19/10/2026)

1. Home 100% institucional: sem seção de curso com preço; só um cartão "Escola de Educação e Saúde" (a receita sustenta a
   filial; links para `/quem-somos/#como-nos-financiamos` e para a matrícula). Sai "Plataforma" do cabeçalho.
2. Doação online religada (`/doe/`, `/en/donate/`, `/es/donar/`), pelo roteiro "Para a doação voltar".
3. Micropigmentação Labial fora do domínio da ONG (fica só na plataforma da escola); `sincronizar_catalogo.py` não a traz de volta.
4. Fora da home: o banner de empresas e a parede de logos de parcerias.
5. Notícias da Redação: correções só preparadas (plano), ninguém grava no banco nesta rodada.
6. Menu de seis itens: Quem somos, Como ajudar, Notícias, Transparência, Escola (link único) e Contato; botão vermelho "Doe".

### O que mudou

- **Velocidade:** home sem os blocos de venda e 122 regras de CSS mortas (HTML de 164,6 KB para 135 KB), aviso de
  cookies e chat mais leves no celular (ver as etapas 1 e 3 abaixo).
- **Navegação:** menu de seis itens em PT, EN, ES e na Redação; rodapé com CNPJ e endereço em todas as páginas, sem Wikipédia,
  sem `/acervo/` ("Em breve") e sem "Plataforma da escola" (entra "Escola de Educação e Saúde").
- **Conteúdo atualizado:** "Últimas notícias" com data na home (`scripts/gerar_noticias_home.py`), textos institucionais no
  presente, FAQ sem preço e sem "doação suspensa" em lugar nenhum.
- **Calls-to-action:** hero com "Doe agora" (`/doe/?utm_source=site&utm_medium=home`) e "Seja voluntário"; páginas
  institucionais terminam com bloco de ação; doação funcionando.
- **Etapa 4 (esta):** `sameAs` do JSON-LD (home, EN e ES) sem a Wikipédia (K3: verbete criado pela conta da própria filial), e o link
  da Wikipédia saiu de `site/doacao.html`; todos os geradores rodados na ordem do README, sem mudar nenhuma saída.
- **Sitemaps** ajustados à mão (doação de volta, sem `/acervo/`). **Depois de publicar, rodar `python3 scripts/gerar_sitemaps.py`**
  (ele lê o ar) e publicar os sitemaps que mudarem.

### O que a verificação achou

- Geradores (ordem do README, sem `gerar_sitemaps.py`): rc=0, saída idêntica à commitada. `validar_jsonld.py`: 0 erro em 85 arquivos.
  `php -l` nos `.php` mexidos: ok. `testar_doacao.php` 59/0, `testar_checkout.php` 870/0, `testar_pagar_tudo.php` 285/0,
  `testar_pagar_tudo_emails.php` 186/0 (`testar_avisos_integracao.php` exige banco local, não rodou). HTML sem `</div>` órfão nem tag
  aberta nas páginas fora de notícias, termos e privacidade.
- `conferir_links.py --local`: 502 URLs, 407 "com problema", todos explicados: `/assets/` não está no Git (o espelho local não os tem; no ar existem),
  `/noticias/`, `/transparencia/`, `/canais-oficiais/` e `/acervo/` são da Redação (200 no ar em 19/10), `chave-publica.pem` e
  `lotes/indice.json` são de `/verificar/` (gravados por FTP) e a string JS de `gestao`. Nenhum link interno aponta para arquivo que
  falte no Git. `/doe/` responde 503 no ar até a publicação. Rodar o `conferir_links.py` ao vivo depois de publicar.
- Restos nos arquivos de `site/` (fora de noticias, termos e privacidade), todos de propósito: "plataforma da escola" em texto que explica
  quem vende (quem-somos, cursos-gratuitos, FAQ, políticas, ES); `institucional.json` guarda "doação suspensa" só em `notas_internas`
  (histórico, não vai para página); a lista de slugs de venda excluídos da home em `site/index.html` cita o slug do curso de
  micropigmentação (é filtro, não texto); `/historia/` e `/en/history/` citam a Wikipédia como fonte bibliográfica (a fonte 10, o
  verbete da K3, saiu na revisão: ver "Ajustes pós-revisão"); `/en/archive/` e `/es/acervo/` existem, ligados só entre si e fora do sitemap.

### Medições (Lighthouse mobile, espelho local sem compressão, 3 execuções cada)

Espelho em `/tmp/claude-0/-home-user/23b162c4-f37d-5226-9645-ede5ec0b9a45/scratchpad/espelho/{antes,depois}` (site do `origin/main` e do branch, mesmos
`/assets/` baixados do ar). Lighthouse 12.2.1, Chromium do Playwright.

| Página | Nota | LCP | TBT | CLS | Peso | Elementos DOM |
|---|---|---|---|---|---|---|
| Home antes (origin/main) | 93, 96, 96 | 2,4 s | 160 a 260 ms | 0 a 0,001 | 306 KiB | 796 |
| Home depois | 98, 98, 97 | 2,1 a 2,3 s | 100 a 120 ms | 0 | 280 KiB | 700 |
| `/doe/` depois | 100, 100, 100 | 1,5 s | 10 a 40 ms | 0,004 | 257 KiB | 435 |

A nota oscila de uma medição para outra; LCP e peso são o que conta. Em produção há brotli, o peso real é menor. O ganho vem de tirar blocos e CSS.

Capturas (sem consentimento, aviso de cookies aberto) em `/tmp/claude-0/-home-user/23b162c4-f37d-5226-9645-ede5ec0b9a45/scratchpad/capturas/`:
`home-360x740.png`, `home-390x844.png`, `home-1280x720.png`, `home-1366x768.png`, `home-360x740-menu.png`, `home-390x844-menu.png`,
`doe-360x740.png`, `doe-390x844.png`, `doe-1280x720.png`, `doe-1366x768.png` (as demais da pasta são de rodadas anteriores).
Resultado: sem rolagem horizontal nos quatro tamanhos; a faixa de cookies ocupa 21% (360x740), 16% (390x844) e 8% (desktop) da altura e fica
acima do h1 (h1 a partir de 239 px, faixa termina em 237 px em 360x740), sem cobrir a missão nem "Doe agora"; menu móvel abre e mostra os seis itens mais
o botão "Doe". Em 360x740 o segundo botão do hero ("Seja voluntário") passa da primeira dobra por 23 px.

### Ajustes pós-revisão (19/10/2026)

Revisores independentes apontaram dez itens; todos foram conferidos contra o código.

- **Home EN/ES com conteúdo de loja (corrigido).** Em `site/idiomas.json`: sem a lista nominal dos seis cursos, sem a área "Training for
  companies and schools" (o banner B2B que saiu da home PT; a home passa a ter quatro áreas) e o cartão "Take a course" virou "Talk to the
  branch" (âncora `#contato`). A frase da escola ficou, ligada à filial, com link para `/en/courses/` e `/es/cursos/` (campo novo `link` nos
  blocos, lido por `pagina_home` em `gerar_idiomas.py`). "Partner with us" perdeu o "training for your team". As duas descrições
  trocaram "courses" por "training". A frase de resultado da escola (mantém a sede e o trabalho da filial) é a que já estava no JSON.
- **Cabeçalhos desalinhados (corrigido em parte).** `campanha-agasalho.html`: botão "Doe" (`/doe/?utm_source=site&utm_medium=campanha-agasalho`)
  e item "Escola" no menu (saiu "Campanha do Agasalho", a própria página). `projetocores/`: "Quem somos", "Seja voluntário" e "Escola" no menu e botão
  "Doe" no lugar de "Seja voluntário". `doacao.html` saiu da lista de publicação (o 301 do `.htaccess` raiz leva a `/doe/`; a do ar
  continua escondida). **Fica para o responsável:** seletor de idioma e menu agrupado nessas duas páginas (têm CSS próprio, não o da home).
- **Bloco de ação no fim (corrigido).** `equipe.html`, `/pedido-de-documentos/` e `/verificar/` terminam com "Doe agora / Seja voluntário / Fale
  com a filial" (classe `.fim-acao`, CSS junto; nos dois geradores). Em `/historia/` o bloco saiu do meio e foi para o fim, depois das fontes.
  `/gestao/` continua sem, de propósito.
- **C13, "Quero ajudar a divulgar os cursos" (+ R$ 14,90) no checkout: fica para o responsável.** É dinheiro extra para a divulgação da
  empresa dentro do domínio da ONG. Tirar exige mexer junto no gerador (`gerar_checkout.py`) e no backend do checkout (PHP, preço e testes),
  e não está nas decisões do Matheus. Não foi alterado; entra na lista de itens abertos (C2, C5, K1, K5, T04).
- **Fonte 10 da Wikipédia em `/historia/` e `/en/history/` (corrigido).** Saíram a fonte e as três citações; as fontes 11 a 18 foram
  renumeradas (10 a 17). A frase da inauguração de 1923 mantém a fonte 8; o Decreto 8.885/2016 já tinha link no texto; as Leis 5.153/2010 e
  9.984/2023 ficaram sem nota (os verbetes gerais da Wikipédia, fontes 3 e 6, não são o da K3 e continuam).
- **Cartão de doação ES x EN (corrigido).** ES passou a "Tarjeta o PIX, con CPF brasileño. Desde fuera de Brasil, escríbanos". Os títulos das
  duas páginas de doação (`Donating from outside Brazil: card only`, `Donar desde fuera de Brasil: solo con tarjeta`) perderam o "card
  only"/"solo con tarjeta" e o primeiro parágrafo diz que o cartão estrangeiro "pode, em princípio" chegar, mas que o formulário pede CPF.
- **Chat cobrindo "Doe agora" em 360x740 (corrigido).** O hero da home ganhou `data-cv-chat-depois-do-hero`: no celular o ícone do chat
  (`chat.js`, classe `cv-chat-recolhido`) só aparece depois de rolar 240 px; o painel, `#chat` e `data-abrir-chat` seguem funcionando. Medido
  no Chromium: no topo `elementFromPoint` no canto do botão devolve o próprio botão da home; ao rolar o ícone volta; `window.cvChat.abrir()` abre.
- **"Seja voluntário" abaixo da primeira dobra em 360x740 (corrigido).** O conteúdo do hero deixou de ser centrado numa caixa de 670 px no celular
  (`align-content: start`, `min-height: 0`), com `padding-top: 104px` para o título continuar abaixo da faixa de cookies, e o parágrafo passou a
  1rem. Antes: botões em 640-695 e 707-763. Depois (com a faixa aberta): 596-651 e 663-719; em 390x844: 572-627 e 639-695; em 412x915: 548-603 e
  615-671. Sem rolagem horizontal.
- **Hero de 640 px no celular (corrigido, falta publicar a imagem).** `assets/otim/hero-turma-cbfi-640.webp` (38 KB, 640x480, a partir da
  versão de 960 px: o recorte do celular é 4:3) com preload e fundo em `max-width: 480px`; a de 960 px segue para 481-920 px. `assets/` está fora
  do Git: a imagem foi guardada em `scratchpad/revisao-velocidade/assets-pool/assets/otim/` e **precisa subir junto** com a home (não há
  `scripts/otimizar-fotos.mjs` neste repositório, que é do funil; a conversão foi feita com Pillow, qualidade 68). Não medi o LCP de novo: o
  ganho esperado é o de 41 KB a menos no 4G simulado.
- **Aviso de cookies no alto da home (não procede como defeito; mantido).** É a decisão do achado T01: embaixo ele cobriria "Doe agora" e
  "Seja voluntário" na primeira tela, e no alto ele não cobre h1 nem botões (h1 a 246 px, faixa até 237 px em 360x740). O revisor aceita
  manter. Se a diretoria preferir a faixa embaixo também no celular, é trocar `noAlto()` em `consentimento.js` por um teste de largura.
- **Contraste e h4 do rodapé (corrigido).** `--muted` de `:root` na home passou de `#718096` (4,0:1) para `#5a6577` (5,9:1), o que vale para
  todas as páginas geradas a partir dela; o eyebrow da seção de newsletter perdeu o `opacity: .85` (dava `#f7d9d9`, 4,45:1); os títulos do rodapé da
  home e das páginas copiadas dela são `h3` (a mesma regra de CSS, `.footer-col h4, .footer-col h3`). As páginas em inglês e espanhol e as
  manuais (equipe, campanha, `projetocores`) mantêm o `h4` e o `#718096` até a próxima rodada.

Verificação: todos os geradores na ordem do README (mais `gerar_pedido_documentos.py`, `gerar_institucional.py`, `gerar_gestao.py` e
`gerar_voluntariado_cadastro.py`, que também carregam o hash do chat) rc=0; `validar_jsonld.py` 0 erro em 85 arquivos; `conferir_links.py --local`
com o mesmo conjunto de falhas antes e depois (330, todas de rotas só do ar). `gerar_sitemap_escola.py` precisa do catálogo ao vivo e não rodou.

### Publicação e roteiro de desfazer

- Lista: `scripts/publicacao-ad-grants-2.txt` (95 arquivos de `site/`, mais a remoção do servidor de `site/doe/.htaccess`,
  `site/en/donate/.htaccess`, `site/es/donar/.htaccess` e da notícia em inglês sobre micropigmentação). `publicar_hostinger.sh` nunca apaga
  `.htaccess`: apagar pela API de arquivos, com o `curl -X DELETE` do cabeçalho da lista; sem isso a doação continua em 503.
- Ordem: copiar do ar, publicar, apagar os `.htaccess`, limpar o cache, conferir por HTTP, `gerar_sitemaps.py`, `conferir_links.py` ao vivo,
  reenviar o pedido no Google para ONGs.
- Desfazer: republicar a cópia do ar (comando no cabeçalho da lista), restaurar os três `.htaccess` do 503 com `git show origin/main:site/<pasta>/.htaccess`
  (a doação volta a 503) e republicar a notícia removida. A Redação tem a parte dela (menu, `/noticias/`) no repositório próprio.
- Fora deste repositório e ainda aberto: C2, C5, C13, K1, K5 e T04 (demonstração contábil, ofício da CVB nacional, titularidade do domínio) dependem da
  diretoria; a Redação precisa do menu novo no `esqueleto.ts` e do plano de correção das notícias (ninguém gravou no banco).

## Google Ad Grants, 2ª recusa (19/10/2026): home, menu, rodapé e textos institucionais

O pedido foi recusado de novo em 19/10/2026 ("velocidade, navegação clara, conteúdo significativo e atualizado,
calls-to-action"). Auditoria em `resultado.json` (fora do repositório; achados C, L, M, T e K). Decisões do Matheus:
home 100% institucional, doação online religada, Micropigmentação Labial fora do domínio da filial, sem o banner de
empresas e sem a parede de logos, menu com "Escola" num link só e "Doe" como botão de destaque. Esta etapa (site 1
de 4) mexeu só nas fontes; nada foi publicado e a regeração completa fica para a etapa 4.

- **Menu (home e todas as páginas que copiam o cabeçalho):** seis itens, nesta ordem: "Quem somos" (grupo: Quem
  somos, Nossa história, Equipe, Princípios, Emblema, Movimento, DIH, Base legal), "Como ajudar" (grupo: Doe, Seja
  voluntário, Formação de voluntários, Campanhas), Notícias, Transparência, Escola (`/matricula-cursos-presenciais/`)
  e Contato; à direita, o seletor de idioma e o botão vermelho "Doe" (`.btn-doe-topo`) no lugar de "Plataforma". O
  mesmo menu está em `lib/site/esqueleto.ts` da Redação. `partes_da_home()` marca a página de matrícula pelo item
  "Escola"; `menu_com_doe()` (`gerar_doe.py`) não mexe no cabeçalho que já tem `/doe/`; `vocabulario_checkout()`
  (`gerar_checkout.py`) não avisa mais quando não acha "Plataforma". `equipe.html` e `historia/index.html` (cópias à
  mão) receberam o cabeçalho e o rodapé novos; a Campanha do Agasalho, que tem desenho próprio, o menu simples sem
  matrícula.
- **Rodapé:** endereço completo (Praça da Cruz Vermelha, 10, Centro, Rio de Janeiro – RJ, CEP 20230-130) e CNPJ em
  toda página; saíram a Wikipédia (verbete criado pela conta da própria filial, achado K3; o `sameAs` do JSON-LD
  fica), o Acervo (ainda "Em breve", L02/M10) e a plataforma da escola; entrou "Escola de Educação e Saúde".
- **Home:** hero com "Doe agora" (`/doe/?utm_source=site&utm_medium=home`) e "Seja voluntário"; "Por onde
  começar" sem curso nem empresas (voluntário, doar, conhecer, conferir a filial); seção "Últimas notícias" com
  data; a seção da escola virou um cartão sem preço, com a frase do financiamento e os links para
  `/quem-somos/#como-nos-financiamos` e para a matrícula; saíram o banner de empresas, os logos de parceiros, os
  cartões de curso e o bloco "No trauma, ajudar é fazer a coisa certa" (que terminava em venda); newsletter e
  contato com a missão antes dos cursos (o texto do aceite da newsletter não mudou: é o mesmo gravado pela Redação
  em `lib/newsletter/inscricao.ts`).
- **Últimas notícias:** `scripts/gerar_noticias_home.py` lê o índice `/noticias/` da Redação e escreve as 6 mais
  recentes entre `<!-- noticias:inicio -->` e `<!-- noticias:fim -->`; as matérias de venda de curso (11 slugs,
  achado C7) ficam fora. Um script no fim da home refaz a lista no navegador com o mesmo índice, depois do
  `load`, para a home acompanhar cada publicação da Redação sem republicar `index.html`.
  **11/11/2026:** a Redação passou o índice para o layout "jornal" (manchete, `ul.secundarias`, cadernos) e o
  script do navegador, que procurava `ul.grade`, só achava a manchete: a home mostrava uma notícia. Os dois leitores
  agora pegam todo link de matéria do `<main>` (somando foto, assunto e linha fina das várias aparições) e a home
  mostra **6**: a principal com foto grande (duas colunas no computador) e mais cinco; até 920 px as cinco viram
  linhas com miniatura à esquerda. Matéria sem foto ganha um quadro com a cruz. Além dos 11 slugs, ficam fora o
  caderno `#cursos` e o assunto "Cursos e formação" (mesmo motivo do C7). O link virou o botão "Ver todas as notícias".
- **FAQ da home:** 9 perguntas (instituição, como ajudar, voluntariado e uma da escola, "tem cursos gratuitos?"),
  nenhuma com preço; a resposta da doação diz que ela é feita em `/doe/`, por PIX ou cartão; a de emergências não
  apresenta mais curso como o que a filial oferece. As outras perguntas de curso seguem no JSON (`"home": false`)
  para o chat e a matrícula, sem Micropigmentação Labial. O FAQPage sai compacto (11,6 KB → 7,5 KB).
- **JSON-LD (K4):** o nó `EducationalOrganization` saiu do grafo da home; na matrícula, a escola não é mais
  `parentOrganization` da filial, ganha `legalName`/`taxID` da Ltda, é `seller` das ofertas e quem certifica, e a
  lista se chama "Cursos da Escola de Educação e Saúde (O-CVB Filial Rio de Janeiro Ensino Ltda)".
- **Textos:** /quem-somos/ com a doação em dinheiro de volta e a transparência no presente (o que o portal já
  publica), sem "será publicada"/"em implantação"; /base-legal/ idem; /historia/ diz que os cursos pagos são da
  escola, não da filial (M17), e troca "Visitar o Acervo" por doar/ser voluntário/falar com a filial; /gestao/
  sem o cartão do acervo "catalogado" (M10); /doe/ cita Nossa história em vez do verbete da Wikipédia.
- **Bloco de ação:** as páginas de `gerar_institucional.py` terminam com "Doe agora", "Seja voluntário" e "Fale
  com a filial" antes de "Veja também".
- **Velocidade:** saíram do primeiro `<style>` da home as 122 regras sem uso em nenhuma página gerada (faixa de
  matrícula, sliders e cartões de curso antigos, parceiros, seletor de matrícula, rótulos do menu "Cursos"),
  conferidas contra todas as páginas regeradas, os JS do site e os geradores: o `<style>` foi de 47,5 KB para
  33 KB, e o HTML da home de 164,6 KB para cerca de 135 KB. O preload do hero não mudou.
- **Fica para as outras etapas:** religar a doação (`DOACAO_NO_AR`, `.htaccess`, FAQ de `/doe/`, chat, bio, 404,
  `llms.txt`, que ainda fala em doação suspensa, Plataforma, Micropigmentação e Wikipédia); EN/ES (menu e rodapé
  próprios em `gerar_idiomas.py`); a matrícula e o chat sem Micropigmentação; as notícias da Redação; a
  regeração e a publicação.

## Google Ad Grants, 2ª recusa (19/10/2026): doação religada e páginas que vendem (etapa site 2 de 4)

Continuação da etapa 1 (acima). Só as fontes mudaram: nada foi publicado, nada foi gravado no banco, e a regeração
e a publicação ficam para a etapa 4.

- **Doação de volta:** `DOACAO_NO_AR = True` em `gerar_doe.py` e `gerar_idiomas.py` (o menu em inglês e em espanhol
  volta a ter "Donate/Donar", e `/en/donate/` e `/es/donar/` voltam a ser geradas). Os três `.htaccess` do 503
  (`site/doe/`, `site/en/donate/`, `site/es/donar/`) só tinham as regras do 503 e foram apagados do repositório.
  **No servidor, também precisam ser apagados à mão** (pelo gerenciador de arquivos da Hostinger, como diz a seção
  "Doação em `/doe/`"): `publicar_hostinger.sh` nunca apaga `.htaccess`. Depois, limpar o cache e conferir que
  `/doe/`, `/en/donate/` e `/es/donar/` respondem 200. O backend (`site/doe/api/`) não tinha trava própria; o
  `config.php` da doação precisa continuar no servidor. `site/doacao-indisponivel.html` (e o gerador) ficam para
  uma suspensão futura: `noindex`, sem nenhum link para ele.
- **Textos que diziam "suspensa":** FAQ em inglês e espanhol (`faq-idiomas.json`, com link para a página de doação
  de cada língua), bio, 404 (ganhou "Doe" e "Seja voluntário"), `llms.txt` (também sem Micropigmentação, sem
  Wikipédia, sem o acervo "Em breve" e com a transparência no presente), políticas (`politicas.json`: tratamento
  "Doações" no presente, com o que `mcp_doacoes` guarda, e Termos com a doação feita só em `/doe/`; `{doar}` é
  substituído por `gerar_politicas.py` pela página de cada língua; revisão da privacidade e dos termos em
  19/10/2026), Impacto das Cores, Campanha do Agasalho em inglês (`traducoes/en/paginas.json`) e o assunto do chat
  ("Doações, Campanha do Agasalho e parcerias", igual em `chat.js` e em `api/lib/email.php`). A Campanha do Agasalho
  em português ganhou uma linha discreta para a página de doação, depois das duas formas de participar.
- **Wikipédia (K3):** saiu também do rodapé das páginas em inglês e espanhol (`rodape()` de `gerar_idiomas.py`); o
  `sameAs` do JSON-LD fica.
- **Matrícula e checkout (C1):** bloco "Como esta escola sustenta a Cruz Vermelha RJ" logo depois dos destaques do
  topo, uma nota com o mesmo título no fim de cada Investimento, uma frase no "Quem somos" da escola, uma coluna
  "Cruz Vermelha RJ" no rodapé (site da filial, como a escola sustenta a filial, Doe, Transparência) e, no checkout,
  uma nota logo acima de "Gerar QR Code". O texto (`SUSTENTA_*` em `gerar_matricula_presencial.py`, importado pelo
  checkout) é o de `/quem-somos/#como-nos-financiamos`, sem número novo, e leva para lá.
- **Certificado da escola (C9/M09, decisão de 13/10):** textos da matrícula, do checkout (`checkout.js` e a lista de
  confiança), as respostas do catálogo (`certificado_da_escola()` do chat, aplicada também na página) e a meta
  description. "Forma pessoas no Rio desde 1914" virou "Escola ligada à Cruz Vermelha Brasileira RJ"; o rodapé leva
  o CNPJ e o endereço da filial. **Fica em aberto:** a imagem de amostra do certificado reproduz o modelo enviado pela
  filial em 04/10, que diz "ministrado pela Cruz Vermelha Brasileira – Filial Rio de Janeiro" e assina como
  "Cruz Vermelha Brasileira - Rio de Janeiro"; os e-mails ao aluno (`api/lib/email.php`, `api/lib/recuperacao.php`)
  e a legenda "Assim a Cruz Vermelha recebe a taxa de inscrição inteira" também não mudaram (têm testes próprios).
  Precisa do Matheus: qual é o texto do certificado de verdade.
- **Micropigmentação Labial fora do domínio:** `FORA_DO_DOMINIO` em `scripts/sincronizar_catalogo.py` (slug, motivo
  e data); a sincronização não a traz de volta e `gerar_matricula_presencial.py` recusa gerar se o `cursos.json`
  ainda a tiver. Saiu do `cursos.json`, do `oferta.json`, de `COPY_CURSO`/`ORDEM_EXIBICAO`/`BENEFICIO`, de
  `idiomas.json` e `faq-idiomas.json` (seis cursos) e, na regeração, do `chat.js`. Continua só na plataforma da
  escola. `testar_pagar_tudo.php` passou a comparar o `sem_turma` do `oferta.json` com os cursos do catálogo.
- **Sitemaps (`gerar_sitemaps.py`):** `/doe/` (0.8), `/en/donate/` e `/es/donar/` (0.5) de volta, com hreflang;
  matrícula de 0.9 para 0.5 e cursos em inglês e espanhol de 0.7 para 0.4, abaixo das institucionais; `/bio/` fora
  (agora `noindex`); a landing de Punção Venosa (`puncaovenosav1.`) fora do `sitemap-subdominios.xml` (continua no
  ar). O `sitemap-paginas.xml` só muda quando `gerar_sitemaps.py` rodar depois da publicação (ele lê o ar).
- **Impacto das Cores (L01/T03):** os 5 links relativos `/voluntariado/cadastro/` davam 404 no subdomínio
  (conferido em 19/10: `projetocores.…/voluntariado/cadastro/` 404, `cruzvermelhariodejaneiro.org/voluntariado/cadastro/`
  200); agora são absolutos para o domínio principal. A pergunta "Posso doar dinheiro?" responde com a página de doação.
- **Bio (M14):** `noindex, follow`, fora do sitemap, chamada sem emoji, voluntariado primeiro, botão de doação
  (`/doe/?utm_source=ig…`), WhatsApp, YouTube e a escola por último; FAQ com as novas entradas do voluntariado
  (`PROXIMAS_ENTRADAS`) e sem Micropigmentação.

## Google Ad Grants, 2ª recusa (19/10/2026): aviso de cookies, chat e páginas em inglês e espanhol (etapa site 3 de 4)

Continuação das etapas 1 e 2. Só as fontes mudaram (mais o `chat.js`, que é fonte e saída ao mesmo tempo): nada foi
publicado, nada foi gravado no banco, e a regeração completa e a publicação ficam para a etapa 4.

- **Aviso de cookies (T01), `site/consentimento/consentimento.js`:** o primeiro nível virou uma faixa de largura total
  com uma frase ("Usamos cookies necessários e, com a sua permissão, de estatística (Google Analytics) e de marketing
  (Meta). Detalhes em “Personalizar” e na Política de Cookies.") e os três botões do mesmo tamanho e estilo, lado a
  lado também no celular. O detalhe do que o servidor manda à Meta (nome, e-mail e telefone em hash) ficou no segundo
  nível ("Personalizar", categoria Marketing) e na `/cookies/`, em camadas, como admite o Guia de Cookies da ANPD. O
  cookie `cvrj_consentimento` não mudou (`v=1&e&m&t&r`), nem a `REVISAO` (2): o texto do que vai à Meta continua o
  mesmo, só mudou de camada. Medido no Chromium (cópia regerada): 61 px no computador (8,5% de 1280x720, 7,9% de
  1366x768), 153 px em 360x740 (20,7%), 133 px em 390x844 (15,7%). Na home (`data-cvrj-ck-topo` na seção do topo de
  `site/index.html`) a faixa fica logo abaixo do cabeçalho, sobre o respiro acima do título: em 1280x720, 1366x768 e
  1920x1080 não cobre nada do topo; no celular cobre só a linha "Filial do Estado do Rio de Janeiro" e deixa o título,
  a missão e os botões à vista. Nas outras páginas fica embaixo, e no computador o chat sobe acima dela
  (`--cvrj-ck-altura`). **Atenção:** o aviso gêmeo do projeto Punção (`components/aviso-de-cookies.tsx`, que diz ser
  "o mesmo do site principal") não foi mexido; a Redação pega o arquivo novo sozinha, pelo hash, quando regerar.
- **Chat (T06):** no celular, só o ícone (o rótulo "Fale com a gente" continua para leitor de tela), em `chat.css`.
  Página com botão fixo embaixo sobe o chat com `--cv-chat-acima` (a Campanha do Agasalho: 70 px; medido em 390x844,
  sem sobreposição com "Como doar agasalhos e cobertores"). Assuntos na ordem da missão: Voluntariado, Doações,
  Matrícula, Curso, Pagamento, Outro (os rótulos continuam iguais aos de `mcp_contato_assuntos()`). A abertura diz o
  que a filial é; Voluntariado e Doações ganharam um botão de ação ("Fazer o cadastro de voluntário",
  "Doar pelo site", `/doe/?utm_source=site&utm_medium=chat`); "O que é a Cruz Vermelha RJ?" (`faq-home.json`, marcada
  com `"chat": ["outro"]`) responde a missão. `chat_widget.py` agora para se o `chat.js` citar um curso de
  `FORA_DO_DOMINIO`; o `chat.js` do repositório já saiu sem a Micropigmentação (lista de cursos e respostas regeradas).
- **Inglês e espanhol (`gerar_idiomas.py`, `idiomas.json`):** cabeçalho no formato da home — About us / Get involved
  (Donate, Volunteer, Winter Clothing Drive) / News / Transparency / School / Contact; Quiénes somos / Cómo ayudar
  (Donar, Ser voluntario, Campaña de Ropa de Abrigo) / Noticias / Transparencia / Escuela / Contacto —, com o seletor
  de idioma e o botão vermelho "Donate"/"Dona". Página que só existe em português (voluntariado, transparência,
  notícias em espanhol, campanha em espanhol) leva `hreflang`/`lang="pt-BR"`. "Escola" leva à página de cursos do
  idioma. Os rótulos "Abrir/Fechar menu" do script copiado da home são traduzidos em `menu_js()` (e o gerador para se
  a home mudar esses textos). Rodapé: sem plataforma, acervo e Wikipédia; com notícias, história (EN), transparência,
  "School of Education and Health"/"Escuela de Educación y Salud", uma coluna Get involved/Cómo ayudar, CNPJ e
  endereço. Home: Donate e Volunteer no topo e no contato; as portas na ordem Volunteer, Donate, Partner, Take a
  course, e o número ("Four ways"/"Cuatro puertas") sai da lista exibida (M15). Cursos: bloco "How this school
  supports the branch"/"Cómo esta escuela sostiene a la filial" logo depois do topo, com o texto de
  `/quem-somos/#como-nos-financiamos` (C12); a porta da escola na home diz o mesmo.
- **/en/history/ (L09):** no menu (About us) e no rodapé; o cabeçalho, o rodapé, o CSS da moldura e o script do menu
  dela saem de `gerar_idiomas.py` (`atualizar_historia_en()`), o resto continua à mão.
- **404 em espanhol:** `site/es/404.html` (gerada, `noindex`) e `site/es/.htaccess` com `ErrorDocument 404
  /es/404.html` — publicar os dois. A 404 em inglês tem Donate em segundo.
- **Micropigmentação em inglês:** `NOTICIAS_FORA` em `gerar_ingles.py` deixa de gerar a tradução da matéria do curso
  (o `.md` fica); a página saiu do repositório e **precisa ser apagada no servidor**
  (`/en/news/lip-micropigmentation-course-what-it-is-and-how-to-learn/`). A matéria "Knowledge saves lives too" passou
  a dizer seis cursos. O `mapa-hreflang.json` e o sitemap mudam na regeração.
- **Fica para depois:** `/en/archive/` e `/es/acervo/` continuam gerados (sem link no rodapé; o botão deles leva ao
  `/acervo/` "Em breve"); o título da página de cursos em inglês e espanhol ("Courses at the Brazilian Red Cross")
  ainda nomeia a filial.

## Google Ad Grants: recusa e correções do site (15/10/2026)

O pedido de ativação do Ad Grants foi recusado em 15/10/2026 com a mensagem genérica "o site da organização
não atende aos padrões das políticas para sites do Ad Grants". O cadastro no Google para ONGs está verificado
(organização "Cruz Vermelha Brasileira filial Rio de Janeiro", código 08.560.973/0001-97), então o problema é
só o site. Conferência contra a política (support.google.com/nonprofits/answer/1657899), feita em 15/10:

- **Em ordem:** HTTPS em tudo, sem conteúdo misto (varredura nas páginas principais e no repositório); nenhum
  anúncio de terceiros nem afiliado; CNPJ e endereço na home e em /quem-somos/; páginas institucionais com
  texto próprio; 434 links internos em 81 páginas, nenhum 404 além do `/favicon.ico`; velocidade boa nas
  páginas institucionais (LCP ≈ 1 s em celular com 4G lento emulado) e aceitável na home (1,9 a 3,4 s nas
  medições; o elemento é a foto de fundo do hero, 78 KB, já com preload).
- **O que provavelmente reprovou:** (1) venda em primeiro plano sem dizer como sustenta a missão: faixa
  "inscrição de R$ 99" no topo, primeiro botão para a plataforma da escola, 4 das 12 seções da home e 17 das
  26 perguntas da FAQ sobre cursos pagos, e nenhuma explicação de como esse dinheiro sustenta a filial (a
  política aceita venda limitada "desde que o uso dos lucros seja divulgado"); (2) links de doação para páginas
  com erro 503 (`/en/donate/`) na campanha do agasalho em inglês, na 404 em inglês e em 5 notícias em inglês;
  (3) páginas "em construção" ligadas pela home: transparência sem documentos e acervo "Em breve"; (4) cartão
  do Dia das Crianças (13/10) ainda em "Campanhas ativas".
- **Correções (lista `scripts/publicacao-ad-grants.txt`):** home sem a faixa de venda, hero com a missão e os
  botões "Seja voluntário"/"Conheça a filial", seções institucionais (Institucional, Campanhas, Em ação,
  Transparência) antes das de curso, missão citada do art. 10 do Estatuto da CVB (Decreto 8.885/2016) na
  seção Institucional, meta description nova, FAQ com os grupos "Instituição" e "Voluntariado" primeiro;
  /quem-somos/ com a missão (arts. 10 e 11) e a seção "Como a filial se financia" (art. 75: patrimônio
  "totalmente destinado às ações humanitárias, filantrópicas e para sua subsistência"; arts. 73-74: repasses;
  resultado da escola destinado ao Palácio e às atividades; doações de bens; parcerias; doação em dinheiro
  suspensa desde 25/09/2026); llms.txt com a missão; /dia-das-criancas/ em modo encerrado
  (`ENCERRADA = True` em `scripts/gerar_dia_das_criancas.py`: agradecimento, sem formulário, `noindex`),
  fora da home, da bio, do llms.txt e do sitemap; páginas em inglês sem links para a doação suspensa
  (fontes `traducoes/en/paginas.json` e `traducoes/en/noticias/*.md` alteradas por troca de texto; os geradores
  EN/ES não foram rodados porque hoje trariam o menu novo com rótulos em português: traduzir antes);
  `site/favicon.ico` (ICO com 16, 32, 48 e 64 px a partir do `assets/favicon.png`).
- **Revisão independente (15/10, 23 agentes, 18 achados confirmados, todos corrigidos):** `</div>` órfão da faixa removida (o CSS
  dela ficou de propósito: as páginas geradas copiam o `<style>` da home, e tirá-lo mudaria todas); "desde a década de 1920" no cartão do hero (sem fonte) trocado por "Palácio
  construído entre 1919 e 1923"; o botão da seção "Em ação" apontava para a plataforma da escola e passou a
  apontar para /cursos-gratuitos/; meta description encurtada para 157 caracteres; missão na home com o
  texto literal do art. 10; em /quem-somos/, "Hoje" retirado da lista de fontes, o art. 73 descrito como
  contribuição da filial ao órgão central e a transparência no futuro ("será publicada") enquanto o portal
  não tiver documentos; FAQ com subtítulo na nova ordem e a pergunta de Nova Iguaçu/Cabo Frio no grupo de
  cursos; eyebrow da página encerrada do Dia das Crianças; campanha do agasalho em inglês com "How to take
  part" e dois cartões reais (entrega na sede e doações grandes), botões com destinos distintos (#itens e
  #entregar) e caixa da nota só quando há texto (gerar_ingles.py); wordCount das 5 notícias em inglês;
  linha em branco a mais no llms.txt. O sitemap só sai atualizado depois de publicar (gerar_sitemaps.py lê o
  ar).
- **Respostas do Matheus (15/10):** OK para publicar ("mete marcha") e o texto do financiamento vale como está. O
  domínio `cruzvermelhariodejaneiro.org` está na conta da Unicopag e dele, como gestores que o compraram, não
  no CNPJ da filial; a política do Ad Grants pede que a ONG seja dona do domínio, e o Google pode cobrar isso
  numa nova recusa. Decisão: um documento futuro (termo de cessão/uso do domínio à filial, bem detalhado)
  deixa a situação formalizada; até lá, fica como risco declarado. Ainda depende dele: subir os documentos da
  transparência (estatuto, diretoria, balanço) na Redação, o que resolve a página vazia, e, depois de
  publicar, reenviar o pedido de ativação na conta do Google para ONGs.
- **Publicado em 15/10/2026 (OK do Matheus, "mete marcha"):** o conector da Hostinger pediu nova autorização
  antes; reconectado, a publicação seguiu o roteiro do cabeçalho de `scripts/publicacao-ad-grants.txt`. Cópia
  do ar em `/tmp/no-ar-ad-grants` (13 arquivos, todos idênticos a `18e8a81`; `favicon.ico` era novo, está em
  `novos.txt`), envio dos 14 arquivos por TUS, cache limpo (`hosting_cache_clear-website`), conferência por
  HTTP arquivo por arquivo (os 14 idênticos ao Git, `/favicon.ico` 200 `image/x-icon`, `/dia-das-criancas/`
  com `noindex, follow`, `/doe/`, `/en/donate/` e `/es/donar/` seguem 503). Depois, `gerar_sitemaps.py` lido
  do ar: `/dia-das-criancas/` saiu de `sitemap-paginas.xml` (63 entradas) e os 4 sitemaps foram publicados e
  conferidos. `conferir_links.py` ao vivo: 432 URLs internas em 81 páginas, só as 3 URLs de doação (503)
  com problema, e elas só aparecem nas próprias páginas de doação (que também respondem 503). Credencial TUS
  apagada depois do uso.
- **Reenvio do pedido (Matheus):** na conta do Google para ONGs (google.com/nonprofits), em Produtos → Google
  Ad Grants, pedir a ativação de novo com `https://cruzvermelhariodejaneiro.org`. Antes de reenviar: os
  documentos da transparência no ar (estatuto, diretoria, balanço); a análise do Google leva alguns dias úteis
  e a resposta chega no e-mail da conta (mmatheusmmacedo@gmail.com).
- **Fica como risco conhecido:** `/cursos/` continua redirecionando para a matrícula paga (decisão de 11/10);
  o botão "Plataforma" no cabeçalho e o grupo "Cursos" do menu continuam; a página /acervo/ ainda diz
  "Em breve".

## Canal do YouTube e revisão final do pacote institucional (publicados em 13/10/2026)

- **Canal oficial no YouTube:** https://www.youtube.com/@cruzvermelhariodejaneiro-org (título "CVBRJ", canal
  `UCxe2kWUJkD-tuJaO1lastUA`). Está no `sameAs` do JSON-LD da filial, num cartão da seção de contato da home,
  no ícone do rodapé de todas as páginas em português (ícone `youtube` do Font Awesome Free 6.4.0 em
  `scripts/icones.json`), na resposta "Como falar com..." da FAQ e do chat, no `llms.txt` (redes oficiais) e
  num botão da `/bio/`. As páginas EN/ES não têm ícones de rede no rodapé (nem o Instagram), por isso não
  ganharam o canal. A página `/canais-oficiais/` (Redação) ainda não lista nenhuma rede: precisa de uma
  versão nova lá.
- **O que aconteceu antes:** em 11/10 outra sessão publicou o pacote institucional a partir de `24305b3`
  (sem as correções da revisão final) e, em seguida, a decisão de que a formação gratuita é só para
  voluntários (`94e75be`: cadastro, ficha de entrevista e CBFI; `/cursos-gratuitos/` virou "Formação de
  voluntários"). Esta branch trouxe a `main` por merge (`6e92f92`), manteve essa decisão em todos os
  conflitos e reaplicou por cima as correções da revisão final e o YouTube.
- **Revisão independente antes de publicar (13/10):** 16 achados confirmados e corrigidos (`0d05708`):
  certificados e treinamentos atribuídos à escola também nos cartões de curso da home e nas páginas EN/ES
  de home, cursos, FAQ e reembolso; linha do tempo da história com a admissão na Liga em 17/06/1919;
  tombamento federal "aprovado pelo Conselho Consultivo" também em inglês; transparência descrita como em
  implantação; rótulos únicos nas tabelas roláveis. As páginas EN/ES foram corrigidas por troca de texto,
  sem `gerar_idiomas.py`/`gerar_politicas.py`: esses geradores copiam o CSS e o script do menu da home e
  hoje mudariam o menu das páginas EN/ES (rótulos "Abrir/Fechar menu" em português). Antes de regerar
  EN/ES, traduzir esses rótulos no gerador. (Feito em 19/10/2026: `menu_js()` em `gerar_idiomas.py`.)
- **Publicação:** 36 arquivos de `scripts/publicacao-revisao-youtube.txt`, em 13/10/2026 às 16h46
  (horário de Brasília), depois da cópia do ar em `/tmp/no-ar-revisao` (28 iguais à `main`, o
  `faq-home.json` antigo, que ainda tinha "Como doar", e as 7 páginas acrescentadas depois da revisão, também
  iguais à `main`). Cache limpo; os 36 conferidos por HTTP, idênticos ao Git; navegador sem erro em PT/EN/ES,
  no computador e no celular.

## Matrícula cursos presenciais (página `/matricula-cursos-presenciais/`)

- **O que é**: o atalho de matrícula definido em `docs/briefing-matricula-cursos-presenciais.md`.
  O lead escolhe um dos cursos publicados na escola, vê carga horária, escolaridade, valor do
  curso e a inscrição de R$ 99, e clica em "Fazer matrícula". Sem data de turma, sem conta.
- **Só os cursos da escola**: `scripts/sincronizar_catalogo.py` lê
  `escola.cursoscruzvermelha.org/cursos` e cada página de curso e grava
  `site/matricula-cursos-presenciais/cursos.json`. Curso que a escola tirar do ar sai daqui na
  próxima sincronização. Nada é digitado à mão. Os cursos de `FORA_DO_DOMINIO` (desde 19/10/2026, a
  Micropigmentação Labial) não entram: ficam só na plataforma da escola.
- **Página**: `scripts/gerar_matricula_presencial.py` monta `index.html` com o `<style>`,
  cabeçalho, rodapé, GA4 e Meta Pixel copiados de `site/index.html`, mais dados estruturados
  (BreadcrumbList, ItemList de Course, FAQPage). Não edite o `index.html` gerado à mão: mude o
  gerador ou o `cursos.json` e gere de novo.
- **Imagens**: `scripts/gerar_imagens_matricula.py` baixa a foto de cada curso da escola (campo
  `imagem_url` do `cursos.json`), recorta ao centro em 4:3, como a escola exibe, e grava
  `img/<slug>-480.webp` e `img/<slug>-960.webp` (requer Pillow: `pip install pillow`). As fotos
  verticais de `assets/` não são mais usadas aqui: cortadas em faixa, perdiam o enquadramento.
- **Botão "Fazer matrícula agora"** (único por curso): enquanto o checkout de R$ 99 não existe,
  abre o WhatsApp da secretaria com a mensagem pronta com o nome do curso. Quando o checkout
  entrar, preencha `CHECKOUT_URL` no gerador e gere de novo; o botão passa a levar ao checkout
  com `?curso=<slug>` e as UTMs da visita.
- **Hero (19/09)**: o H1 passou a liderar com o benefício e a marca ("O certificado da Cruz
  Vermelha no seu currículo"), a urgência foi para a linha de apoio ("Garanta sua vaga hoje: a
  inscrição de R$ 99 reserva seu lugar") e o parágrafo lista os cursos e o gesto (escolher, pagar
  por PIX ou cartão, vaga garantida). O H1 anterior era o próprio chamado ("Faça sua matrícula
  agora e garanta sua vaga"), que o Matheus achou fraco como título.
- **Decisões de 18/09 (depois da primeira publicação)**: o topo e o bloco de cada curso focam em
  "faça sua matrícula agora e garanta sua vaga"; a regra "a secretaria confirma horário depois"
  fica só em "Como funciona" e no FAQ; a página não mostra telefone nem WhatsApp da secretaria
  (nem o botão flutuante da home), porque desviavam da matrícula; o link para o curso na
  plataforma da escola fica discreto, no fim do detalhe.
- **Revisão de copy e SEO (18/09)**: título "Matrícula em cursos presenciais no RJ | Cruz Vermelha
  Brasileira"; description corrigida ("garanta"); H1 com linha de apoio com as palavras-chave
  (cursos presenciais, Cruz Vermelha Brasileira, Rio de Janeiro); breadcrumb sem `cursos.html`
  (um botão "Escolher meu curso" no topo foi testado e removido no mesmo dia); `Course` com `image`, `offers` (inscrição e valor do curso) e
  `hasCourseInstance` (presencial, endereço, carga horária); FAQ com formas de pagamento; taglines
  curtas demais da escola trocadas pela primeira frase de "Sobre o curso"; menu sanfona do celular
  corrigido nesta página e, em seguida, na home e em `equipe.html`.
- **Menu**: "Matrícula cursos presenciais" é o item de cursos da barra superior das páginas
  mantidas à mão e do rodapé da home. Desde 18/09 o item "Cursos" (que ia para a plataforma)
  saiu dos menus: a plataforma da escola fica no botão "Plataforma" e nos links dos rodapés.
  `sitemap-paginas.xml` complementa o `sitemap.xml` da Redação; envie os dois no Search Console.
- **Topo e rodapé da home** (18/09): além do item de menu, a home ganhou uma faixa vermelha fina
  acima do cabeçalho (`.faixa-matricula`, texto branco e link em pílula branca: "Cursos presenciais da Cruz Vermelha: inscrição de
  R$ 99 e vaga garantida. Fazer matrícula agora"), visível também no celular sem abrir o menu, e
  a coluna "Sobre" do rodapé ganhou os links "Matrícula cursos presenciais" e "Plataforma da
  escola"; a linha inferior do rodapé já tinha o link. Um botão vermelho na barra superior foi
  testado e descartado no mesmo dia. `equipe.html` tem o mesmo rodapé; a página de matrícula
  herda cabeçalho e rodapé do gerador (sem a faixa).
- **Onde o valor do curso é pago**: na plataforma da escola, não "na escola". A página, o FAQ, o
  passo 3, os dados estruturados e o bloco da home dizem "pago depois, na plataforma da escola".
- **Bloco na home** ("Já escolheu seu curso?", seção `#matricula`, logo após os cursos): um
  `<select>` com os cursos e o botão "Fazer matrícula agora", que leva a
  `/matricula-cursos-presenciais/?curso=<slug>` sem JavaScript (formulário GET). As opções ficam
  entre os marcadores `<!-- matricula:cursos -->` e são reescritas pelo gerador a partir de
  `cursos.json`, então a home acompanha o catálogo.
- **Publicar**: `scripts/publicar_hostinger.sh site/matricula-cursos-presenciais/index.html
  site/matricula-cursos-presenciais/img/*.webp site/index.html site/doacao.html
  site/equipe.html site/campanha-agasalho.html site/sitemap-paginas.xml` e limpar o cache do site.
- **Publicada na Hostinger em 18/09/2026**: `index.html` e `img/*.webp` em
  `public_html/matricula-cursos-presenciais/`, as cinco páginas com o link no menu e
  `sitemap-paginas.xml`, com o cache do site limpo em seguida. No ar em
  `https://cruzvermelhariodejaneiro.org/matricula-cursos-presenciais/`. No mesmo dia saiu a
  segunda versão (copy focada na matrícula, sem telefone da secretaria, fotos da escola em 4:3);
  as 14 fotos antigas (`img/curso-*.webp`) ficaram órfãs no servidor e podem ser apagadas pelo
  hPanel (o script de publicação só envia arquivos).

## Página de matrícula no modelo B: vermelho, fotos reais de aula (05/10/2026)

O Matheus não gostou do visual da página reconstruída ("pelos modelos que me mandou eu ainda não gostei do layout").
Antes de aplicar qualquer coisa, foram feitos **três mockups completos** (A editorial em serifa, B vermelho com foto em
destaque, C saúde clara) e, depois da escolha do B, **seis variantes do banner principal** (foto de fundo com véu,
cartão branco sobre a foto, vermelho com foto emoldurada, panorâmica com painel de preço, e as duas últimas com as
fotos de prática). Ficou o B com o **banner 6**: fundo branco, título, dois botões, endereço, painel de preço ("Inscrição
R$ 99, paga agora, garante a sua vaga" + quatro itens: curso pago depois na escola, PIX ou cartão sem criar conta antes
de pagar, devolução integral em 7 dias, certificado) e, à direita, a foto do instrutor orientando a prática de
desengasgo em bebê. Os mockups e as variantes não estão no repositório (ficaram na sessão).

**O que mudou no gerador** (`scripts/gerar_matricula_presencial.py`): só a camada visual. `CSS_PAGINA` reescrito
(fonte Manrope do Google Fonts, como a home já faz com a Inter; paleta `--vermelho:#cc0000`, `--escuro`, `--cinza`),
bloco `/* Hero */ … /* /Hero */` isolado com `hero_html()`, faixa de quatro marcas abaixo do banner, cartões com foto
de capa + etiqueta de categoria + título sobre véu escuro + carga e requisito + preço em duas linhas + dois botões,
cartão "Turma para empresas e grupos" escuro com foto (ocupa duas colunas no computador), faixa vermelha "Como
funciona", ficha de detalhes com capa e rodapé fixo. `JS_PAGINA`, `turma_dialog()`, textos, FAQ, passos, fatos, JSON-LD,
metadados, eventos e seletores usados pelos testes **não mudaram**. Mudanças de rótulo: eyebrows das seções saíram
(o B só tem no banner), "Requisito:" e "Presencial · Centro do Rio" saíram do cartão (o local segue na ficha), a FAQ
tem "Dúvidas frequentes" como título. Pontos de quebra: 640 (2 colunas), 720 (computador), 768 (grade do banner),
1024 (4 passos), 1200 (3 colunas).

**Fotos reais das aulas (10/2026).** A escola mandou 20 fotos e 7 vídeos pelo WhatsApp. Aproveitadas 9 fotos (as
nítidas e que mostram a aula; vídeos descartados: verticais, 478×850, tremidos). Originais sem EXIF em `site/assets/`
e versões WebP em `site/assets/otim/` (as duas pastas fora do Git; `scripts/otimizar_imagens.py` ganhou as 9
entradas `aula-*`). Na página: banner `aula-engasgo-bebe-instrutor`; capas de Primeiros Socorros Básico
(`aula-manobra-heimlich`), Lei Lucas (`aula-engasgo-bebe`) e Suporte Básico de Vida (`aula-dea-sala`); galeria
(`aula-engasgo-bebe`, `aula-dea-sala`, `aula-manobra-heimlich`, `aula-salao-cruz`). Punção Venosa, Bombeiro Civil,
Cuidador de Idosos e Micropigmentação continuam com as imagens geradas de `img/` até haver foto. Os alunos aparecem
com rosto visível: **confirmar com a escola a autorização de uso de imagem antes de publicar.** Publicação com a
lista `scripts/publicacao-modelo-b.txt` (index + originais + WebP; nada de foto vai pelo Git). **Publicado em 05/10/2026**, com autorização de imagem confirmada pelo Matheus: `conferir_publicacao.sh` (21 arquivos iguais, API e bloqueios ok), página no ar com Manrope, 30 imagens carregando e sem erro de JS em 390 e 1280, `conferir_pixel.js` no ar 15/15. **Ajuste de 05/10, à tarde:** o cartão "Turma para empresas e grupos" e a chamada final "Pronto para começar?" passaram do preto (`--escuro`) para o vermelho da marca, a pedido do Matheus (prévia em `docs/previas/matricula-computador-empresas.png`). Na mesma tarde: **mapa estático da sede** na seção "Onde acontecem as aulas?" (imagem gerada com Leaflet + OpenStreetMap, zoom 17, pino vermelho, salva em `site/assets/mapa-sede.png` e otimizada por `otimizar_imagens.py`; crédito "© colaboradores do OpenStreetMap" na legenda), com a foto da fachada em miniatura; o clique no mapa ou em "Ver no mapa" troca pelo iframe do Google (`mapa_aberto` com `origem`), como antes nada do Google carrega sem clique. E a correção das margens: `.mr p { margin: 0 }` vencia as classes de uma só classe (`.mr-como-nota`, `.mr-endereco`, `.mr-nota-preco`, `.mr-local-nota`…) e colava a nota dos 7 dias nos passos; agora é `:where(.mr) p`, e a nota tem linha separadora. Prévia em `docs/previas/matricula-computador-local.png`; publicação com `scripts/publicacao-vermelho-mapa.txt`.

**Conferido (05/10):** gerador (7 cursos, 1 H1); `conferir_pixel.js --repositorio` 15/15; Playwright em 375, 390,
430, 768, 1024, 1280 e 1440 sem rolagem horizontal e sem erro de JS (filtro, janela dos detalhes, turma, barra fixa,
modo curso, chegada por `#det-`, sem JS); `validar_jsonld.py` 0 erros; `testar_checkout.php` 350/350;
`testar_turmas_integracao.php` 24/24. Primeiro botão de matrícula em 444 px no celular e 530 px no computador.
Altura: 10,7 mil px em 390 (12,7 telas; o banner escolhido e o cabeçalho e rodapé da home somam 2,1 mil) e 7,7 mil em
1280. Não testado: site no ar, Safari e aparelhos reais, leitor de tela. Prévias em `docs/previas/`.

## Página de matrícula reconstruída do zero (05/10/2026)

O Matheus pediu uma versão nova e completa, "mais curta, mais clara, mais institucional, muito melhor no celular,
focada em levar o visitante até a matrícula", com a plataforma da escola (escola.cursoscruzvermelha.org) como
referência, e **sem "próxima turma" nem datas** (não há fonte de dados; o checkout e a escola é que sabem a turma).
O gerador (`scripts/gerar_matricula_presencial.py`) foi reescrito; o checkout, o formulário de turma, o chat, o
rastreamento e os links não mudaram.

**Ordem da página:** topo compacto (eyebrow, h1, frase, quatro marcas ✓, "Ver cursos", endereço e uma foto real do
auditório) → filtro por categoria (Todos, Emergência, Saúde, Formação profissional, Estética) → cursos (7 cartões + o
cartão "Turma para empresas e grupos") → "Aqui você aprende fazendo" (quatro fotos reais da sede, legendas do site) →
"Como funciona" (faixa vermelha, quatro passos, com a regra dos 7 dias) → certificado (uma seção só) → "Mais de um
século de história" (fatos de /historia/, foto de 1917) → local (endereço, "Como chegar", mapa carregado só ao pedir) →
dúvidas (12 perguntas em acordeão, só com respostas confirmadas; idade mínima: "informação em breve") → empresas e
grupos ("Solicitar uma turma" abre a janela do pedido) → chamada final.

**Cartão e ficha:** o cartão traz foto, categoria, nome, frase, carga, requisito, o preço em duas linhas ("Inscrição
R$ 99, paga agora" + "Curso R$ X, pago depois, na escola", PIX ou cartão), "Garantir vaga" (checkout) e "Ver
detalhes". A ficha completa (sobre, o que aprende, para quem, carga, pré-requisito, materiais = "Informação em
breve", local, certificação, dúvidas do curso, botão) fica escondida na página (`.mr-det`, indexável) e é movida para
a janela `#mr-janela` (dialog) ao abrir; volta ao fechar. Sem JavaScript, `#det-<slug>` a mostra por `:target`. Com
`?curso=<slug>` ela abre no topo antes da primeira pintura (modo curso dos anúncios), e o ViewContent sai ao carregar.

**Celular:** cartão compacto (miniatura ao lado do título, preço numa linha, dois botões lado a lado), barra fixa
("Ver cursos"; com um curso em foco, "Garantir minha vaga"), chips roláveis, janelas em tela inteira. **Computador:**
grade de 4 colunas (3 em 1024, 2 no tablet), navegação fixa da página abaixo do cabeçalho (Cursos, Como funciona,
Certificado, Localização, Dúvidas, "Ver cursos") que aparece depois do topo. Primeiro botão de matrícula em 484 px no
celular e 584 px no computador. Altura: 9,5 mil px no celular (11 telas), 6,8 mil no computador.

**Dados num só lugar:** `cursos.json` + `COPY_CURSO`, `BENEFICIO`, `CATEGORIA_DE`; `STATUS_TURMA` (selo "Vagas
abertas", "Últimas vagas", "Turma em formação", "Esgotado", "Nova turma em breve") e `MATERIAIS` ficam vazios até
haver fonte, e nada é impresso. Fotos reais: `FOTO_TOPO`, `FOTOS_AULAS`, `FOTO_HISTORIA`, `FOTO_FACHADA`
(`/assets/otim`, fora do Git). JSON-LD: BreadcrumbList, EducationalOrganization, ItemList de Course e FAQPage.

**Rastreamento:** continuam PageView/ViewContent/SelectContent (Meta, com repasse) e view_item_list, view_item,
select_item, cta_matricula_visto, secao_vista, faq_aberta, chat_atalho, saida_escola, barra_fixa_vista (GA4). Entram
`view_course` (cartão 50% visível, uma vez), `select_course` ("Ver detalhes"), `view_course_details` (ficha aberta),
`click_enroll` (botão de matrícula), `select_category` (chip), `contact_company_training` (abriu o pedido de turma) e
`mapa_aberto`. Não há WhatsApp na página (decisão pendente D5), então `click_whatsapp` não existe. Detalhes em
`docs/rastreamento.md`.

**Revisão adversarial (três revisores + verificação, 05/10):** corrigidos chat, "Veja o certificado" e "Peça uma turma" de
dentro da janela dos detalhes (fechavam atrás do dialog ou soltavam a trava de rolagem); chegada por `#det-<slug>` deixava a
ficha impressa solta ao fechar (`:target`, agora só sem JS, e o hash é limpo); a janela não abre por cima do aviso de
cookies; navegação fixa fora do fluxo (deixava 57 px em branco) e com `scroll-margin-top` nas seções; botão da navegação
com texto branco; barra fixa com nome em duas linhas e subtítulo curto; moldura da ficha no modo curso; copy alinhada à
regra pública da escola ("a entrada na aula é liberada com a matrícula paga"), "sem criar conta **antes de pagar**" e a
pergunta "Preciso criar conta?"; FAQ da turma não formada sem prometer além dos 7 dias; frases do catálogo que prometem
emprego ou renda ficam fora da página e do chat (`EXCLUIR_CATALOGO`); legendas das fotos com o que elas mostram
(formação de voluntários, equipe), não "turma" nem "instrutor". **Achados fora desta página, para tratar à parte:**
`scripts/sincronizar_catalogo.py` não lê mais a escola (zera preço, carga e escolaridade se rodado; **corrigido em
06/11/2026** para o formato novo da escola: página por nome do curso, carga e escolaridade nos "chips", id do curso na
imagem de compartilhamento, e curso com taxa de inscrição diferente da do checkout fica de fora com aviso); `faq-home.json`
descreve o fluxo antigo (secretaria confirma em 3 dias úteis) e cita R$ 100 de matrícula da escola (a escola cobra R$ 99
nos cartões e diz R$ 100 no passo 02); o aviso de cookies cobre 58% da primeira tela em 375×667; o cinza `--muted` do
cabeçalho e rodapé da home tem contraste abaixo de 4,5:1 em 12–13 px.

**Conferido:** Playwright em 375, 390, 430, 768, 1024, 1280 e 1440 (sem rolagem horizontal, sem erro de JS; filtro,
janela dos detalhes com Esc/X/fora e foco de volta, janela da turma, barra fixa, navegação, modo curso),
`conferir_pixel.js --repositorio` (15/15, com o passo "abrir um curso" trocado para a janela), `validar_jsonld.py`,
`testar_checkout.php` (350) e `testar_turmas_integracao.php` (24).

## Certificado de amostra, copy por curso e recuperação do lead (04/10/2026)

O Matheus mandou o modelo do certificado (Punção Venosa, em PDF, com nome e CPF de uma pessoa) e pediu: revisar a
copy de cada curso para a conversão e usar o certificado na página e na recuperação do lead, reforçando o peso da
Cruz Vermelha. **O PDF não entra no repositório nem no site.**

- **Certificado de amostra** (`scripts/gerar_certificado_modelo.py`): a frente do modelo, com a área do aluno
  apagada (`scripts/certificado/fundo-certificado.png`, sem dado pessoal), recebe "Seu nome aqui", CPF
  000.000.000-00, o curso e a carga horária do `cursos.json`, só o cargo na assinatura e a marca "MODELO". Saída:
  `img/certificado-<slug>-640.webp`, `-1200.webp` (página) e `-email.jpg` (e-mail não abre WebP).
- **Na página:** o certificado no topo (computador), na ficha de cada curso (modo `?curso=`, no lugar da foto), nos
  detalhes do cartão e na seção "Depois da inscrição", com as frases com fonte: "reconhecida nacional e
  internacionalmente pela tradição em formação humanitária" (faq-home, FAQ do Bombeiro Civil) e "Sociedade Nacional,
  no Brasil, do Movimento Internacional da Cruz Vermelha e do Crescente Vermelho" (/historia/). **"Ampla aceitação no
  mercado" ficou de fora:** não há dado que sustente. Vale o mesmo para MEC, emprego e renda.
- **Copy por curso** (`COPY_CURSO` e `BENEFICIO` no gerador): título e promessa da ficha antes do botão; "O que você
  aprende" (3 itens), "Para quem" e a objeção principal depois dele; "aprende" e "para quem" abrem também os
  detalhes do cartão. Cada frase foi conferida contra o `cursos.json` e a `faq-home.json` por uma segunda leitura
  adversarial: saíram "vale em todo o país" (Bombeiro Civil), a lista de locais de trabalho (Cuidador de Idosos) e
  "Vou conseguir aprender? Sim" (sem base). O primeiro botão do modo curso no celular ficou em 666 px no pior caso
  (Bombeiro Civil, que tem a observação da homologação).
- **E-mail do PIX aberto** (sai quando o código é gerado): o passo 2 agora segue a configuração da escola (com a
  matrícula automática, "Sua matrícula entra na turma"; sem ela, "A secretaria confirma turma e horário"), entra o
  passo "Você conclui e recebe o certificado" e o bloco do certificado do curso.
- **Lembrete único do PIX** (`api/lib/recuperacao.php`, rodado pelo `api/lembretes.php` de hora em hora): a quem
  gerou o PIX há 2 a 20 horas e não pagou. A pessoa é o e-mail ou o CPF (quem corrige o e-mail digitado errado e
  paga não recebe "falta o PIX" no endereço velho). Só a inscrição pendente mais recente (um cartão recusado depois
  não cancela o lembrete do PIX), nunca se a pessoa já pagou o curso, um lembrete por pessoa e curso (o registro
  `email_pix_lembrete` ou `email_pix_lembrete_falhou` trava o próximo), no máximo 20 por rodada. Antes de mandar,
  consulta a Unicopag: se a consulta falha ou vem um status desconhecido, não manda (tenta na hora seguinte); se está
  pago, aplica o pagamento. O texto de desistência é só o dos 7 dias, depois de pagar: antes do pagamento a vaga não
  está reservada. Assunto "Sua inscrição em
  <curso> continua aberta: falta só o PIX", com o certificado antes do botão e `utm_campaign=pix-lembrete`.
  Teste: `scripts/testar_recuperacao_integracao.php` (banco local).
- **Tela do PIX** (checkout e pendente, `static/checkout.js`): o certificado do curso abaixo do código.
- **Criativos de remarketing** (`scripts/gerar_criativos_certificado.py` → `docs/criativos/`): feed 1080×1080 e
  stories 1080×1920 de Punção Venosa e Primeiros Socorros Básico, "Coloque o seu nome neste certificado.", com
  "Imagem de modelo" e o preço inteiro (inscrição agora + curso depois, nunca só os R$ 99). Público sugerido: quem viu a página de matrícula ou iniciou o checkout nos últimos 14 dias e
  não comprou.

**Revisão adversarial (três revisores, cada achado conferido):** além do que está acima, entraram "Inclui Lei Lucas."
de volta no comparador, a caixa "O que você aprende" em linha cheia nos detalhes (no computador ela empurrava as
dúvidas para baixo), o certificado do topo com `loading="lazy"` (ele fica escondido no celular e no modo curso), a
troca de certificado no JS só para curso com imagem (`data-cert`), a pergunta da objeção do Lei Lucas sem perguntar se
o curso "serve para a Lei Lucas da minha escola", a do Bombeiro Civil sem fechar o custo total (com o parcelamento), o
passo 3 do e-mail do PIX sem "quando a turma estiver confirmada" com a matrícula automática, e a ordem de publicação
(recuperacao.php e lib.php antes do email.php). Saiu da seção do certificado a linha "assinado pela Coordenação, com o
conteúdo no verso": só foi vista no modelo de Punção Venosa.

**Publicado na Hostinger em 04/10/2026, 21h08** (com o redesenho da página, que ainda não estava no ar), pela lista
`scripts/publicacao-certificado.txt`, com o cache limpo em seguida. Conferido no ar: `conferir_publicacao.sh` (62
itens: estáticos iguais ao repositório, API respondendo, configuração e módulos bloqueados), `conferir_pixel.js` no
site real e o navegador no celular e no computador (primeiro botão em 592 px no celular e 756 px no computador,
certificados carregando, nenhum erro de JS). Desfazer: `scripts/desfazer_publicacao.sh f47323c
scripts/publicacao-certificado.txt`.

**Ajustes de layout no celular (publicados em 04/10/2026, 23h00):** o Matheus achou a página confusa no celular. Entraram o
formulário de turma numa janela (dialog: tela inteira no celular, centrada no computador; no link de anúncio abre depois
do aviso de cookies), os itens das turmas e o "Inglês (English)" sem quebrar em colunas, o certificado citado uma vez por
bloco (fora das promessas, das objeções, dos detalhes do cartão e da faixa "Quem dá o curso"), os ícones da seção do
certificado (não apareciam), o benefício do cartão sem reticências, dúvidas e comparador com +/−, passos em lista única,
garantia sem o selo repetido e um botão "Escolher meu curso" no fim das dúvidas. Na mesma publicação, as utm_* do anúncio
nos links da escola (PR #56, portado para o gerador novo). Lista: `scripts/publicacao-layout-celular.txt`.

**Catálogo em grade única (05/10/2026):** os cursos saíam em grupos de 4, 2 e 1 numa grade de 3 colunas, com
cartões soltos e buracos no computador. Agora é uma grade só (4 colunas no computador, 2 no tablet, lista no celular),
com foto de capa e o grupo como etiqueta, o comparador entre as duas linhas e, no 8º lugar, o cartão "Turma para
empresas e grupos", que abre a janela da turma. Aberto, o cartão ocupa a linha com preço e botão lado a lado. O topo do
computador ficou mais baixo para o primeiro botão caber em 1366×768 (759 px).

**Para o responsável decidir:** a observação "Inclui Lei Lucas." do Primeiros Socorros Básico (no `cursos.json`) é
ambígua ao lado do curso Lei Lucas; o verso do certificado ("registro em livro", "válido por 2 anos") não foi usado
até alguém confirmar; e se o mesmo modelo vale para todos os cursos.

## Página de matrícula: redesenho para conversão (04/10/2026)

O Matheus pediu a página "focada em conversão". O diagnóstico no navegador mostrou o problema na ordem, não no
peso da página:

- **Botão longe:** o primeiro botão de matrícula ficava 2 telas abaixo no celular.
- **Comprimento:** a página tinha 12,1 telas.
- **Chegada pelo anúncio:** quem chegava de um anúncio com `?curso=` via o topo genérico, e nenhum `ViewContent`
  saía ao carregar.
- **Vazamento para a escola:** 11 links levavam à plataforma da escola, sem medição. As vendas de 03/10 caíram lá
  (`docs/rastreamento.md`).
- **Turmas:** a seção ocupava 29% da página, com o formulário sempre aberto.

A especificação completa (diagnóstico, três propostas, julgamento e decisões) está em
[`docs/redesenho-matricula-2026-10.md`](docs/redesenho-matricula-2026-10.md), com o que foi implementado diferente
dela no topo.

**O que mudou, de cima para baixo:**

- **Topo curto, sem botão-âncora:** o primeiro botão da página leva ao checkout de um curso. O botão "Escolher meu
  curso" do topo, que foi testado e removido em 18/09, não volta.
- **Modo curso (`?curso=<slug>`):** um script no `<head>` marca `<html data-curso>` antes da primeira pintura, e a
  ficha daquele curso aparece por CSS. São 7 fichas pré-geradas, sem `id` e fora do JSON-LD. O `ViewContent` e o
  `view_item` saem ao carregar, uma vez, e só com consentimento. `#curso-<slug>` abre os detalhes do cartão.
- **Catálogo em cartões:** cada cartão tem miniatura, carga horária e escolaridade, uma linha de benefício tirada
  do `cursos.json`, "Inscrição R$ 99 + R$ X do curso, depois" e o botão "Fazer matrícula".
  - "Ver detalhes e dúvidas" abre a foto, o "Sobre", a FAQ do curso, o preço completo, o botão, o atalho do chat e
    "Peça uma turma".
  - O comparador dos três cursos de primeiros socorros fecha o grupo "Emergência e vida".
- **"O que acontece depois que você paga":** vem logo depois do catálogo, com a garantia dos 7 dias no texto
  literal de `/reembolso/`.
- **"Quem dá o curso":** só fatos de `/historia/` e da FAQ da home.
- **FAQ reescrita:** "Os R$ 99 são o valor do curso?" vem primeiro, e o único link para a escola no corpo da
  página fica nela. Embaixo, o botão final, que muda para o curso em foco.
- **Turmas para grupos:** viraram uma faixa compacta no fim, com o formulário recolhido. Ele abre no botão "Pedir
  turma para grupo", nos links dos cursos e com `?turma=1`. Os dados pessoais só aparecem quando o pedido é
  possível.
- **Barra fixa no celular:** aparece com um curso em foco, nenhum botão de matrícula na tela e fora da seção de
  turmas e do rodapé.
- **Chat:** o botão ficou branco, para o vermelho forte ficar só nos botões de matrícula. No celular vira um
  círculo, e ele some enquanto um botão de matrícula passa por baixo dele. É CSS local: `chat.js` e `chat.css` não
  mudam.
- **Aviso de cookies:** muda só o espaçamento no celular, também por CSS local. O texto e a REVISAO não mudam.

**Links para a escola:** ficam 4 de 11: "Plataforma" no cabeçalho, 1 na FAQ e 2 no rodapé. Todos levam
`utm_source=cruzvermelhariodejaneiro&utm_medium=matricula&utm_content=<lugar>` e disparam `saida_escola` (GA4) e
`SaidaEscola` (Pixel, `trackCustom`).

**Medição:** a tabela está em `docs/rastreamento.md`, seção "Página de matrícula (04/10/2026)". Os eventos são:

- `view_item_list`;
- `cta_matricula_visto`;
- `select_item`, com `local` e `modo`;
- `barra_fixa_vista`;
- `faq_aberta`;
- `secao_vista`;
- `chat_atalho`;
- `saida_escola`/`SaidaEscola`;
- `turma_abrir`, com a `origem`;
- o `ViewContent`, no modo curso e ao abrir detalhes.

Os botões levam `via=<lugar>` no endereço do checkout, que aparece no `page_location` do `begin_checkout`.

**Medidas:** feitas localmente, com o logo e as fotos do ar.

| | Antes | Depois |
| --- | --- | --- |
| 1º botão de checkout, celular 390×844 | 2.535 px (2 telas abaixo) | 571 px |
| 1º botão, modo curso (`?curso=`), celular | 1,84 a 2,1 telas | 570 px |
| 1º botão, computador 1280×800 | cerca de 1.660 px | 774 px |
| Comprimento, celular | 12,1 telas | 7,5 com o rodapé (6,5 sem) |
| Comprimento, computador | 6,9 telas | 6,3 |

**Travas no gerador:**

- recusa gerar com `[INSERIR`, `[CONFIRMAR` ou `[DECIDIR` na página, ou com mais de um `<h1>`;
- `MOSTRAR_TOTAL` e `GARANTIA_APOS_7_DIAS` ficam desligados até as decisões D1 e D3;
- `ESCOLA_MATRICULA_AUTOMATICA` está ligada, porque `config-escola.php` existe no servidor (responde 403, e não 404).

**Prova social:** nenhuma foi inventada. O dicionário `PROVA` está vazio até haver dado real e autorizado.

**Decisões do dono** (seção 8 da especificação):

- D1: os R$ 99 quitam a inscrição de R$ 100 da escola? Se sim, liga o total.
- D3: a matrícula automática numa turma com data já conta como "turma confirmada" para o reembolso?
- D5: WhatsApp no formulário de turmas.
- D2: o desenho dos links para a escola. Reavaliar com 4 semanas de `saida_escola`.

**Testes:**

- `scripts/conferir_pixel.js --repositorio`: 15 cenários certos. Os 3 novos são do modo curso: aceitou (`ViewContent`
  com o mesmo id no repasse), sem escolher e rejeitou (nada vai para a Meta).
- `php scripts/testar_checkout.php`: 350 testes.
- O JSON-LD valida sem erro.
- O formulário de turmas foi testado no Chromium, no celular: abre fechado, o link do curso já preenche, a
  matrícula na hora aparece sem os dados pessoais, e a lista em inglês foi enviada ao banco local.
- Capturas no computador e no celular.

**Publicar** (depois do OK do Matheus): `scripts/publicar_hostinger.sh site/matricula-cursos-presenciais/static/turmas.js
site/matricula-cursos-presenciais/index.html`, limpar o cache e rodar `scripts/conferir_publicacao.sh` e
`NODE_PATH=$(npm root -g) node scripts/conferir_pixel.js`. Desfazer: republicar as duas versões anteriores do Git.

## Checkout da inscrição (`/matricula-cursos-presenciais/checkout/`)

Construído e publicado em 18/09/2026. É a alternativa da seção 17 do briefing: backend em **PHP 8.3 + MySQL na própria Hostinger**, no
mesmo domínio (sem CORS, sem Vercel, sem Supabase), reaproveitando o contrato da Unicopag
validado no projeto da Punção Venosa.

- **Páginas** (geradas por `scripts/gerar_checkout.py`, com cabeçalho, rodapé, CSS, GA4 e Pixel da
  home; todas `noindex`): `checkout/` (dados do aluno + PIX ou cartão + opção de cobrir os custos
  de processamento), `pendente/` (PIX de novo, acompanhamento), `parabens/` (pago + acesso).
  O botão "Fazer matrícula agora" da página de matrícula leva a `checkout/?curso=<slug>` com as UTMs.
- **Backend** em `site/matricula-cursos-presenciais/api/` (reorganizado em 18/09, à noite):
  `info.php` (preços e custos por método), `pagamentos.php` (cria a cobrança na Unicopag; PIX
  pendente do mesmo CPF/curso/valor é reaproveitado; cartão passa em claro e nunca é gravado),
  `status.php` (estado por token; enquanto pendente reconsulta a Unicopag a cada 6 s),
  `webhook.php` (postback: só o hash é usado, o status vem da reconsulta). `lib.php` é só o
  bootstrap (erros nunca vão para a tela; tratador global responde JSON 500/503) e carrega os
  módulos de `api/lib/`: `config.php` (configuração, catálogo, preços), `http.php` (respostas,
  guardas da requisição, validações), `db.php` (PDO, tabelas `mcp_inscricoes` e `mcp_eventos`
  criadas sozinhas, freios), `unicopag.php` (cliente, tradução de status e a porta única de
  mudança de status, com transições atômicas no SQL), `escola.php` (API da escola),
  `email.php` (Resend com fallback em `mail()`), `publico.php` (o que as páginas podem ver).
- **Design (19/09)**: topo com as três etapas da matrícula (curso escolhido, pagamento,
  confirmação da turma; a tela Parabéns marca a terceira), formulário em três blocos numerados
  (Curso, Seus dados, Pagamento) com a ficha do curso em etiquetas (carga horária, escolaridade,
  endereço), formas de pagamento em cartões com ícone, opção de custos em cartão com o valor à
  direita, faixa de confiança sob o botão (pagamento seguro, estorno, certificado) e resumo com a
  foto do curso, total em destaque e o que a inscrição garante. No celular o resumo vira uma faixa
  compacta acima do formulário. Nome, foto e ficha de cada curso vão embutidos na página (JSON
  gerado do `cursos.json`), então o resumo aparece antes de a API responder.
- **Front-end**: CSS e JS do checkout ficam em `site/matricula-cursos-presenciais/static/`
  (`checkout.css`, `checkout.js`, um arquivo para as três telas, escolhidas por
  `<body data-tela>`); as páginas os referenciam com hash do conteúdo na URL (`?v=`), e a pasta
  manda `Cache-Control: immutable`. Validação local espelha a do servidor (CPF, Luhn do cartão,
  telefone), com mensagens ligadas ao campo (`aria-live`, foco no campo errado).
- **Testes automatizados**: `php scripts/testar_checkout.php` roda 59 verificações das funções
  puras (CPF, Luhn, telefone, preços e custos, tradução de status, tokens, mensagens da Unicopag,
  visão pública sem CPF/hash/IP) sem banco, rede ou segredos.
- **Dados mínimos**: nome, CPF, e-mail e WhatsApp. A Unicopag exige `customer.document` (testado:
  sem ele a API responde 422), mas **não exige que seja um CPF** — ver "O que a Unicopag valida no
  documento", abaixo. A trava de CPF é nossa.
- **Custos de processamento**: checkbox opcional; valor por método em `config.php`. Decisão de
  18/09: **5% em todos os métodos** (média de PIX, cartão e checkout), sem parcela fixa: R$ 4,95
  sobre R$ 99. Para referência, o PIX medido pela API em 18/09 custou 1,00% + R$ 1,48.
- **Contribuição para a divulgação** (07/10/2026): segundo checkbox opcional, R$ 14,90 em teste. Ver a seção
  própria, logo abaixo.
- **Pós-pagamento**: e-mail ao aluno pelo Resend, remetente
  `matricula@info.cruzvermelhariodejaneiro.org` (domínio verificado; sem `RESEND_API_KEY` cairia
  no `mail()` da Hostinger) e aviso à secretaria (`EMAIL_SECRETARIA`). Com `ESCOLA_API_URL` configurada, chama a
  API da escola (contrato da seção 8.2 do briefing), guarda o acesso devolvido e mostra usuário,
  link ou senha temporária na tela Parabéns e no e-mail (versão A); sem API, tela e e-mail dizem
  que a secretaria fecha turma e horário pelo WhatsApp em até 2 dias úteis (versão B). Retentativa
  automática da escola (até 5, 1 por minuto) enquanto o aluno estiver na tela.
- **Segredos**: `api/config.php` só existe no servidor (está no `.gitignore`); modelo em
  `api/config.example.php`. `.htaccess` nega acesso direto a `config.php`, `lib.php`, ao modelo e
  à pasta `api/lib/` inteira (conferido ao vivo: 403). Banco: `u448697994_matricula` (criado pela
  API da Hostinger em 18/09).
- **Segurança (revisão de 18/09)**: `display_errors` da Hostinger vem ligado por padrão e o
  bootstrap desliga (nenhum aviso do PHP vaza caminho ou SQL); `pagamentos.php` só aceita POST
  com `Content-Type: application/json` vindo do próprio site (`Origin`/`Sec-Fetch-Site`; outro
  site recebe 403), corpo até 64 KB (413 acima), campo armadilha escondido contra robôs
  (preenchido = 422 sem chamar a Unicopag) e freios por IP (12 em 10 min), CPF e e-mail (6 por
  hora cada); tokens de 160 bits aleatórios; cartão validado (Luhn, validade) e descartado após
  a chamada; a resposta pública nunca leva CPF, hash, IP, telefone nem número de cartão; SQL só
  com prepared statements e nomes de coluna fixados no código; chamadas externas só em HTTPS;
  `.htaccess` da pasta manda `X-Frame-Options`, `Referrer-Policy`, `X-Content-Type-Options`,
  `Permissions-Policy` e uma CSP mínima (`frame-ancestors`, `base-uri`, `object-src`). **Não
  feito de propósito**: CSP completa (GA4 e Meta Pixel injetam scripts e conexões que uma
  política estrita quebraria em silêncio) e criptografia do CPF no banco (a secretaria precisa
  lê-lo; o banco só é alcançável de dentro da Hostinger).
- **Publicar** (na ordem): `scripts/publicar_hostinger.sh site/matricula-cursos-presenciais/cursos.json
  site/matricula-cursos-presenciais/api/lib/.htaccess site/matricula-cursos-presenciais/api/lib/*.php
  site/matricula-cursos-presenciais/api/.htaccess site/matricula-cursos-presenciais/api/*.php
  site/matricula-cursos-presenciais/.htaccess site/matricula-cursos-presenciais/static/.htaccess
  site/matricula-cursos-presenciais/static/checkout.css site/matricula-cursos-presenciais/static/checkout.js
  site/matricula-cursos-presenciais/checkout/index.html site/matricula-cursos-presenciais/pendente/index.html
  site/matricula-cursos-presenciais/parabens/index.html` (o `cursos.json` precisa estar no servidor:
  é o catálogo que a API valida; os módulos de `lib/` vão antes de `lib.php` e dos endpoints),
  subir `config.php` preenchido para `public_html/matricula-cursos-presenciais/api/`, testar com
  `PRECO_TESTE_CENTAVOS` (ex.: 100), remover o teste e só então publicar
  `site/matricula-cursos-presenciais/index.html` (botões apontando para o checkout) e limpar o cache.
- **Testes feitos em 18/09**: chave válida (`/public/v1/balance`); PIX de R$ 1 e R$ 99 criados direto
  na API (não pagos, expiram em 24 h); no servidor, com `PRECO_TESTE_CENTAVOS=100`: `info.php`,
  criação de PIX pelo `pagamentos.php` (R$ 1 + R$ 1,49 de custos), `status.php`, reaproveitamento
  do PIX pendente, validações de CPF e cartão, postback com hash desconhecido e sem hash; no
  navegador real: formulário, QR code, copia-e-cola, tela pendente, redirecionamento da tela
  Parabéns sem pagamento e checkout no celular. O preço de teste foi removido em seguida e o
  botão "Fazer matrícula agora" da página de matrícula passou a levar ao checkout. Depois da
  reorganização (18/09, à noite), repetido ao vivo com `PRECO_TESTE_CENTAVOS=100`: arquivos
  internos negados (403), cabeçalhos de segurança presentes, origem estranha (403), armadilha
  (422), token inválido (404), postback desconhecido (200 ignorado), PIX de R$ 1,05 criado,
  status e reaproveitamento pelo mesmo token, e no navegador: formulário com a linha de custos
  aparecendo só quando marcada (corrigido o `hidden` que o CSS ignorava), QR code, copiar
  código, tela pendente e celular. Preço de teste removido em seguida. **Não testado**:
  pagamento confirmado de verdade (PIX pago ou cartão aprovado), e-mails e postback real, que só
  acontecem com um pagamento real; primeiro pagamento merece acompanhamento na tabela `mcp_eventos`.

## Recuperação por WhatsApp (30/10/2026)

Pedido do Matheus: não perder os leads que já deixaram o contato. Substitui a primeira versão do mesmo dia (lista
manual com wa.me, planilha e convite para outro curso), que saiu inteira. **Situação: construído e testado só na
máquina; NADA foi publicado.**

- **O que faz**: três mensagens **automáticas** de WhatsApp, enviadas pela Kapso no número dedicado. O modelo é
  escolhido **por pessoa** (`mcp_rw_modelo`) e gravado na linha (coluna `modelo`):
  - 1ª: `rec_inscricao_1_v2` (UTILITY; o `rec_inscricao_1` antigo foi reclassificado pela Meta como Marketing e saiu
    de uso); 2ª: `rec_inscricao_2`; 3ª: `rec_inscricao_3`. Todos pt_BR, `{{1}}` = primeiro nome, `{{2}}` = curso, botão
    de URL `https://cruzvermelhariodejaneiro.org/{{1}}` com o **link curto** do checkout do curso (ou da página geral quando
    não há curso): `matricula-cursos-presenciais/api/ir.php/w/<slug>/rec<etapa>/<token>`, que redireciona para o checkout
    com `utm_source=whatsapp&utm_medium=recuperacao&utm_campaign=rec<etapa>` (até 31/10/2026 a variável levava a query
    direto; veja "Correções de 01/11/2026" abaixo);
  - **3ª com cupom**: quem quer `primeiros-socorros-basico`, enquanto o cupom `NOV15` vale para ele (`mcp_cupom` sem
    erro e `mcp_cupom_restantes` > 0) **e** há turma aberta (`mcp_turma_aberta`), recebe o `ps_cupom_oferta`
    (MARKETING): `{{1}}` = primeiro nome, `{{2}}` = `NOV15`, `{{3}}` = a data da turma ("terça-feira, 17/11"); botão
    de URL (índice 0) com o link curto `…/api/ir.php/w/primeiros-socorros-basico/rec3cupom/<token>`, que leva a
    `checkout/?curso=primeiros-socorros-basico&via=agenda&cupom=NOV15&…&utm_campaign=rec3cupom`, e resposta rápida "Não
    tenho interesse" (índice 1). Outro curso, cupom esgotado ou encerrado, ou sem turma: a 3ª
    continua `rec_inscricao_3`. A oferta é decidida uma vez por rodada (`mcp_rw_oferta_cupom`; erro ao ler = sem cupom).

  O painel `api/recuperacao.php` só acompanha.
- **Quem entra**: no checkout do site, inscrições pendente/expirado/recusado dos últimos **90 dias** (eram 10 até 30/10/2026: só 3 pessoas cabiam; o levantamento achou 21 desde agosto); na plataforma da
  escola, `"Usuario"` ALUNO criado nos últimos 90 dias sem matrícula paga (só a conta, ou matrícula sem pagar), lido
  pelo PostgREST com `ESCOLA_API_TOKEN` (paginado, 10 s no máximo). Uma pessoa junta os dois sistemas por CPF, e-mail
  (minúsculo) ou celular (`mcp_whatsapp_numero`). **Sai** quem pagou qualquer coisa em qualquer sistema (site: pago ou
  estornado, de qualquer época; escola: taxa confirmada ou PAGO/PARCELADO), quem não tem celular válido, quem está em
  `mcp_avisos_bloqueios` (WhatsApp), CPFs de `TESTE_CPFS` e cursos com "teste"/"dev". Curso e nome: os da tentativa
  mais recente ("nossos cursos" para quem só criou a conta na escola).
- **Régua** (revista depois de um benchmarking, 30/10/2026): 1ª com **1 h** da âncora (o cadastro ou tentativa mais
  recente; era 3 h), 2ª com 24 h e 3ª com 72 h, cada uma só se a anterior saiu, e com no mínimo 21 h / 48 h desde a
  anterior (`MCP_RW_INTERVALOS`, os mesmos de antes; sem isso, no primeiro dia no ar, quem se cadastrou há uma semana
  receberia as três em três horas). Só das **8h às 20h** de Brasília (conferido antes de cada envio, não só no começo
  da rodada); no máximo **40 por rodada** e **200 em 24 h** (o número dedicado tem 250 por dia). Antes de cada envio, a
  pessoa é conferida de novo no banco do site (pagou? bloqueou algum dos celulares dela? respondeu "não quero"?). Nenhuma
  etapa se repete: `UNIQUE(pessoa_chave, etapa)` em `mcp_recuperacao_whatsapp`, e as etapas da pessoa são procuradas
  por todas as chaves dela (coluna `chaves`), também quando a escola está fora e só o lado do site aparece. Roda na
  rotina de hora em hora (`api/lembretes.php`). **Escola fora do ar**: seguem só os cadastros do site e os importados
  (decisão do responsável em 31/10/2026, com a escola respondendo 403; risco aceito: lembrar quem pagou só na escola). **Só gasta a etapa** o erro que é de quem recebe (número sem WhatsApp, 131026 e
  parecidos); Kapso fora, modelo não aprovado ou pausado e limite da Meta (130429, 131048) param a rodada e tentam de novo
  na hora seguinte (desde 01/11/2026, um erro que pode ser só de uma mensagem — parâmetro recusado, 131056 — deixa só essa
  pessoa para a rodada seguinte e a fila anda; veja "Correções de 01/11/2026"), e um modelo que a Meta não mostra como aprovado nem é tentado (vale
  o modelo escolhido para cada pessoa: um `ps_cupom_oferta` pendente segura só quem receberia o cupom). Um 5xx do
  gateway ou conexão caída no meio contam como enviados (podem ter saído; nunca repete) e param a rodada.
- **Grupo de controle** (`MCP_RW_CONTROLE_PCT = 10`): a pessoa cujo HMAC da chave principal tem o 1º byte múltiplo
  de 10 (cerca de 10%) **nunca recebe mensagem**. Quando a 1ª dela ficaria devida (mesma reconferência e o modelo da 1ª
  aprovado, para começar a contar no mesmo ponto de quem recebe), a rodada grava só uma linha etapa 0 com status
  `controle`, sem chamar a Kapso e sem contar nos tetos. Depois da primeira linha gravada vale o banco (etapa 0 =
  controle para sempre; quem já recebeu nunca vira controle). É o único jeito de saber quanto a mensagem recupera de
  verdade: parte de quem recebe pagaria de qualquer jeito.
- **Respostas**: `api/kapso-webhook.php` (assinatura HMAC-SHA256 do corpo em `X-Webhook-Signature`, segredo
  `kapso_webhook` de `mcp_chaves`; sem ela, 401) grava entregue/lida pelo wamid; "Não tenho interesse" (o botão do
  `rec_inscricao_3` e do `ps_cupom_oferta`), SAIR, PARAR ou STOP bloqueiam o WhatsApp (origem `recuperacao`), mesmo que a Kapso reentregue
  dias depois; qualquer outra resposta fica no painel para a secretaria. O painel só diz "Ligado" quando o webhook da
  Kapso tem o segredo do site e os quatro eventos; senão mostra "Desacertado" e o botão, que acerta.
- **Painel** (`api/recuperacao.php`, sessão do Portal; sem sessão só o link de entrada; noindex, no-store, sem
  JavaScript): situação (chave, número, os **4 modelos** usados — `rec_inscricao_1_v2`, `rec_inscricao_2`,
  `rec_inscricao_3`, `ps_cupom_oferta` — lidos da Meta com cache de 10 min, se o cupom está valendo, webhook, escola),
  números (no fluxo, enviadas por etapa, entregues e lidas, responderam, não querem, **recuperadas** = pagaram em
  qualquer sistema depois da 1ª mensagem, e a taxa), e as métricas novas, só com números:
  - **recuperação por mensagem**: das recuperadas, a última mensagem enviada antes do pagamento (1ª, 2ª ou 3ª, e por
    modelo), e, no checkout do site, os pagamentos com `utm_campaign` `rec1`/`rec2`/`rec3`/`rec3cupom` ("pelo link
    da mensagem"; a escola não guarda a campanha);
  - **tempo até pagar**: mediana de horas entre a 1ª mensagem e o pagamento, nas recuperadas;
  - **grupo de controle × quem recebeu**: pessoas, quantas pagaram depois da linha etapa 0 / da 1ª mensagem, a taxa de
    cada grupo e a diferença em pontos percentuais ("efeito estimado da mensagem"), com a nota de que só tem valor
    estatístico com dezenas de pessoas em cada grupo.

  Depois: por origem e por curso, últimos 14 dias, o **próximo disparo** agrupado por modelo (selo de aprovação e
  prévia do modelo escolhido para cada pessoa; o grupo de controle não aparece) e a lista das pessoas no fluxo
  (celular mascarado, etapa, próxima mensagem e modelo, ou "Grupo de controle", respostas), 50 por página. Única ação: "Ligar o recebimento de
  respostas", que cria o webhook na Kapso com o segredo do site.
- **Configuração**: `WHATSAPP_KAPSO_CHAVE` e `WHATSAPP_KAPSO_NUMERO_ID` em `api/config-whatsapp.php` (só no servidor;
  modelo em `config.example.php`). Sem as duas, nada sai e o painel diz o que falta. A chave nunca vai para log, erro,
  painel nem banco. **Cuidado ao editar**: esse arquivo já guarda as chaves `WHATSAPP_EVOLUTION_*` e `WHATSAPP_CLOUD_*`
  dos avisos, e um erro de sintaxe nele (vírgula ou aspa faltando) faz o `lib/config.php` ignorar o arquivo **inteiro**
  (só registra `config-whatsapp.php ignorado` no `error_log`): os avisos e lembretes por WhatsApp que já estão no ar
  param em silêncio. Acrescente as duas linhas **dentro** do `return [ ... ];` que já existe, cada uma terminando em
  vírgula:

  ```php
      'WHATSAPP_KAPSO_CHAVE' => 'a chave da Kapso',
      'WHATSAPP_KAPSO_NUMERO_ID' => 'o id do número na Kapso',
  ];
  ```

  Se o arquivo ainda não existir, ele é só `<?php return [ ... ];` com essas duas linhas. Logo depois, confira: rode
  `php -l api/config-whatsapp.php` pelo terminal da Hostinger (se houver acesso) e abra o painel `api/recuperacao.php`,
  que precisa mostrar "Ok" em Chave e em Número; mande também um aviso de teste pelo Portal para ver que o WhatsApp
  antigo continua saindo.
- **Banco**: `mcp_recuperacao_whatsapp` (migração do `db.php`, `MCP_DB_VERSAO` nova), só com HMAC (nem CPF nem
  telefone em claro). Na régua nova, a mesma migração acrescenta a coluna `modelo VARCHAR(40) NULL` (linhas antigas
  ficam nulas e eram `rec_inscricao_<etapa>`) e o valor `controle` no ENUM de `status`; `UNIQUE(pessoa_chave, etapa)`
  segue valendo (o controle usa a etapa 0). A `mcp_recuperacao_contatos` da primeira versão ficou **sem uso** e não é apagada.
- **Testar**: `MCP_CONFIG_ARQUIVO=… php scripts/testar_recuperacao_whatsapp_integracao.php` (MariaDB local e um
  servidor falso que faz de Kapso e de PostgREST da escola; nada sai de verdade).
- **Publicar**: `scripts/publicacao-recuperacao.txt`; conferir com `scripts/conferir_publicacao.sh` e, logado,
  abrir o painel e tocar em "Ligar o recebimento de respostas". Se o painel disser "escola indisponível" com HTTP
  401/403, a chave da escola não tem leitura nas tabelas: no Supabase da escola,
  `grant select on "Usuario", "Matricula", "Turma", "Curso" to service_role;`.

### E-mail da mesma recuperação (30/10/2026)

Pedido do responsável: "sincroniza o e-mail dessas pessoas também". **Situação: publicado em 30/10/2026; em 31/10, com a escola
respondendo 403, a rodada passou a seguir só com o site e os importados em vez de esperar a escola.**

- **O que faz**: o **mesmo público** (checkout do site, plataforma da escola e os importados de `config-recuperacao.php`,
  últimos 90 dias, nunca pagou nada) recebe também **três e-mails** pela Resend, ao lado do WhatsApp e independente
  dele (`api/lib/recuperacao_email.php`, carregado pelo `recuperacao_whatsapp.php`). Sem celular válido (ex.: telefone
  incompleto ou fixo) recebe só os e-mails; sem e-mail válido, só o WhatsApp; com os dois, os dois. **Não espera a Meta**:
  modelo do WhatsApp sem aprovação não segura o e-mail. A pessoa sai de `mcp_rw_agrupar` com as duas situações
  (`no_fluxo`/`motivo` do WhatsApp e `no_fluxo_email`/`motivo_email`).
- **Mesma régua e exclusões**: 1º com 1 h da âncora, 2º com 24 h, 3º com 72 h, com os mesmos intervalos mínimos (21 h
  e 48 h desde o e-mail anterior), só das 8h às 20h de Brasília, reconferência antes de cada envio (pagou em qualquer
  sistema? bloqueou?) e nunca repete etapa (`UNIQUE(pessoa_chave, etapa)`). O **grupo de controle** é o mesmo e não
  recebe e-mail (só a linha etapa 0 `controle`, se o WhatsApp ainda não gravou a dele). Quem respondeu **"Não tenho
  interesse"** (SAIR, PARAR, STOP) no WhatsApp ou se **descadastrou** de um e-mail da recuperação não recebe mais nada
  nos **dois** canais. Quem bloqueou só os avisos por e-mail (descadastro dos lembretes das aulas) não recebe o e-mail,
  mas continua no WhatsApp. E-mail recusado pela Resend (endereço inválido) fica `falhou` e a sequência daquela pessoa
  para, como o número sem WhatsApp.
- **Lembrete do PIX** (`lib/recuperacao.php`, evento `email_pix_lembrete`): se uma inscrição do site da pessoa já recebeu
  esse lembrete, o 1º e-mail é dado como cumprido (linha `pulado_pix`, com a hora daquele lembrete, que conta para o
  intervalo até o 2º). Se o lembrete ainda pode sair (PIX pendente gerado há menos de 20 h, sem lembrete), o 1º e-mail
  **espera por ele**: sem isso, quem gera o PIX receberia o 1º e-mail com 1 h e o lembrete do PIX com 2 h. Se o lembrete
  não vier (turma fechou, PIX venceu), o 1º e-mail sai depois das 20 h.
- **Cota** (a Resend é a conta gratuita, 100 por dia, dividida com recibos, PIX e avisos): no máximo
  `MCP_RW_EMAIL_POR_RODADA = 10` por rodada e `MCP_RW_EMAIL_POR_DIA = 30` em 24 h corridas; e nada sai se o resto do
  site já mandou `MCP_RW_EMAIL_RESERVA_SITE = 60` e-mails em 24 h (pelo que fica registrado: eventos `email_*` e avisos
  por e-mail), para a cota sobrar para os recibos. 429 da Resend, ou duas recusas seguidas (o problema é dela, não dos
  endereços), não gastam a etapa: a rodada para e tenta na hora seguinte. Resposta sem confirmação no tempo conta como
  enviada (nunca repete). **Sem `RESEND_API_KEY`, nada sai** (nem pelo `mail()` da hospedagem) e o painel e a rotina dizem.
- **Conteúdo** (`mcp_rw_email_montar`: HTML na moldura dos e-mails do site, texto puro junto, um botão, sem preço nem
  escassez): 1º "Sua inscrição em <curso> ainda não foi concluída" (dados registrados, botão "Concluir inscrição");
  2º "Lembrete: sua inscrição em <curso> continua em aberto" ("ficou alguma dúvida? responda este e-mail", com
  responder-para o `EMAIL_CONTATO`); 3º "Último aviso sobre sua inscrição em <curso>". Em Primeiros Socorros Básico com o
  cupom valendo (`mcp_rw_oferta_cupom`), o 3º é "Último aviso: cupom NOV15 em Primeiros Socorros Básico", com o cupom já
  aplicado no link e a data da turma. Os botões levam os **mesmos caminhos** do WhatsApp com `utm_source=email`
  (`utm_medium=recuperacao`, `utm_campaign` `rec1`/`rec2`/`rec3`/`rec3cupom`). Sem curso (só a conta na escola): "nossos
  cursos" e a página de matrícula.
- **Descadastro**: todo e-mail tem "Não quero mais receber" e o cabeçalho `List-Unsubscribe` de um clique (RFC 8058),
  para `api/avisos.php?rw=<id>.<assinatura>` (assinado com o segredo dos avisos, como o `?u=`). O GET só mostra a página
  com o botão (verificadores de e-mail abrem links sozinhos); o POST de um clique grava `mcp_avisos_bloqueios` nos
  canais `email` **e** `whatsapp` (origem `recuperacao`) pelos hashes da linha, marca `descadastro_em` e tira a pessoa
  dos dois canais (e, como todo bloqueio de aluno, dos avisos das aulas).
- **Banco**: `mcp_recuperacao_email` (migração do `db.php`, `MCP_DB_VERSAO` nova): `pessoa_chave` e `chaves` (os HMAC de
  `mcp_rw_hmac`, os mesmos da tabela do WhatsApp), `origem`, `etapa`, `modelo` (a campanha), `assunto`, `curso_slug`,
  `curso_nome`, `email_hash` e `whatsapp_hash` (o `mcp_avisos_hash` dos bloqueios), `status` (`enviado`, `falhou`,
  `pulado_pix` ou `controle`), `provedor_id` (o id da Resend), `erro`, `descadastro_em`, `criado_em`. Nem e-mail nem
  CPF em claro.
- **Rotina**: `mcp_rw_email_rodar`, chamada pelo `api/lembretes.php` logo depois da do WhatsApp (aproveita o público que
  ele leu na mesma hora); escola fora do ar: os dois canais seguem só com o site e os importados. Uma falha do e-mail nunca derruba o WhatsApp nem a
  rotina, e o contrário também.
- **Painel** (mesmo desenho): o estado junta os dois canais ("Só o e-mail rodando" quando o problema é só do WhatsApp);
  no **Próximo disparo**, os e-mails da rodada por etapa, com o assunto e a prévia recolhida do texto; no **Funil**,
  "Por e-mail" (enviados por etapa, pulados pelo PIX, quem recebeu, quem pediu para parar e "Pelo link do e-mail":
  pagamentos com `utm_source=email`) e a cota da Resend nas últimas 24 h (da recuperação e, estimada, do site inteiro);
  **recuperadas** passam a contar o pagamento depois da 1ª mensagem de **qualquer** canal; na lista, os dois canais
  (selos WhatsApp e E-mail com quantas de cada já foram) e o e-mail mascarado (`m***@dominio`).
- **Testar**: `MCP_CONFIG_ARQUIVO=… php scripts/testar_recuperacao_email_integracao.php` (MariaDB local e um servidor
  falso que faz de Resend, Kapso e escola; nada sai de verdade). O do WhatsApp continua valendo.

### Correções de 01/11/2026 (depois das primeiras mensagens reais)

Pedido do responsável: "corrija os erros nas mensagens que deram hoje, vi que algumas saiu também sem link, ajeite tudo
para funcionar perfeitamente amanhã". **Situação: construído e testado só na máquina; NADA foi publicado.**

- **Links curtos** (`api/ir.php`, regra em `mcp_rw_link`/`mcp_rw_link_destino`): o `{{1}}` do botão levava
  `matricula-cursos-presenciais/checkout/?curso=…&utm_…`. Se a Meta ou o aplicativo codificam a variável (`%3F`, `%26`),
  o endereço vira `/checkout/%3Fcurso%3D…` e dá 404 (conferido no ar; uma pessoa respondeu "Tentei de todas as formas mas
  não deu"). Agora o `{{1}}` é `matricula-cursos-presenciais/api/ir.php/<w|e>/<slug ou cursos>/<campanha>/<token>`: só
  letras, números, `-`, `.` e `/`. O `ir.php` confere a fonte (`w` = whatsapp, `e` = email), o curso (só os do
  `cursos.json`, nunca curso de teste) e a campanha (`rec1`, `rec2`, `rec3`, `rec3cupom`; esta só em Primeiros Socorros
  Básico) e responde **302** para o checkout com a **mesma query de antes** (`curso`, `utm_source`, `utm_medium=recuperacao`,
  `utm_campaign`; na `rec3cupom` também `via=agenda&cupom=NOV15`), ou para a página de matrícula sem curso. Entrada que não
  confere (ou banco fora) → 302 para `/matricula-cursos-presenciais/`, nunca 500. Os modelos aprovados não mudam (mesmo
  nome, mesmo prefixo `https://cruzvermelhariodejaneiro.org/{{1}}`): muda só o texto da variável. Os e-mails usam os
  mesmos links, com a fonte `e`. Cada abertura fica em `mcp_eventos` (`recuperacao_link`, só fonte/curso/campanha).
- **Links antigos já entregues** (as 4 mensagens com `?` e `&`): o `site/404.html` (e o `scripts/gerar_404.py`) ganhou um
  script que, num caminho da matrícula com `%3F`, `%26`, `%3D` ou `%2F`, decodifica e vai ao endereço certo (só caminhos da
  matrícula). Precisa de JavaScript (o navegador do WhatsApp tem). A mesma rede no servidor, sem JavaScript, só por
  `.htaccess`: a regra está **à parte, não publicada**, em `scripts/htaccess-checkout-codificado.txt` (um `.htaccess` novo só
  da pasta `checkout/`, com o porquê de cada linha e como conferir).
- **Pré-preenchimento**: o link leva um token (`mcp_rw_token`: `<ref>.<validade base 36>.<assinatura>`, 30 dias,
  assinado com o segredo dos links dos avisos; a referência é `s<id>` da inscrição do site, `i<hmac>` do importado — não
  a posição no arquivo — ou `u<id>` da conta na escola; nenhum dado pessoal). O `ir.php` põe o token num cookie
  `mcp_rw` HttpOnly, SameSite=Lax, só de `/matricula-cursos-presenciais/api/`, por 6 h — **fora da URL do checkout**, para não
  ir ao GA4, ao Pixel nem ao Referer. Com `utm_medium=recuperacao` na URL, o `static/checkout.js` faz
  `GET api/recuperacao-dados.php` (aceita também `?t=`), que devolve só `nome`, `email` e `telefone` (**nunca o CPF**) e
  preenche só os campos vazios. Token ausente, adulterado ou vencido, cadastro que sumiu ou escola fora do ar: `{}` com 200,
  sem mensagem na tela. `no-store`, `noindex`. Os e-mails passaram a dizer isso ("o checkout já abre com seu nome, e-mail e
  telefone preenchidos: é só conferir, informar o CPF e concluir"), no lugar de "seus dados ficaram registrados".
- **Primeiro nome** (`mcp_rw_primeiro_nome`, o `{{1}}` e o "Oi, X." do e-mail): CamelCase colado vira só o primeiro
  ("MariaAparecida" → "Maria"), caixa normalizada ("RAQUEL" → "Raquel", "joão" → "João"), títulos e sobras saem (Dr., Sra.,
  Prof., letra solta, número, e-mail digitado no nome). Sem nome usável, o `{{1}}` é "aluno(a)" (a Meta recusa parâmetro
  vazio) e o e-mail diz só "Oi.". O campo do nome no checkout recebe "Maria Aparecida" quando o cadastro veio colado.
- **Uma pessoa não segura mais a fila** (`mcp_rw_erro_escopo`): até aqui, qualquer recusa da Meta que não fosse de quem recebe
  parava a rodada — inclusive as que podem ser de **uma** mensagem só (parâmetro recusado 132018, par empresa-pessoa no
  limite 131056, 4xx da Kapso sem código…). Como a fila vai da mais atrasada para a mais nova, essa pessoa ficava sempre na
  frente e ninguém atrás dela recebia, rodada após rodada. Agora ela fica para a rodada seguinte (sem gastar a etapa) e a
  fila anda; o **mesmo** erro duas vezes seguidas é tratado como de todos e para a rodada. Os de todos (chave, modelo pausado
  ou inexistente, 130429, 131048, 132000, 132001, 132015…, 5xx, 401/403/404/429) param na hora, como antes.
- **Mensagem conferida com o modelo da Meta** (`mcp_rw_estrutura`): a lista de modelos agora pede os `components`; o índice
  do botão de URL vem de lá (o `rec_inscricao_3` e o `ps_cupom_oferta` têm a resposta rápida junto), e um texto com outro
  número de `{{n}}` do que a mensagem manda segura aquele modelo (motivo no painel), em vez de a Meta recusar uma por uma.
  Sem os componentes na resposta, vale o de antes (índice 0).
- **Reserva presa**: a linha reservada como "enviando" (a rotina caiu entre reservar e gravar a resposta) vale como enviada
  para a etapa seguinte, como a resposta incerta. Antes a pessoa ficava parada para sempre e sumia da lista do painel.
- **Por que não recebeu** (diagnóstico dos "5 de 14"): cada rodada (WhatsApp e e-mail) grava em `mcp_eventos`
  (`recuperacao_rodada`, `recuperacao_rodada_email`) um resumo com os números, o motivo de parada e, por pessoa (os 16
  primeiros hex do HMAC, sem dado pessoal), por que quem estava devido não recebeu: grupo de controle, modelo sem aprovação ou
  que não confere, pagou/parou na reconferência, teto da rodada ou de 24 h, fim do horário, rodada parada, recusa só daquela
  mensagem (com o código), número sem WhatsApp, esperando o lembrete do PIX, cota da Resend. O painel mostra o cartão
  **Última rodada** e, na lista, "Última rodada (…): <motivo>" por pessoa; o "Agora" do funil separa quantos esperam no
  WhatsApp e no e-mail (antes era a soma dos dois canais); o selo do canal diz "não chegou" ou "recebeu as 3" em vez de
  "encerrado"; e "Por que alguém no fluxo ainda não recebeu" lista todos os motivos. A saída da rotina (`lembretes.php`)
  também conta os motivos ("devidas sem receber: …").
- **Testar**: os dois testes de integração cobrem os links (forma do parâmetro, destino, inválidos, `ir.php` por HTTP com o
  cookie), o pré-preenchimento (sem CPF, cookie e `?t=`, adulterado, vencido, escola fora, importado), os nomes, a recusa só
  de uma mensagem, a estrutura do modelo, a reserva presa e o resumo da rodada.
- **Publicar**: `scripts/publicacao-recuperacao.txt` (sem migração) e conferir com `scripts/conferir_publicacao.sh`, que agora
  testa `api/ir.php` (302 certo e inválido) e `api/recuperacao-dados.php` (`{}` sem token). **Antes das 8h07**: se o `ir.php`
  com caminho depois do `.php` não responder 302 no ar (servidor sem PATH_INFO), os links novos não funcionam.

### Matrícula pendente e reforço da recuperação (01/11/2026, tarde)

Pedido do responsável: dois fluxos de "recuperação de carrinho", o mais importante sendo **"pagou a inscrição, falta a
matrícula"**. **Situação: construído e testado só na máquina; NADA foi publicado.**

**Como a matrícula era paga até aqui.** O plano padrão do checkout é "Só a taxa de inscrição" (o "taxa + matrícula" depende
da escola, que responde 403 desde 31/10, e fica fora). Quem paga só a taxa tem a vaga, mas a entrada na aula depende da
matrícula, "paga antes da aula, com a secretaria da Escola": o e-mail da taxa dizia "a secretaria escreve com o jeito de
pagar", e o checkout recusa uma segunda compra do mesmo curso pelo mesmo CPF ("para pagar só a matrícula, fale com a
secretaria"). **Não havia nenhum caminho no site para pagar a matrícula depois.**

**A matrícula pendente** (`api/lib/matricula_pendente.php`, prefixo `mcp_mp_`, carregado pelo `recuperacao_whatsapp.php`):
- **Público**: inscrições do checkout pagas **só com a taxa** nos últimos 60 dias, com turma marcada no futuro (resposta da
  escola, turma vendida do `oferta.json` ou a coluna `turma_inicio`; sem turma, nada a cobrar antes) e matrícula com preço
  (`valor_curso_centavos`). Uma "pessoa" aqui é uma inscrição. Saem CPF e curso de teste.
- **Já pagou?** No site: um pagamento pago em `mcp_matricula_pagamentos` ou uma compra "taxa + matrícula" paga depois, do
  mesmo CPF e curso. Na escola: uma `Matricula` do mesmo CPF e curso com `statusPagamento` PAGO ou PARCELADO (PostgREST, como
  a recuperação). E o botão **"Já pagou na escola"** do painel. **Escola fora** (o caso de hoje): segue com o que o site sabe —
  quem pagou só na escola pode receber um lembrete; o painel avisa e o botão para tudo daquela inscrição.
- **Régua** (cada canal anda sozinho, só das 8h às 20h): **1ª** 1 h depois da confirmação da taxa; **2ª** na **véspera**
  da turma às 10h, ou **48 h antes** do início se a turma está a mais de 7 dias da taxa (interpretação de "ou 48 h antes, se a
  turma estiver longe": dá tempo de pagar num dia útil). Pelo menos 6 h entre as duas; se a 2ª já chegou quando a 1ª ficaria
  devida (taxa paga na véspera), vai **só a 2ª**. Nada sai a menos de 1 h do início nem depois (**turma passada: não manda**).
  Pagou entre as mensagens: a 2ª não sai (reconferido no banco antes de cada envio).
- **WhatsApp**: modelos `mat_pendente_1` e `mat_pendente_2` (já submetidos), `{{1}}` primeiro nome, `{{2}}` curso, `{{3}}`
  data ("terça-feira, 17/11" na 1ª; "amanhã, terça-feira, 17/11, às 9h" na 2ª, com "hoje"/"amanhã" quando é o caso e a hora
  quando é conhecida), botão `https://cruzvermelhariodejaneiro.org/{{1}}` com o link curto
  `matricula-cursos-presenciais/api/ir.php/<w|e>/<curso>/<mat1|mat2>/<token>`. Mesma Kapso, mesmo tratamento de erros da
  recuperação; entrega e respostas pelo mesmo webhook. A prévia do painel é **aproximada** (o texto exato é o da Meta).
- **E-mail**: dois e-mails equivalentes, na moldura dos e-mails do site, com o valor da matrícula, o botão "Pagar a
  matrícula" e a alternativa de pagar na secretaria. "Não quero mais receber" e o List-Unsubscribe de um clique levam a
  `api/avisos.php?mp=<id>.<assinatura>`, que para **só os lembretes da matrícula** daquela inscrição (os dois canais) — de
  propósito **não** grava `mcp_avisos_bloqueios`: a pessoa é aluna e os avisos das aulas continuam.
- **Bloqueios**: WhatsApp bloqueado (qualquer origem, inclusive o "Não tenho interesse" da recuperação) não recebe WhatsApp;
  e-mail bloqueado não recebe e-mail; "SAIR/PARAR" no WhatsApp bloqueia o número.
- **Sem grupo de controle** (a pessoa já é aluna e precisa pagar para entrar), mas tudo fica registrado para medir: uma linha
  por mensagem em `mcp_matricula_pendente` e o resumo de cada rodada em `mcp_eventos` (`matricula_rodada`).
- **Cota**: o WhatsApp conta no mesmo teto de 200 em 24 h do número (`mcp_rw_enviadas_24h` soma as duas tabelas); o e-mail no
  mesmo teto de 30 em 24 h e na mesma reserva dos recibos (`mcp_rw_email_enviados_24h` soma as duas). A rodada da matrícula
  roda **antes** da do carrinho no `api/lembretes.php` (tem data de aula).
- **Por que tabelas novas** (e não `mcp_recuperacao_whatsapp/email` com outra etapa): as contas e a régua do carrinho leem
  **todas** as linhas daquelas tabelas (etapas 1–3, grupo de controle, "recuperadas", última mensagem antes de pagar); misturar
  a matrícula ali exigiria filtrar em cada uma e qualquer esquecimento estragaria as métricas. `mcp_matricula_pendente`
  (`UNIQUE(inscricao_id, canal, etapa)`; `canal` whatsapp/email/painel) aponta a inscrição pelo id (o dado pessoal fica só
  em `mcp_inscricoes`) e guarda o `mcp_avisos_hash` do destino.

**Pagar a matrícula pelo site** (`api/matricula.php`, página `pagar-matricula/` com `static/matricula.js`):
- O link curto `mat1`/`mat2` responde 302 para `/matricula-cursos-presenciais/pagar-matricula/?curso=…&utm_…` e põe o token
  (`mcp_rw_token` com a referência **`m<id da inscrição>`**: assinado, 30 dias, sem dado pessoal) no cookie `mcp_rw` só da
  `api/`, **fora da URL** (nem GA4, nem Pixel, nem Referer).
- A tela mostra o primeiro nome, o curso, a turma e o valor (nunca CPF, telefone ou e-mail inteiro) e cobra **só a matrícula**
  da inscrição já paga, por **PIX ou cartão à vista**, na mesma Unicopag (`POST /public/v1/payments`, um item "Curso —
  Matrícula", `metadata.tipo = matricula`), com os dados do pagador **da própria inscrição** (nada vem do navegador além da
  forma de pagamento e do cartão, que vai direto à Unicopag e não é gravado). O PIX pendente da mesma matrícula é
  reaproveitado (20 h); a tela acompanha (`GET ?c=<token>`, reconsulta a cada 6 s, vence com 25 h). Freio de 10 pedidos por IP
  em 10 min, campo armadilha e a exigência de origem do site.
- `mcp_matricula_pagamentos` guarda a cobrança (tabela à parte de `mcp_inscricoes` de propósito: lá uma linha é uma inscrição,
  que vai à escola, manda o recibo da taxa e conta como compra no painel e na Meta). O postback é o mesmo `api/webhook.php`:
  hash que não é de inscrição é procurado ali, e vale a reconsulta. Mesmas transições (pago definitivo; recusado/expirado só
  sobre pendente).
- **Paga**: o aluno recebe o comprovante, e a secretaria (`EMAIL_SECRETARIA`) recebe "Matrícula paga pelo site" com a
  instrução de **marcar a matrícula como paga na plataforma da escola (À vista, PAGO, Pagamento CURSO, gateway unicopag-2)** —
  o mesmo procedimento da "matrícula não marcada" do plano completo. Nada chama a escola (403, e ela não tem função para
  marcar como paga uma matrícula existente) nem a Meta (a compra já contou na taxa). Estorno: aviso à secretaria.
- Recusas: já paga, compra que já incluía a matrícula, turma que começou há mais de 1 dia, link adulterado/vencido/de outro
  tipo (404).

**Reforço do carrinho abandonado** (recuperação de sempre, sem mudar os nomes dos modelos):
- **1ª mensagem com 30 min para quem gerou PIX** (`MCP_RW_PRIMEIRA_PIX`), só no WhatsApp; o e-mail dessa pessoa continua
  sendo o lembrete do PIX (2 a 20 h), e o 1º e-mail continua esperando por ele (sem dois e-mails). Antes dessa 1ª, a Unicopag é
  consultada (`mcp_rw_pix_conferir`): um PIX pago cujo aviso ainda não chegou não recebe "ainda não identificamos o pagamento".
- **Direto ao pagamento**: com o PIX da inscrição ainda aberto (menos de 23 h, pendente, turma à venda, sem outra compra
  paga), o link `rec1/rec2/rec3` abre a tela desse PIX (`pendente/?t=…`, com o QR, como o lembrete do PIX por e-mail); sem
  ele, o checkout já preenchido de sempre. O link do cupom continua no checkout.
- **Modelos por família** (`MCP_RW_FAMILIAS`, `mcp_rw_escolher_modelo`): `rec_inscricao_2`, `rec_inscricao_2_v2`, `_v3`… são a
  mesma mensagem. Entre os aprovados da família (pt_BR), vale a **maior versão aprovada como UTILITY**; sem nenhuma, a aprovada
  de maior versão de **qualquer categoria**; e só uma cujos parâmetros e botão conferem com a mensagem. Sem a lista da Meta,
  os nomes de hoje. Consequência: se a `_v2` de utilidade for pausada, sai a versão antiga aprovada (ex.: `rec_inscricao_1`,
  marketing) em vez de segurar a mensagem. O cache da lista passou a morar num evento `rw_cache_modelos` (passou dos 128
  caracteres de `mcp_chaves`, que guarda só a hora e o id). O painel mostra, por família, a versão que sai e as outras.
- O cliente da Unicopag aceita HTTP **só em 127.0.0.1** (o servidor falso dos testes), como já faziam a Kapso e a escola.

- **Painel** (`api/recuperacao.php`): seção **Matrícula pendente** no topo — em aberto agora, 1ª e 2ª enviadas por canal,
  quantos receberam, **pagaram depois** da 1ª (pelo site, pelo botão de uma mensagem, na escola, marcados), mediana, última
  rodada, a lista (turma, selos por canal, próxima de cada canal, respostas) e o botão "Já pagou na escola" (POST com token).
- **Banco**: `mcp_matricula_pendente` e `mcp_matricula_pagamentos` (migração do `db.php`, `MCP_DB_VERSAO` nova).
- **Testar**: `MCP_CONFIG_ARQUIVO=… php scripts/testar_matricula_pendente_integracao.php` (MariaDB local e um servidor falso
  que faz de Kapso, escola, Resend **e Unicopag**): régua, véspera, turma passada, pagou entre as mensagens, bloqueio,
  descadastro, escola fora, teto somado, família `mat_pendente_1_v2`, pagamento de ponta a ponta (PIX + postback + e-mails,
  cartão aprovado e recusado), painel e o PIX conferido antes da 1ª. O do WhatsApp ganhou a escolha de família, os 30 min do
  PIX e o link direto ao PIX.
- **Publicar**: `scripts/publicacao-recuperacao.txt` (com migração; a página nova e o `matricula.js` antes da biblioteca) e
  conferir com `scripts/conferir_publicacao.sh`.

### Oferta a ex-alunos por WhatsApp (09/11/2026)

Pedido do responsável: mandar a oferta de Curativos (cupom `CURATIVOS`, R$ 150,00 com tudo incluso, turma de 28/11) por
WhatsApp a quem já pagou um curso da escola. **Situação: publicado em 09/11/2026 às 19h35 (código conferido com
`conferir_publicacao.sh`) e a lista de 75 celulares no servidor, ligada. Nenhuma mensagem saiu ainda: o modelo
`cur_cupom_oferta` estava em análise na Meta; o disparo começa sozinho na primeira rodada (8h–20h) depois da aprovação.**

- **O que faz** (`api/lib/oferta_alunos.php`, prefixo `mcp_oa_`, carregado pelo `recuperacao_whatsapp.php`): um disparo
  **único**. Cada celular da lista recebe **uma** mensagem do modelo de cupom do curso (`cur_cupom_oferta`, de
  `MCP_RW_OFERTAS`): `{{1}}` primeiro nome, `{{2}}` o cupom, `{{3}}` a data da turma, botão com o link curto
  `…/api/ir.php/w/curativos-e-tratamento-de-feridas/alunos`, que leva ao checkout com o cupom aplicado e
  `utm_source=whatsapp&utm_medium=oferta&utm_campaign=alunos` (fora das contas da recuperação, que usam `utm_medium=recuperacao`).
- **A lista** fica em `api/config-oferta-alunos.php`, **só no servidor** (dado pessoal: nunca no Git; o `.htaccess` nega
  `config-*.php`): `['OFERTA_ALUNOS_LIGADA' => true, 'OFERTA_ALUNOS' => [['nome' => '…', 'telefone' => '…'], …]]`. Sem o
  arquivo, com `false` ou com a lista vazia, nada sai. **Para parar**: ponha `false` ou apague o arquivo.
- **Quem não recebe**: telefone que não é celular, repetido, celular em `mcp_avisos_bloqueios` (qualquer origem: "Não tenho
  interesse", SAIR, PARAR), quem já tem compra paga do curso no site e quem já recebeu (`UNIQUE(campanha, destino_hash)`).
- **Quando sai**: na rotina de hora em hora (`api/lembretes.php`), **depois** da matrícula pendente e da recuperação, das 8h
  às 20h, no máximo 100 por rodada (eram 40 até 10/11), dentro do mesmo teto de 200 mensagens em 24 h do número (`mcp_rw_enviadas_24h` soma as
  três tabelas). Só com o modelo **aprovado** na Meta e a estrutura conferida; modelo em análise ou Kapso sem a lista de
  modelos: espera, sem gastar a vez de ninguém. Para sozinho quando a oferta deixa de valer (`mcp_rw_oferta_cupom`: cupom
  vencido em 30/11, ou turma fechada).
- **Erros da Kapso**: como na recuperação (o que é de quem recebe gasta a vez; erro de todos para a rodada; resposta incerta
  conta como enviada, para nunca repetir).
- **Banco**: `mcp_oferta_alunos` (migração do `db.php`, `MCP_DB_VERSAO` nova), só com o hash do celular. Entrega, leitura e
  resposta chegam pelo webhook da recuperação; "Não tenho interesse" bloqueia o celular. A rodada com movimento fica em
  `mcp_eventos` (`oferta_alunos_rodada`, só números).
- **Painel** (`api/recuperacao.php`): a seção "Oferta a quem já foi aluno" aparece com a lista no servidor: na lista,
  enviadas, entregues e lidas, responderam, compraram pelo link, e o que está segurando (desligada, modelo em análise, oferta
  vencida). Nenhum nome nem número.
- **Modelo na Meta**: o `cur_cupom_oferta` foi **submetido em 09/11/2026** pela API da Kapso (conta do número do site) e
  estava em análise. Em 06/11 só o texto tinha ficado no código: por isso a 3ª da recuperação do Curativos vinha saindo como
  `rec_inscricao_3`, sem cupom. O `ll_cupom_oferta` (PRO12, Lei Lucas) **continua sem existir na Meta**.
- **Outro curso ou outra lista**: trocar `MCP_OA_CAMPANHA` e `MCP_OA_CURSO` (o curso precisa estar em `MCP_RW_OFERTAS`) e a
  lista do servidor. Campanha com outro nome começa do zero (quem recebeu a anterior pode receber a nova).
- **Testar**: `MCP_CONFIG_ARQUIVO=… php scripts/testar_oferta_alunos_integracao.php` (MariaDB local e uma Kapso falsa; 30
  verificações). Os testes da recuperação por WhatsApp (158) e da matrícula pendente (53) seguem passando.
- **Publicar**: `scripts/publicacao-oferta-alunos.txt` (com migração), depois subir a lista ao servidor.

### Oferta a ex-alunos pelo aviso de turma nova (10/11/2026)

Os modelos de cupom (`cur_cupom_oferta`, `curso_cupom_oferta` e as versões `_v2` a `_v4`, submetidas em 10/11) passaram de um
dia em análise na Meta. Decisão do responsável: mandar a oferta a ex-alunos pelo **`curso_nova_turma_aberta`**, que já estava
aprovado na conta (Marketing): `{{1}}` primeiro nome, `{{2}}` o curso, `{{3}}` a turma ("sábado, 28/11, das 9h às 17h",
`mcp_oa_turma_texto`). O texto não cita o cupom; o botão é o mesmo link curto `…/ir.php/w/<curso>/alunos`, que abre o
checkout com o cupom aplicado. É o modelo **preferido** do disparo (`MCP_OA_MODELO_TURMA`); sem ele aprovado (pausado,
por exemplo), valem o modelo de cupom do curso e o geral, como antes. A 3ª mensagem da recuperação não mudou.
Teste: `scripts/testar_oferta_alunos_integracao.php` (37 verificações). **Publicado em 10/11/2026 às 16h11** e conferido com
`conferir_publicacao.sh`; a primeira rodada com o modelo é a das 17h07.

### Oferta a ex-alunos, 2ª leva com o cupom (11/11/2026)

A 1ª leva saiu em 10/11 às 17h07 pelo aviso de turma nova: 74 mensagens, 73 entregues (44 lidas até a manhã seguinte), 1
barrada pela Meta, 11 "Não tenho interesse" (bloqueados sozinhos). Em 11/11 a Meta aprovou `cur_cupom_oferta`,
`ll_cupom_oferta` e `curso_cupom_oferta`. Decisão do responsável: mandar de novo a oferta de Curativos aos mesmos contatos,
agora com o cupom no texto. Para isso a campanha mudou de nome (`MCP_OA_CAMPANHA = 'curativos-alunos-cupom'`: campanha nova
começa do zero) e passou a preferir o modelo de cupom (`MCP_OA_PREFERE = 'cupom'`; o aviso de turma só entra sem nenhum
modelo de cupom aprovado). Quem pediu para não receber na 1ª leva e quem já comprou o curso continuam de fora. O painel
passa a mostrar os números da campanha nova (os da 1ª ficam em `mcp_oferta_alunos`, campanha `curativos-alunos`).

### Modelo de cupom geral, para qualquer curso (09/11/2026)

Pedido do responsável: "um modelo que a gente possa usar com várias entradas no ano". **Situação: modelo submetido à Meta em
09/11/2026 (em análise); código publicado em 09/11/2026 às 20h12 e conferido com `conferir_publicacao.sh`.**

- **O modelo**: `curso_cupom_oferta` (Marketing, pt_BR, na conta do número do site). O texto é o do CURATIVOS com o curso em
  parâmetro: `{{1}}` primeiro nome, `{{2}}` o curso, `{{3}}` o cupom, `{{4}}` a data da turma; botão "Ver minha oferta"
  (`https://cruzvermelhariodejaneiro.org/{{1}}`) e resposta rápida "Não tenho interesse". Não fala em "primeiros N alunos":
  quem quiser dizer o limite de vagas continua com um modelo próprio do curso.
- **Cupom novo sem modelo novo**: uma linha em `MCP_CUPONS` (`lib/cupons.php`) e outra em `MCP_RW_OFERTAS`
  (`lib/recuperacao_whatsapp.php`) **sem** `'modelo'` — `'slug-do-curso' => ['cupom' => 'CODIGO']`. A 3ª mensagem da
  recuperação desse curso e a oferta a ex-alunos saem pelo geral.
- **Reserva dos modelos por curso** (`mcp_rw_cupom_resolver`): curso com modelo próprio que a Meta ainda não aprovou
  (`cur_cupom_oferta`, `ll_cupom_oferta`) sai pelo geral, se ele estiver aprovado; aprovado o do curso, volta a valer o do
  curso; sem nenhum dos dois, a 3ª da recuperação sai sem cupom (`rec_inscricao_3`) e a oferta a ex-alunos espera.
- **Família**: `curso_cupom_oferta_v2`… entram sozinhas, como nas outras (`MCP_RW_FAMILIAS`).
- **Testar**: `scripts/testar_oferta_alunos_integracao.php` (34 verificações, com o bloco "modelo geral").
- **Publicar**: `scripts/publicacao-oferta-alunos.txt` (os mesmos arquivos; desta vez sem migração: o `db.php` não mudou).

### Cupom CURATIVOS na recuperação (06/11/2026)

O Curativos e Tratamento de Feridas entrou em `MCP_RW_OFERTAS` com o cupom `CURATIVOS` e o modelo **`cur_cupom_oferta`**
(a cadastrar na Kapso/Meta, Marketing, pt_BR, com os mesmos parâmetros e botões do `ps_cupom_oferta`). O cupom não tem
limite de vagas, então o texto fala da turma ("A promoção vale para a turma de {{3}}."), não de "primeiros N alunos"; o
texto inteiro está em `MCP_RW_TEXTOS`. Como no PRO12: o e-mail leva o cupom já; o WhatsApp só com o modelo aprovado, e até
lá a 3ª sai como `rec_inscricao_3`.

### Cupom PRO12 na recuperação da Lei Lucas (03/11/2026)

Pedido do responsável: "coloca o PRO12 na recuperação da Lei Lucas também".

- **Por curso** (`MCP_RW_OFERTAS` em `lib/recuperacao_whatsapp.php`): curso => cupom e modelo da Meta. Primeiros Socorros
  Básico com `NOV15` e `ps_cupom_oferta` (como antes); Primeiros Socorros Lei Lucas com `PRO12` e **`ll_cupom_oferta`**.
  A regra de cada um é a mesma do NOV15: a 3ª (WhatsApp e e-mail) leva o cupom enquanto ele vale para o curso
  (`lib/cupons.php`), tem vaga e há turma aberta (`mcp_rw_oferta_cupom`, agora por curso; a rodada decide uma vez por
  curso com `mcp_rw_ofertas_cupom`). O link é o mesmo `…/api/ir.php/<w|e>/<curso>/rec3cupom/<token>`, e o `ir.php` põe o
  cupom **do curso** (`&cupom=PRO12` na Lei Lucas). Curso sem cupom na lista: `rec3cupom` não confere e vai à página de
  matrícula, como antes.
- **E-mail**: sai com o PRO12 já, sem depender da Meta (assunto "Último aviso: cupom PRO12 em …", botão com o cupom).
- **WhatsApp**: o texto do `ps_cupom_oferta` cita "Primeiros Socorros Básico" e "30 alunos", então a Lei Lucas precisa do
  **modelo novo `ll_cupom_oferta`**, a cadastrar na Kapso/Meta (categoria Marketing, pt_BR), com os mesmos parâmetros
  e botões do `ps_cupom_oferta`: corpo
  "Olá, {{1}}! Separamos um cupom especial para você no curso de Primeiros Socorros Lei Lucas - Ambientes com Crianças
  da Cruz Vermelha RJ: \*{{2}}\*. … o cupom vale só para os primeiros 10 alunos da turma de {{3}}. …" (texto inteiro em
  `MCP_RW_TEXTOS`), botão de URL "Ver minha oferta" `https://cruzvermelhariodejaneiro.org/{{1}}` (o 1º botão) e resposta
  rápida "Não tenho interesse" (o 2º).
- **Sem aprovação, não segura** (`mcp_rw_cupom_sem_aprovacao`): um modelo de cupom que a lista da Meta não mostra como
  aprovado (em análise, recusado ou ainda não cadastrado) faz a 3ª daquele curso sair como `rec_inscricao_3`, sem cupom.
  Antes, um `ps_cupom_oferta` pendente segurava a 3ª de quem receberia o cupom; com turma marcada para daqui a dias, esperar
  a Meta deixaria a pessoa sem mensagem nenhuma. Sem a lista (Kapso fora), vale o de antes para qualquer modelo. O painel
  mostra, por curso, se o cupom vale e se o modelo dele espera a Meta, e o modelo de cupom sem aprovação não entra mais
  no "Esperando a Meta aprovar" (não segura ninguém).
- **Testar**: os testes de integração do WhatsApp (156) e do e-mail (63) cobrem o modelo e o link da Lei Lucas, o mapa de
  ofertas por curso e a 3ª que não espera um modelo de cupom em análise.

## Cupom de desconto no checkout (30/10/2026)

Pedido do Matheus: Primeiros Socorros Básico por **R$ 150,00 com tudo incluso** (taxa de inscrição + matrícula, à
vista), para **30 alunos**, no checkout `/matricula-cursos-presenciais/checkout/?curso=primeiros-socorros-basico`.

- **Código**: `NOV15`. Link pronto: `/matricula-cursos-presenciais/checkout/?curso=primeiros-socorros-basico&via=agenda&cupom=NOV15`
  (o campo já vem aberto e o cupom, aplicado). Sem o parâmetro, a pessoa toca em "Tem um cupom de desconto?" e digita.
  Maiúsculas, minúsculas, espaços e hífens não importam.
- **Onde mora**: `api/lib/cupons.php` (`MCP_CUPONS`: cursos, total, limite e data final opcional). Cupom novo = uma linha
  ali e publicar o arquivo. Para encerrar: `'ate'` no passado ou tirar a linha.
- **Preço**: o servidor recalcula (`mcp_compra_com_cupom`): a taxa de inscrição fica igual (R$ 99) e a matrícula leva o
  resto (R$ 51); sem custos de processamento, sem contribuição, à vista (sem parcelado). Só no plano "Taxa de
  inscrição + matrícula": "Só a taxa" some da tela com o cupom e é recusada no servidor. O CPF de teste usa o cupom
  sem desconto.
- **Vagas**: contam as inscrições pagas com o cupom e as pendentes cujo PIX ainda vale (1 dia). Estornada, recusada ou
  PIX vencido devolvem a vaga. A contagem e a cobrança acontecem com `GET_LOCK`: duas compras juntas pela última vaga,
  só uma passa. Esgotado, o checkout diz "As vagas com este cupom acabaram" e não cobra nada.
- **Banco**: colunas `cupom` e `cupom_desconto_centavos` em `mcp_inscricoes` (criadas sozinhas pela migração do `db.php`;
  sem elas, o cupom responde indisponível em vez de cobrar). Cada uso fica em `mcp_eventos` (tipo `cupom`).
- **Escola e secretaria**: a escola recebe a matrícula de R$ 51 e marca `preco_divergente`; com cupom, esse aviso não vai
  para "Precisam de atenção" (é o desconto, esperado). O aviso por e-mail diz "matrícula R$ 51,00 (cupom NOV15,
  desconto de R$ 129,00)" e a ficha do painel ganha o selo "Cupom NOV15 · desconto de R$ 129,00".
- **ÚnicoPag**: o item da matrícula vai como "… — Matrícula (cupom NOV15)", e a metadata leva `cupom` e
  `cupom_desconto_centavos`.
- **Consulta**: `info.php?cupom=CODIGO&curso=slug` diz se vale e quantas vagas faltam (30 consultas por IP a cada 10 min).
- **`CURATIVOS`** (06/11/2026): Curativos e Tratamento de Feridas por **R$ 150,00 com tudo incluso** até 30/11/2026, sem
  limite de vagas (`'limite' => null`: a página e o checkout mostram "até 30/11" em vez das vagas, e o balão do checkout
  esconde a barra). É o preço da escola, que vende o curso sem taxa de inscrição em novembro; aqui o curso entra com o preço
  padrão (R$ 150 + R$ 99, decisão do Matheus) e a promoção é o cupom. O curso veio pela sincronização do catálogo, que passou
  a aceitar curso com taxa diferente na escola (entra com a taxa do site, com aviso), com a turma de 28/11 (`oferta.json`), a
  foto (`gerar_imagens_matricula.py`) e os textos do `gerar_matricula_presencial.py` (ordem, resumo, título, promessa e a
  pergunta "O curso habilita…?", tirados da página da escola). Dúvida do catálogo que manda ao WhatsApp fica fora da página e
  do chat (`EXCLUIR_CATALOGO`). Atenção: `gerar_imagens_matricula.py` apaga de `img/` o que não é foto de curso (modelos de
  certificado, banner): depois de rodá-lo, restaure esses arquivos com `git checkout`.
- **Selo na página de matrícula** (06/11/2026): nos cartões, na agenda "Próximas turmas" e na ficha do curso, o JS da
  página preenche um selo com os `cupons_vitrine` do `info.php` ("Com o cupom NOV15: R$ 150,00 com tudo incluso · restam
  16 cupons"), só no curso que vende "taxa + matrícula". O HTML leva o selo vazio e escondido (`data-cupom-de`): sem
  JavaScript ou com a API fora, nada aparece, e cupom esgotado ou vencido some sozinho, sem publicar de novo.
- **`PRO12`** (03/11/2026): Primeiros Socorros Lei Lucas por **R$ 120,00 com tudo incluso** (taxa R$ 99 + matrícula
  R$ 21, desconto de R$ 129), **10 vagas**, até 11/11/2026 às 23h59 (fim das inscrições da turma de 12/11), com balão
  (`vitrine`). Link: `/matricula-cursos-presenciais/checkout/?curso=primeiros-socorros-lei-lucas&cupom=PRO12` (sem o
  parâmetro, o balão já aplica). A recuperação por WhatsApp/e-mail continua oferecendo só o `NOV15` (`MCP_RW_CUPOM`).
  **18/11/2026:** o valor do `PRO12` passou a **R$ 140,00 com tudo incluso** (taxa R$ 99 + matrícula R$ 41, desconto de
  R$ 109), a pedido do Matheus. Mudou só o `total_centavos` em `lib/cupons.php`: a página de matrícula, a agenda, a ficha
  e o checkout leem o valor do `info.php`, e os modelos de WhatsApp e os e-mails não citam valor. Quem já pagou R$ 120,00
  não muda; o código, o limite (14) e o prazo (08/12) ficam como estavam.
  **Publicado em 18/11/2026** (só o `lib/cupons.php`; o do ar era igual ao do Git antes): `info.php` devolve 14000, e a
  página de matrícula e o checkout em 390 px mostram R$ 140,00, sem nenhum R$ 120,00 e sem erro de JS.
- **`CUIDADORAS17`** (09/11/2026): grupo de **5 cuidadoras** na turma de **17/11/2026** de Primeiros Socorros Básico, por
  **R$ 150,00 cada com tudo incluso** (taxa R$ 99 + matrícula R$ 51), **num pagamento só de R$ 750,00**, até 16/11/2026 às
  23h59 (fim das inscrições da turma). Sem `vitrine`: não aparece no balão nem na página, vale só pelo link ou digitado.
  Substitui o link avulso que tinha sido criado direto na ÚnicoPag, que não entrava na escola sozinho.
  Link: `/matricula-cursos-presenciais/checkout/?curso=primeiros-socorros-basico&cupom=CUIDADORAS17&utm_source=direto&utm_medium=grupo&utm_campaign=cuidadoras-17-11`.
  Para ver quantas já entraram: `SELECT status, COUNT(*) FROM mcp_inscricoes WHERE cupom = 'CUIDADORAS17' GROUP BY status`.
- **Cupom de grupo** (`'grupo' => N` em `MCP_CUPONS`, 09/11/2026): um pagamento só para N pessoas.
  - **Tela**: com o cupom aplicado, o checkout monta o bloco "As outras N−1 pessoas do grupo" (nome, CPF, celular e e-mail
    de cada uma; o HTML não muda, o bloco nasce no `checkout.js`) e mostra N × o valor do cupom no plano, no resumo e no
    botão. O PIX e o comprovante do pagamento vão para o e-mail da pessoa 1; cada pessoa recebe o próprio e-mail de
    confirmação e o acesso à área do aluno.
  - **Cobrança**: uma só na ÚnicoPag, em nome da pessoa 1, com cada item N vezes (`amount` = N × valor) e `grupo` na metadata.
    Só à vista (PIX ou cartão 1×). O PIX aberto nunca é reaproveitado por um grupo, nem o de um grupo por uma compra de uma pessoa.
  - **Banco**: uma inscrição por pessoa, com os valores de uma pessoa (a escola, o painel e as somas leem como sempre).
    `grupo_id` (o id da principal), `grupo_ordem` (1 a N) e `grupo_qtd` (N), criadas pela migração do `db.php`. Só a
    principal tem o hash, o PIX e o IP; as outras seguem o status dela (`mcp_aplicar_status`: pago, vencido, recusado e
    estornado valem para todas, cada uma com o próprio pós-pagamento). Reconsultar uma delas reconsulta a principal.
    `total_cobrado_centavos` e `juros_centavos` guardam o de uma pessoa (a cobrança dividida por N).
  - **Vagas**: as N são conferidas de uma vez, com a trava do cupom; o PIX vencido devolve as N.
  - **Escola**: cada pessoa vai à `matricula_rapida` com o próprio CPF e uma transação própria: o hash da principal e,
    nas outras, o hash + `-g<ordem>` (a função reconhece a repetição pelo hash; com o mesmo hash, só a pessoa 1 seria
    matriculada).
  - **Secretaria**: um aviso por pessoa, com a linha "Grupo: pessoa n de N · pagamento único de R$ … · inscrição
    principal …" e a transação da cobrança única. O estorno é da cobrança inteira (pela principal).
  - **Testes**: bloco "grupo" de `scripts/testar_meta_integracao.php` (15 verificações com MariaDB e ÚnicoPag falsa).
- **Balão da oferta** (30/10/2026): cupom com `'vitrine' => true` em `MCP_CUPONS` (o `NOV15` é) vai a público no
  `info.php` (`cupons_vitrine`: código, cursos, valor final, limite e vagas que restam, com a mesma contagem da cobrança).
  No resumo do checkout aparece um balão com o código, "Restam N cupons de 30" e a barra das vagas; com o curso da oferta
  escolhido, o cupom **já vem aplicado** (preço cheio riscado no balão, desconto no resumo) e "Remover" tira sem a página
  insistir. Sem curso escolhido, o botão do balão escolhe o curso e aplica. No celular, o balão fica na faixa do resumo,
  logo abaixo do Total. Nada se move sozinho e o número é o do servidor: nenhuma contagem regressiva inventada. Esgotado
  ou com o banco fora, o balão some e o checkout segue. Para tirar o código de público, apague o `'vitrine'`.
  Para ver quantos já usaram: `SELECT status, COUNT(*) FROM mcp_inscricoes WHERE cupom = 'NOV15' GROUP BY status`.
- **Testes**: `scripts/testar_meta_integracao.php` (bloco "cupom": 15 verificações com MariaDB e ÚnicoPag falsa, inclusive
  a 31ª recusada, o PIX vencido devolvendo a vaga e a corrida pela última vaga) e `scripts/testar_checkout.php`.
- **Publicar**: `scripts/publicacao-cupom.txt`.

## Pagar tudo: taxa de inscrição + matrícula no site (preparado em 08/10/2026, corrigido em 09/10, NÃO publicado)

**Situação:** construído e testado só na máquina; nada foi publicado, cobrado ou aplicado na escola. Todas as chaves novas
começam desligadas (`api/config.example.php`); desligado, o site faz o de hoje (só a taxa, sem parcelas, sem chamar a
escola para conferir a versão nem a Unicopag para simular). Decisões do dono de 08/10: copy literal da página da escola,
"Taxa de inscrição + matrícula, à vista" já marcada e "Só a taxa de inscrição" em segundo, também nos cursos sem turma
(fila da próxima turma, 90 dias para a primeira aula), cartão em até 12x com os juros do aluno numa cobrança só, PIX à
vista, vendedor e emissor da nota: O-CVB Filial Rio de Janeiro Ensino Ltda, CNPJ 67.733.551/0001-35.

**O que entra:** `api/lib/compra.php` (planos, valores, parcelas, cobrança, visão pública) e `api/lib/espera.php` (fila da
venda sem turma e rotina de 15 minutos em `comparecimentos.php`), `api/parcelas.php` (simulação `/installments` da
Unicopag), migração automática de 35 colunas em `mcp_inscricoes` e duas tabelas (`mcp_parcelas_cache`,
`mcp_parcelas_exibidas`), e-mails, comprovante, medição e painel novos, checkout (`static/checkout.js`,
`scripts/gerar_checkout.py`), página no layout da escola (`scripts/gerar_matricula_presencial.py`), turmas em
`oferta.json` (mantido à mão pela TI: o `cursos.json` é regravado pelo sincronizador), /reembolso/ e /termos/ (PT, EN, ES)
e três respostas do chat (`site/chat/chat.js`, publicado = o do ar com só as três respostas trocadas; a `faq-home.json`
do repositório tem as mesmas três, e não é publicada). A função da escola é a `docs/escola/matricula_rapida_v2.sql`
(versão 3, 957 linhas, sha256 `7d7a32e2…54c7`, com o campo `fila_espera`: quem pagou tudo entra antes de "só a taxa"),
aplicada só com o OK do dono (seção "v2: pagar tudo" em `docs/escola/README.md`).

**Geração (sempre por `scripts/pagar_tudo/gerar.sh`):** a home, o `chat.js` e as seis políticas **que estão no ar** ficam
em `docs/pagar-tudo/base-ar/` (com `SHA256SUMS`), porque a `site/index.html` e a `site/faq-home.json` do repositório têm
mudanças que não estão no ar. O script gera a página e as telas com o cabeçalho e o rodapé da home do ar (e devolve a
`site/index.html` ao Git), monta o `chat.js` = o do ar + só as três respostas (`trocar_respostas.py`; nunca a partir da
`faq-home.json`) e as políticas = as do ar + só os nossos trechos (`aplicar_textos.py`, com `POLITICAS_DATA`). Alvos:
`conferir-ar` (para se o ar mudou depois da base), `chat`, `pagina`, `checkout`, `politicas`, `passo3`; variáveis
`PLANO_COMPLETO_HTML`, `VENDA_SEM_TURMA_HTML`, `PARCELADO_HTML`. Estado no Git (chaves desligadas):
`POLITICAS_DATA=2026-10-08 scripts/pagar_tudo/gerar.sh chat pagina checkout politicas`.

**Ordem de publicação:** a da spec (3.5 e 10.14), com as listas prontas em `scripts/publicacao-pagar-tudo-passo*.txt`
(cada uma diz como gerar, a cópia do ar antes, a ordem e como desfazer): v2 na escola → passo 2 `db.php` sozinho (antes,
`SELECT VERSION();` no MySQL: a migração usa `ALGORITHM=INSTANT` ou `INPLACE, LOCK=NONE`, nunca `COPY`) → passo 3a o
`oferta.json` do passo 3 (`"sem_turma": {}`) → passo 3b o código desligado (módulos novos, o `lib.php`, os outros
`lib/*.php` com `publico.php` e `lib/turmas.php`, os endpoints com `turmas.php` e `painel.php`, o `checkout.js`) → passo
3c as telas do checkout com a opção 1 escondida, a nota legal de hoje e o `chat.js?v=` do ar (`gerar.sh passo3`) → teste
real de R$ 2,00 (`TESTE_CPFS` e `PLANO_COMPLETO_SO_TESTE = true`: só esses CPFs compram a opção 1) → passo 5 ligar à vista
(`PLANO_COMPLETO_HTML=1`) → passo 5b venda sem turma (`VENDA_SEM_TURMA_HTML=1`, `PLANO_COMPLETO_SEM_TURMA`) → passo 6
parcelado (`PARCELADO_HTML=1`, `PARCELAS_MAX = 12`, `"parcelado_no_ar": true`, só depois de uma compra de teste em 2x e
do OK do jurídico). Volta atrás: `PLANO_COMPLETO = false` (o checkout volta a só a taxa e à nota legal de hoje em
segundos); as páginas, pela cópia do ar feita antes de cada passo (`publicar_hostinger.sh --copiar-do-ar`), nunca pelo
Git (o `chat.js` e as políticas do Git não são os do ar).

**Onde ficam as chaves:** no servidor, só em `api/config-pagar-tudo.php` (fora do Git), que vem por último e aceita
apenas a lista `MCP_CHAVES_PAGAR_TUDO` de `api/lib/config.php` (inclusive `ESCOLA_MATRICULA_PAGA` e `TESTE_CPFS`). Nunca
mexer no `config.php` nem no `config-escola.php` (que guarda a chave da escola). Sem esse arquivo, tudo fica desligado.

**Situação (10/10/2026):** passo 5 publicado: página nova no padrão da escola e venda de tudo à vista ligada, conferidas
no ar (checkout com "Taxa de inscrição + matrícula, à vista — R$ 279,00" marcada, sem erro de JavaScript, sem rolagem
lateral). A v2 da escola foi aplicada pelo dono (versão 3). Faltam o teste real de R$ 2 com o CPF de teste e, depois do
jurídico, os passos 5b (venda sem turma) e 6 (parcelado).

**Situação anterior (09/10/2026, 16h45):** passos 2 e 3 publicados e conferidos no ar (32 arquivos iguais ao enviado, checkout
só com a taxa, opção 1 recusada com 422 `desligado`). Faltam: a v2 na escola (passo 1, no SQL Editor da escola, que
não está ao alcance dos conectores), o teste real de R$ 2,00 (passo 4) e a página nova com a venda de tudo à vista
(passo 5; decisão do dono: à vista agora, parcelado e venda sem turma depois do jurídico).

**Testes:** `php scripts/testar_checkout.php` (inclui `scripts/testar_pagar_tudo.php` e
`scripts/testar_pagar_tudo_emails.php`), `scripts/testar_meta_integracao.php` (com `MCP_TESTE_DB_PORTA` para um MariaDB
local fora da 3306; casos do pagar tudo no fim: PIX e 10x com o value sem juros, e o SQL de "Precisam de atenção"
executado no banco) e as suítes da v2 em `docs/escola/teste-local/` (`rodar_testes_v2.sh`, `rodar_testes_sem_turma.sh`,
que inclui a `14_testes_fila_pgtap.sql`). O `testar_checkout.php` não roda JavaScript: depois de mexer no `checkout.js`,
abrir o checkout no navegador nos dois estados (chaves ligadas e desligadas) antes de publicar.

**Fora desta construção (spec, seção 8):**
- a FAQ da home (`site/index.html`) ainda diz "R$ 100" e "pago depois na plataforma da escola": regerar com
  `gerar_faq_home.py` quando a outra construção liberar a home;
- textos que repetem o modelo antigo: bio, páginas em inglês e espanhol, criativos e anúncios (precisam acompanhar a copy
  nova antes de rodar verba);
- o botão "Estornar" no painel (E10): `mcp_unicopag_estornar()` existe, sem botão;
- o evento `MatriculaPaga`; o ajuste do "Encaixar" e do batimento na escola; mostrar na área do aluno as parcelas do
  `gatewayResponse`; mostrar em "Minha conta" a compra paga que espera turma; tirar do convite "sem inscrição" quem
  espera turma; a aba Matrícula rápida contar a vaga como o `FILTRO_VAGA` (pedidos à escola);
- v2.1 da função (P2 "Só a matrícula" ou fila única), nomes de arquivo com hash em `static/`, devolução pela API para a
  espera.

**Fora desta construção, registrado nas correções de 09/10 (aceito, não corrigido):**
- quatro respostas do `chat.js` do ar ainda falam do modelo antigo ("garantir a vaga com a inscrição de R$ 99" na
  escolaridade e em outras cidades; "plataforma da escola" na duração; "a secretaria confirma turma e horário" em online ou
  presencial): a regra desta construção é o `chat.js` do ar com só as três respostas da 1.16/10.3;
- o `chat.js` novo fica sob o `?v=aa00cac6d2` em 12 páginas do ar fora desta construção (home, história, equipe, bio, 404,
  privacidade, cookies, dia das crianças, doação, campanha do agasalho, doe e doe/obrigado), servido com `immutable`: quem
  já tem o arquivo em cache vê as respostas antigas no chat dessas páginas por até um ano;
- a descrição (`meta description`) da página de cursos muda (o `<title>` volta a ser o do ar, como manda a 1.1);
- a medição muda já no passo 3, com as chaves desligadas: o `Lead` passa de `content_category: matricula-cursos-presenciais`
  para `taxa-inscricao`, e `AddPaymentInfo`/`Purchase` ganham `content_category`, `plano`, `parcelas` e `estado_turma`.
  Antes do passo 3, conferir no Gerenciador da Meta se alguma conversão ou público usa a categoria antiga, e anotar a data;
- o assunto do e-mail do PIX "só a taxa" muda no passo 3: de "Falta só o PIX para garantir sua vaga em {curso}" para
  "Falta só o PIX para concluir sua inscrição em {curso}" (o texto novo evita "garantir a vaga" nos e-mails ao público);
- página publicada no passo 5 com `PLANO_COMPLETO` desligado depois (volta atrás): o passo 02 e a FAQ 2 continuam dizendo
  que a matrícula "pode ser paga junto"; o checkout já volta sozinho a só a taxa e à nota legal de hoje. Na volta atrás
  da página, republicar a cópia do ar.

## Contribuição opcional para a divulgação no checkout (07/10/2026)

Pedido do Matheus: no passo "3 Pagamento" do checkout, a opção de o aluno ajudar a divulgar os cursos para chegarem
a mais pessoas, começando um teste com R$ 14,90.

- **Na página**: segundo cartão opcional, logo abaixo do de custos de processamento: "Quero ajudar a divulgar os
  cursos", "Opcional. O valor vai para a divulgação dos cursos, para que cheguem a mais pessoas." e "+ R$ 14,90".
  Começa sempre desmarcado. Marcado, entra a linha "Divulgação dos cursos" no resumo, e o total e o botão sobem
  (R$ 113,90; R$ 118,85 com os custos). Prévias em `docs/previas/checkout-divulgacao-computador.png`,
  `checkout-divulgacao-resumo.png` e `checkout-divulgacao-celular.png`.
- **Onde mais aparece, em linha própria**: tela Parabéns ("incluindo R$ 14,90 de contribuição para a divulgação dos
  cursos"), e-mail do PIX aberto, e-mail de inscrição paga (com obrigado próprio), aviso à secretaria ("inscrição
  R$ 99,00 + divulgação R$ 14,90"), comprovante em PDF ("Contribuição para a divulgação") e ficha da inscrição no
  portal. A planilha CSV continua com o valor total.
- **Valor**: `divulgacao_centavos` em `cursos.json` (1490). Para trocar o valor do teste: mudar ali, rodar
  `scripts/gerar_checkout.py` (o valor vem no HTML, para a opção não aparecer "pulando" na tela) e publicar
  `cursos.json` e `checkout/index.html`. No servidor, `DIVULGACAO_CENTAVOS` no `config.php` vale por cima do
  catálogo, e `0` tira a opção do checkout sem publicar nada (o `checkout.js` esconde o cartão). O
  `scripts/sincronizar_catalogo.py` mantém o valor que estiver no arquivo.
- **Cobrança**: item próprio no carrinho da ÚnicoPag (`hash` `divulgacao`, "Contribuição para a divulgação dos
  cursos (opcional)"), somado ao `amount`, e `metadata.ajuda_divulgacao`. A página manda o valor que mostrou, e o
  servidor só cobra se for o valor de agora: se o valor mudou (ou a opção saiu) depois que a página abriu, responde
  422 com o valor novo, a página atualiza o total e pede para pagar de novo. Nunca se cobra um total diferente do que
  a pessoa viu. O reaproveitamento do PIX pendente passou a exigir os mesmos opcionais (custos e contribuição), além
  do mesmo total. Os custos de processamento continuam calculados só sobre a inscrição.
- **Banco**: duas colunas novas em `mcp_inscricoes`, criadas sozinhas na primeira requisição depois do deploy
  (`MCP_DB_VERSAO` mudou): `divulgacao_centavos` (o valor cobrado; 0 = não quis) e `divulgacao_oferta_centavos` (o
  valor que o checkout ofereceu; nulo = a opção não apareceu: inscrição antiga, opção desligada ou página antiga em
  cache). O `total_centavos` já inclui a contribuição. Se o `pagamentos.php` novo rodar com o esquema antigo
  (opcache, logo depois do deploy), a inscrição é gravada sem as duas colunas, com o total certo, porque a cobrança
  já existe no provedor.
- **Medir o teste**: no Início do portal da secretaria, o cartão "Contribuição para a divulgação" mostra, por valor
  oferecido, quantas inscrições pagas viram a opção, quantas contribuíram (com a porcentagem) e quanto somou, desde
  quando. Estornos não entram. Para testar outro valor, basta trocar o valor: cada um aparece em sua linha.
- **Escola**: nada muda. A função `matricula_rapida` lança como taxa só o `valor_centavos` (a inscrição); o
  `total_centavos` vai só como informação (`total_cobrado_centavos`).
- **Medição**: o `value` do `AddPaymentInfo` e do `Purchase` (Pixel, GA4 e API de Conversões) é o total pago, com os
  opcionais; o `Lead` segue com o valor da inscrição (`docs/rastreamento.md`).
- **Reembolso**: a política, nas três línguas (`site/politicas.json`), ganhou em "Como o valor volta" a frase de que
  a devolução é sempre do valor inteiro pago: a inscrição e, se escolhidos, os custos e a contribuição. A data de
  revisão mudou só nesta política (07/10/2026; o gerador passou a aceitar `paginas.<chave>.revisao`). O texto dos 7
  dias na página de matrícula (`GARANTIA_7_DIAS`) já dizia que "o valor pago volta por inteiro" e não mudou.
- **Páginas atualizadas sem o PR #63**: o cabeçalho e o rodapé da home na `main` já têm os links de Transparência do
  PR #63, que ainda não está no ar. Para não publicá-los junto, as seis páginas do checkout e a `/reembolso/` levam
  só a mudança da contribuição sobre o que está no ar, conferidas contra os geradores: a única diferença que sobra é
  a do PR #63 (as mesmas 11 linhas de antes). Quem publicar o PR #63 regenera tudo.
- **Testes**: `scripts/testar_checkout.php` (361; 11 novos: valor do catálogo, e-mails, visão pública, comprovante e
  o pior caso do PDF cabendo no A4); `scripts/testar_meta_integracao.php` (52; 12 novos, com MariaDB local e
  ÚnicoPag falsa: cobrança com o item, colunas, reaproveitamento, valor desatualizado, página antiga, e-mails,
  Purchase com o total, a conta do painel e a gravação sem as colunas); no navegador (Chromium, computador e
  celular), 9 verificações: total e botão, PIX com o item, tela Parabéns, valor desatualizado e sem rolagem lateral.
  `scripts/previsualizar_comprovante.php` põe a contribuição no pior caso (cabe com espaçamento 0,78).
- **Publicar**, em duas etapas por causa do banco: primeiro `scripts/publicacao-divulgacao-banco.txt` (só o
  `db.php`) e uma chamada a `status.php` que abre o banco e roda a migração; depois de uns minutos,
  `scripts/publicacao-divulgacao.txt` (catálogo, módulos, endpoints, `checkout.js`, as seis páginas do checkout e as
  três de reembolso, nessa ordem) e limpar o cache.
- **Publicado em 07/10/2026, com OK do Matheus**: os 21 arquivos no ar eram iguais aos do Git de antes da mudança
  (cópia em `--copiar-do-ar` antes de sobrescrever). Etapa 1 às 17h04 (Brasília): `db.php` e `status.php` abrindo o
  banco sem erro (404), de novo depois de 75 s (opcache). Etapa 2 às 17h06, cache limpo em seguida. Conferido no
  ar: os 21 arquivos do servidor iguais aos do Git; `info.php` com 1490; `pagamentos.php` recusando valor
  desatualizado já na validação (422, sem banco, cobrança nem e-mail); checkout com a opção e o `checkout.js` novo
  nas seis páginas; reembolso nas três línguas com a frase e a data; e, no navegador (computador e celular), a opção
  desmarcada com "+ R$ 14,90" e o total indo de R$ 99,00 para R$ 113,90 ao marcar, sem erro de JavaScript.

## Matrícula paga entra na plataforma da escola (28/09/2026)

Assim que a Unicopag confirma a inscrição de R$ 99, o site chama a função
`public.matricula_rapida` no banco da escola (Supabase `wrckokgdtiwvxapqzkki`), com a chave
secreta. A função:

1. acha o aluno pelo CPF ou cria a conta;
2. matricula na próxima turma aberta do curso, com a taxa confirmada e o pagamento `TAXA` registrado;
3. devolve o resultado.

O aluno vê na tela Parabéns e no e-mail que está matriculado e em qual turma. Se a conta é nova,
recebe um botão "Criar minha senha": é um link único da própria escola, válido por 72 horas, e a
senha nunca é os 4 últimos dígitos do CPF. Se ele já tinha conta, é orientado a entrar com a senha
de sempre. Sem turma aberta, só a conta é criada, e a secretaria matricula depois.

O aviso à secretaria ganhou uma linha "Escola" que diz o que aconteceu: matriculado em tal turma,
sem turma aberta, ou "NÃO MATRICULADO" com o motivo.

- **Onde está o código:** `api/lib/escola.php`, `publico.php`, `email.php` e `static/checkout.js`.
- **A chave:** fica em `api/config-escola.php`, só no servidor e fora do Git; o `config.php` não
  muda. Sem esse arquivo, o site continua na versão B (a secretaria escreve para o aluno).
- **SQL, diagnósticos, testes, limpeza e como desfazer:** [`docs/escola/README.md`](docs/escola/README.md).
- **Testes:**
  - 84 testes pgTAP da função numa cópia local do banco da escola;
  - os testes de `scripts/testar_checkout.php` (291 em 30/09/2026);
  - 21 testes de ponta a ponta em `scripts/testar_escola_integracao.php` (site → PostgREST local
    → cópia da escola), com a consulta das aulas do ponto da sede.

## Portal da secretaria (29/09/2026)

O antigo painel da equipe (`api/painel.php`) virou o portal da secretaria. O menu no cabeçalho tem
estas seções:

- **Início:** quatro números que pedem ação, cada um levando à lista dele:
  - inscrições pagas, com as dos últimos 7 dias;
  - as que precisam de atenção;
  - quem pagou e ainda não disse os horários;
  - mensagens novas do chat.

  Abaixo ficam as últimas inscrições pagas, com a situação na escola, as mensagens recentes e os
  horários mais pedidos em todos os cursos.
- **Inscrições** (`?v=inscricoes`):
  - filtros com a contagem de cada um: Pagas, Precisam de atenção, Sem horários, Aguardando
    pagamento e Todas. "Precisam de atenção" são as pagas em que a matrícula na escola não foi
    feita, falhou, ficou sem turma aberta ou encontrou a taxa já paga;
  - busca por nome, e-mail, telefone (4 dígitos ou mais) ou CPF (11 dígitos), e filtro por curso;
  - "Baixar planilha": um CSV do que está na tela, **sem CPF**, porque o arquivo costuma circular.
- **Ficha da inscrição** (`?v=inscricao&id=N`), com estes quadros:
  - o aluno, com CPF;
  - o pagamento;
  - a matrícula na escola: a situação, o que fazer e se a conta foi criada pelo site ou já existia;
  - os horários;
  - o histórico, em palavras da secretaria, sem IP nem detalhe técnico.

  Quem pagou e ainda não disse os horários tem o botão **"Mandar lembrete agora"**:
  - manda o mesmo e-mail dos lembretes automáticos;
  - sai no máximo um lembrete a cada 24 horas, somando os automáticos;
  - o histórico registra quem mandou;
  - usa a mesma trava do cron, então um clique duplo ou a rodada da hora não mandam dois e-mails.
- **Horários dos alunos** (`?v=horarios`): o mapa e a lista do questionário, como antes. O nome do
  aluno abre a ficha, e o aviso de quem falta leva à lista "Sem horários".
- **Mensagens do chat** (`?v=mensagens`): a lista e as respostas de antes. Os endereços antigos
  (`painel.php?f=…` e `?id=…`) continuam valendo.
- **Ponto da sede** (`?v=ponto`): horas doadas por voluntários e diretoria, presença dos outros
  vínculos, presenças dos alunos nas aulas e aparelhos da recepção. O número no menu soma as saídas
  esquecidas e os termos de adesão pendentes. Veja a seção
  [Ponto da sede e comprovante de comparecimento](#ponto-da-sede-e-comprovante-de-comparecimento-29092026).
- **Plataforma da escola:** link para `ESCOLA_URL/login`, em outra aba.

Os números no menu são vermelhos quando pedem ação (inscrições com atenção, mensagens novas) e
cinza para quem ainda não disse os horários. No celular:
- o menu rola de lado, com sombra na borda quando há mais itens;
- o menu abre já na seção atual;
- as tabelas viram cartões.

- **Acesso:** como antes. O link de entrada vai por e-mail para os endereços de `PAINEL_EMAILS` (sem
  ele, `EMAIL_CONTATO` e `EMAIL_SECRETARIA`), e a sessão dura 12 h.
- **Código:**
  - `api/painel.php`: as telas;
  - `api/lib/secretaria.php`: consultas, situação na escola, histórico, lembrete à mão e planilha.
- **Testes:**
  - 18 dos 291 testes de `scripts/testar_checkout.php`;
  - 29 dos 88 testes de `scripts/testar_horarios_integracao.php`: início, menu, filtros, busca,
    planilha, ficha e o lembrete à mão com as travas.
- **Para publicar:** `api/painel.php`, `api/lib.php`, `api/lib/secretaria.php` (novo),
  `api/lib/horarios.php`, `api/lib/email.php` e `api/lib/painel.php`. Vai junto com o ponto da sede,
  na ordem da lista daquela seção.
- **Situação:** pronto e testado localmente, com capturas no computador e no celular. Publicar só
  com o OK do Matheus.

## Turmas sob demanda: grupos, inglês e jovens (04/10/2026)

Alguns cursos só abrem quando juntamos alunos suficientes. A página de matrícula ganhou a seção
**Turmas sob demanda** (`#turmas-sob-demanda`, logo depois do catálogo) para três públicos:

- **grupos fechados**: empresas, escolas, igrejas, condomínios ou amigos com 15 a 30 alunos, em qualquer curso;
- **cursos em inglês**: qualquer curso, com professor ou tradutor;
- **primeiros socorros para jovens de 12 a 14 anos**: curso que existe só sob demanda, fora do catálogo da escola.

Regras combinadas com o Matheus em 04/10:

- turma de **15 a 30 alunos**, no **mesmo valor por pessoa** dos cursos do catálogo;
- aulas **na sede**; em outro local, só com aprovação;
- **quem já tem o grupo tem prioridade**. Quem não tem entra na lista de interesse e é avisado quando a turma fechar.

**Um formulário só**, e o número de alunos decide o que acontece:

| Alunos | Curso e idioma | O que acontece |
| --- | --- | --- |
| 15 ou mais | qualquer | **Pedido de turma fechada**. A secretaria responde em até 3 dias úteis com as datas. |
| menos de 15 | em inglês, ou o curso dos jovens | **Lista de interesse** daquele curso naquele idioma. A turma abre quando a soma chega a 15. |
| menos de 15 | curso do catálogo, em português | Não entra em lista: o curso já tem turma aberta, e o botão vira "Fazer matrícula agora". |

Mais de 30 alunos vale, e a secretaria divide em mais de uma turma (limite de 300 no formulário).
Nada é cobrado nesta etapa. Para o curso dos jovens, quem preenche é o responsável ou a
instituição: nenhum dado do jovem é pedido.

Onde mais aparece na página:

- uma linha no topo ("Empresas, grupos de 15 pessoas ou mais e turmas em inglês: feche sua turma");
- um link em cada curso do catálogo ("Monte uma turma"), que abre o formulário com o curso escolhido;
- três perguntas novas no FAQ, que também entram no FAQPage dos dados estruturados.

**Link para anúncio:**
`/matricula-cursos-presenciais/?turma=1&turma_curso=suporte-basico-de-vida&idioma=en&alunos=15` abre a
seção com o formulário já preenchido.

**Portal da secretaria** (`?v=turmas`, item "Turmas sob demanda" no menu). O número no menu soma os
pedidos de turma fechada ainda sem resposta e as listas que já chegaram a 15. A tela tem:

- **pedidos de turma fechada**, com instituição, WhatsApp clicável, local (com o selo "Fora da sede")
  e período preferido. A situação de cada pedido muda ali mesmo: Novo, Em contato, Turma marcada ou Arquivado;
- **listas de interesse** por curso e idioma, com a barra de progresso até 15 e o selo "Pronta para abrir";
- a **lista de um curso** (`&curso=…&idioma=…`), com quem está nela, a planilha para avisar todos e o
  botão "Mudar todos", que marca todos os pedidos em aberto da lista de uma vez quando a turma abre.

A planilha não leva IP e neutraliza fórmulas.

**E-mails.** O aviso vai para `EMAIL_SECRETARIA` (sem ele, para `EMAIL_CONTATO`), com responder-para de
quem pediu. O assunto começa com `[Turma fechada]`, `[Lista de interesse]` ou, quando a soma chega a 15,
`[Lista completa]`. A pessoa recebe a confirmação com o protocolo `TS-aammdd-NNNN`, o que acontece agora e
o valor por aluno.

**Medição.** O envio dispara `SubmitApplication` no Pixel e `turma_pedido` no GA4 (com `turma_tipo`, `curso`,
`idioma` e `alunos`). A API de Conversões manda o mesmo `SubmitApplication`, com o mesmo id e só com "sim" para
marketing, como o `Contact` do chat. Não é `Lead`: o `Lead` e o `generate_lead` são do funil pago do checkout,
e misturar pedidos de turma neles atrapalharia a otimização dos anúncios de matrícula (corrigido em 04/10,
depois da publicação; até então o formulário mandava `Lead`).

**Soma da lista:** cada e-mail conta uma vez, pelo maior pedido em aberto. Quem reenvia o formulário não
infla a lista nem dispara um falso "lista completa". O "Mudar todos" só mexe nos pedidos que estavam na tela
(id até o maior mostrado): quem entrou na lista depois continua nela. Uma lista de curso que saiu do catálogo
continua abrindo no portal. As três correções vieram da revisão adversarial de 04/10 e foram **publicadas em
04/10, às 18h37 (Brasília)**, com o OK do Matheus, junto com o evento novo (`SubmitApplication`/`turma_pedido`).

- **Lista:** 5 arquivos, em `scripts/publicacao-turmas-correcoes.txt`.
- **Antes:** os 5 foram copiados do ar e eram idênticos aos da `main` (6855c15).
- **Conferência:** 33 de 33.
  - O `turmas.js` no ar tem o hash novo.
  - O formulário funciona no Chromium, no computador e no celular.
  - O portal abre (`?v=turmas`).
- **Desfazer:** `scripts/desfazer_publicacao.sh 6855c15 scripts/publicacao-turmas-correcoes.txt`.

**Proteções:** as mesmas do chat de contato. Só aceita POST JSON vindo do próprio site, tem campo
armadilha e freios de 6 pedidos por IP e 4 por e-mail, por hora.

**Código:**

- `api/lib/turmas.php`: regras, conferência, banco, e-mails e planilha;
- `api/turmas.php`: o endpoint;
- `pn_turmas` em `api/painel.php`: a tela do portal;
- `mcp_meta_turma` em `api/lib/meta.php`: o evento da API de Conversões;
- `static/turmas.js`: o formulário;
- a seção da página: `scripts/gerar_matricula_presencial.py`.

O mínimo, o máximo e o curso dos jovens estão em `lib/turmas.php` e repetidos no gerador.
`scripts/testar_checkout.php` confere que os dois batem.

**Tabela:** `mcp_turmas_pedidos`, criada sozinha na primeira requisição depois do deploy (`MCP_DB_VERSAO`
mudou).

**Testes:**

- 17 dos 350 testes de `scripts/testar_checkout.php`: regras, conferência, e-mails, planilha e a página
  conferida contra o servidor;
- `scripts/testar_turmas_integracao.php`, 22 testes contra MariaDB local: API, banco, e-mails e portal,
  inclusive a mudança de situação e o "Mudar todos";
- os testes de integração que já existiam (horários, ponto, avisos, meta e doação) passam com o menu novo;
- formulário testado no navegador (Chromium) no computador e no celular: turma fechada, matrícula na hora,
  lista em inglês, envio e o link "Monte uma turma" de um curso.

**Não testado:** e-mails de verdade pelo Resend (no teste, o envio cai num `sendmail` falso) e o evento na
Meta.

**Para publicar** (a lista está em `scripts/publicacao-turmas.txt`; nesta ordem: os módulos de `lib/` antes
do `lib.php`, que passa a exigir `lib/turmas.php`, e a página por último):

```
scripts/publicar_hostinger.sh site/matricula-cursos-presenciais/api/lib/turmas.php \
  site/matricula-cursos-presenciais/api/lib/meta.php site/matricula-cursos-presenciais/api/lib/db.php \
  site/matricula-cursos-presenciais/api/lib.php site/matricula-cursos-presenciais/api/turmas.php \
  site/matricula-cursos-presenciais/api/painel.php site/matricula-cursos-presenciais/static/turmas.js \
  site/matricula-cursos-presenciais/index.html
```

Depois, limpar o cache e conferir: o portal abre em `?v=turmas`, e um pedido de teste chega à secretaria.
Arquive o pedido de teste no portal.

**Situação: publicado em 04/10/2026, às 18h22 (Brasília),** com o OK do Matheus, a partir da `main` depois do
PR #53, na ordem de `scripts/publicacao-turmas.txt`.

- **Antes:** os 5 arquivos que já existiam foram copiados do ar e eram idênticos aos da `main`; os outros 3
  eram novos.
- **Envio:** os 8 arquivos subiram em 11 segundos, e o cache foi limpo.
- **Conferência no ar:** `scripts/conferir_publicacao.sh scripts/publicacao-turmas.txt` deu 33 de 33.
  - A página e o `turmas.js` estão iguais aos do repositório.
  - O `api/turmas.php` responde 405 a GET.
  - O `api/lib/turmas.php` está bloqueado (403).
  - O ponto continua respondendo 200, o que prova que a migração da tabela nova rodou.
  - Pedidos que param na validação foram conferidos em produção, sem gravar nada: matrícula na hora em
    português, curso inexistente, endereço faltando e outro site (403).
  - No navegador (Chromium, computador e celular), o link de anúncio preenche o formulário, o catálogo
    continua abrindo no primeiro curso e não há erro de JavaScript.
- **Não feito:** nenhum pedido de verdade foi enviado, para não mandar e-mail falso à secretaria. O primeiro
  pedido real confirma o envio dos e-mails e a gravação.
- **Desfazer:** `scripts/desfazer_publicacao.sh 9a9049f scripts/publicacao-turmas.txt`. A tabela fica no
  banco, e o código anterior não a usa.

**Próximos passos possíveis:**

- botão "Avisar todos que a turma abriu", que manda a data e o link do checkout a quem está na lista;
- página em `/en/` para os cursos em inglês;
- pagamento da turma fechada por um link único do responsável.

## Ponto da sede e comprovante de comparecimento (29/09/2026)

Quem chega à sede registra a chegada em `cruzvermelhariodejaneiro.org/ponto/`, que leva a
`/matricula-cursos-presenciais/ponto/`:
- **colaboradores** registram entrada e saída, e as horas doadas à instituição somam no portal da
  secretaria;
- **alunos** registram a chegada à aula presencial do dia e, quando a aula termina, recebem o
  comprovante de comparecimento para baixar e por e-mail.

A pessoa se identifica pelo CPF. Quem é colaborador e aluno vê as duas coisas.

- **Dois jeitos de registrar,** na mesma página:
  - **aparelho da recepção:** um tablet ou computador que a secretaria liberou no portal (Ponto da
    sede → Aparelhos e QR code → "Liberar este aparelho"). Ele mostra um teclado numérico grande e
    volta sozinho para o início depois de cada registro. A liberação é um cookie assinado de 400 dias
    e pode ser desativada no portal a qualquer hora;
  - **celular da pessoa:** pelo QR code do cartaz para imprimir em A4
    (`/matricula-cursos-presenciais/ponto/cartaz/`). Só vale com a localização do celular a até
    150 m da sede, com uma folga de até 100 m pela imprecisão do GPS. O site guarda só a distância,
    nunca a localização. A pessoa pode marcar "Lembrar de mim neste celular": o CPF fica cifrado
    num cookie de 180 dias.
- **Colaboradores:**
  - a secretaria cadastra cada um no portal, com nome, CPF, **vínculo**, função e contatos (veja
    [Vínculo e termo de adesão](#vínculo-e-termo-de-adesão-30092026));
  - no ponto, o colaborador vê se está na sede e desde quando e o botão "Registrar entrada" ou
    "Registrar saída". Voluntários e diretoria veem também as horas doadas de hoje e do mês;
  - contam só os pares entrada–saída, com pelo menos 1 minuto entre as duas;
  - uma entrada de voluntário sem saída há mais de 16 horas é uma **saída esquecida**. Ela não conta, a
    pessoa pode registrar outra entrada, e o número aparece no menu do portal até a secretaria corrigir.
- **Alunos:**
  - o site pergunta à escola, pela função `aulas_do_aluno` (só leitura), as aulas daquele CPF no dia:
    curso, data e horário vêm da agenda da turma na escola (`AulaData`). Matrícula cancelada ou
    estornada e turma cancelada não entram;
  - dá para registrar a chegada de 3 horas antes do início até o fim da aula, uma vez por aula;
  - o horário é lido do texto da escola ("18:00 - 22:00", "9h às 12h", "18h30-22h"). Se não der
    para ler, a aula vale o dia todo e termina às 23:59;
  - só quem registrou presença recebe comprovante, e só depois que a aula termina.
- **O comprovante de comparecimento:**
  - é um PDF no desenho do comprovante de inscrição, com o aluno e o CPF, o curso, o dia e o horário
    da aula, a hora da chegada, o local e um código de conferência;
  - a página pessoal `/matricula-cursos-presenciais/comparecimento/?t=…` libera o botão "Baixar
    comprovante (PDF)" quando a aula termina, sem recarregar. O link vai por e-mail; a tela do ponto não
    o mostra, nem no celular (desde 30/09/2026: quem soubesse o CPF de outra pessoa chegaria ao nome
    completo dela e ao PDF) nem no aparelho da recepção;
  - o e-mail com o PDF anexado vai para o e-mail que a escola tem do aluno. Quem manda é
    `api/comparecimentos.php`, rodado pelo cron da Hostinger a cada 15 minutos. São até 5 tentativas
    por presença, para aulas dos últimos 30 dias. Só linha de comando; por HTTP responde 404 e o
    `.htaccess` nega.
- **Conferência:** em `cruzvermelhariodejaneiro.org/conferir/`, que leva a
  `/matricula-cursos-presenciais/conferir/`, quem recebe um comprovante ou uma declaração de horas
  digita o código de 8 caracteres (ex.: `K7QM-3XPD`). A página mostra se o documento é verdadeiro,
  com o nome, o CPF mascarado (`***.456.789-**`) e os dados. Presença cancelada aparece como
  cancelada. Cada IP pode consultar 30 vezes a cada 10 minutos. O `/verificar` continua sendo da
  auditoria.
- **No portal da secretaria,** a seção **Ponto da sede** (`api/painel.php?v=ponto`) tem três abas:
  - **Colaboradores:**
    - o mês, com setas para os anteriores;
    - quem está na sede agora, de todos os vínculos;
    - horas e dias de cada voluntário e da diretoria, com as saídas esquecidas e os termos pendentes;
    - em lista à parte, a presença de empregados, terceirizados e outros, sem horas;
    - a planilha CSV das horas do mês, sem CPF e só com voluntários e diretoria.

    A ficha de voluntário ou diretoria (`?v=colaborador&id=N`) mostra o termo de adesão e edita o
    cadastro. Ela lista os registros do mês com "Corrigir" e "Apagar", lança horas à mão e emite a
    **declaração de horas voluntárias** em PDF, com código de conferência, depois que o termo está
    registrado. Correções e lançamentos pedem motivo, valem até 16 horas por turno e não podem
    sobrepor outro registro. O histórico do ajuste fica no registro. A ficha dos outros vínculos
    mostra só a presença;
  - **Alunos nas aulas:** as presenças de cada dia e a situação do comprovante: sai às HH:MM, pronto,
    enviado, envio falhou, sem e-mail ou cancelada. Cada presença tem "Ver" e "Cancelar". Cancelada,
    o comprovante deixa de baixar e de valer;
  - **Aparelhos e QR code:** liberar o aparelho em uso, abrir o cartaz para imprimir e desativar
    aparelhos.
- **Segurança:**
  - depois de conferir o CPF e o local, o servidor devolve uma sessão de 3 minutos cifrada
    (AES-256-GCM). Quem mexe no aparelho da recepção não lê o CPF nem o e-mail de quem usou antes, e
    ninguém consegue alterar a sessão;
  - consultas de CPF: até 15 a cada 10 minutos por IP no celular, 240 por aparelho da sede;
  - para um CPF sem aula no dia, a escola não devolve o nome, então a consulta não revela quem é aluno;
  - no portal, tudo passa pela sessão e pelo CSRF de sempre e fica no histórico (`mcp_eventos`);
  - a página do ponto não carrega Analytics, Pixel nem o chat.
- **Configuração:** nada obrigatório. `PONTO_SEDE_LAT`, `PONTO_SEDE_LNG` e `PONTO_RAIO_METROS`, no
  `api/config.php` do servidor, trocam o ponto da sede e o raio. O padrão é a Praça da Cruz Vermelha,
  10 (-22.91132, -43.18779, pelo OpenStreetMap) e 150 m. A consulta às aulas usa a chave da escola
  que já está em `api/config-escola.php`, com a URL de `ESCOLA_API_URL` trocando `matricula_rapida`
  por `aulas_do_aluno`.
- **Código:**
  - `api/lib/ponto.php`: regras do ponto, aparelhos, sessão, relatórios, correções e declaração de horas;
  - `api/lib/presenca.php`: consulta à escola, horário da aula, presenças, comprovante, e-mail e conferência;
  - `api/lib/declaracao.php`: códigos de conferência e o PDF das declarações;
  - `api/ponto.php`, `api/comparecimento.php` e `api/conferir.php`: as APIs;
  - `api/comparecimentos.php`: o cron dos e-mails;
  - `api/painel.php`: a seção Ponto da sede;
  - `static/ponto.js` e `ponto.css`: a página do ponto;
  - `static/checkout.js` e `checkout.css`: as páginas do comprovante e da conferência;
  - `scripts/gerar_checkout.py`: gera `ponto/`, `ponto/cartaz/`, `comparecimento/` e `conferir/`;
  - tabelas `mcp_colaboradores`, `mcp_ponto`, `mcp_ponto_aparelhos`, `mcp_presencas` e
    `mcp_declaracoes_horas`, criadas sozinhas na primeira chamada;
  - na escola: `docs/escola/aulas_do_aluno.sql` ([`docs/escola/README.md`](docs/escola/README.md#aulas-do-aluno-para-o-ponto-da-sede)).
- **Testes:**
  - 29 dos 291 testes de `scripts/testar_checkout.php`: horário da aula, janela, distância, códigos
    e PDFs;
  - 100 testes de ponta a ponta em `scripts/testar_ponto_integracao.php`, com uma escola falsa:
    - aparelho e celular;
    - entrada, saída e saída esquecida;
    - presença, comprovante e e-mail;
    - conferência;
    - portal, com correções, lançamentos, declaração e cancelamento.

    Para rodar: `MCP_CONFIG_ARQUIVO=/caminho/config-teste.php php scripts/testar_ponto_integracao.php`.
    O teste recusa banco que não seja local e apaga no fim o que criou;
  - 24 testes pgTAP de `aulas_do_aluno` e o passo 7 de `scripts/testar_escola_integracao.php`, com a
    chamada de verdade pelo PostgREST local.
- **Para publicar,** junto com o portal da secretaria e nesta ordem:
  1. antes de tudo, aplicar `docs/escola/aulas_do_aluno.sql` no banco da escola. Sem a função, o
     ponto dos colaboradores funciona, e o aluno vê "Não conseguimos consultar as aulas na escola agora";
  2. `api/lib/secretaria.php`, `declaracao.php`, `ponto.php` e `presenca.php` (novos), e
     `api/lib/db.php`, `email.php` e `painel.php`;
  3. `api/lib.php`;
  4. `api/painel.php` e `api/lib/horarios.php`;
  5. `api/ponto.php`, `comparecimento.php`, `conferir.php` e `comparecimentos.php` (novos) e `api/.htaccess`;
  6. `static/ponto.css` e `ponto.js` (novos), `checkout.css` e `checkout.js`;
  7. as páginas `checkout/`, `pendente/`, `parabens/` e `horarios/`, e as novas `ponto/`,
     `ponto/cartaz/`, `comparecimento/` e `conferir/`;
  8. o `.htaccess` da raiz do site (atalhos `/ponto/` e `/conferir/`), e limpar o cache;
  9. criar o cron a cada 15 minutos:
     `/opt/alt/php83/usr/bin/php /home/u448697994/domains/cruzvermelhariodejaneiro.org/public_html/matricula-cursos-presenciais/api/comparecimentos.php`.
- **Na sede:** imprimir o cartaz, liberar o tablet da recepção no portal e cadastrar os colaboradores.
- **Situação:** pronto e testado localmente, com capturas no tablet, no celular, nos PDFs e no portal.
  Publicado em 30/09/2026 com o vínculo e as políticas (versão `a237b7b`).

### Vínculo e termo de adesão (30/09/2026)

Do presidente ao pessoal da limpeza, todo mundo registra no ponto quando chega e quando vai embora.
Cada vínculo tem uma regra, para a instituição ficar coberta.

| Vínculo | O que o ponto faz | O que não faz |
|---|---|---|
| **Voluntário** e **Diretoria (voluntária)** | soma as horas doadas, emite a declaração de horas e pede o termo de adesão (Lei 9.608/1998) | nunca serve para cobrar horário nem punir |
| **Empregado (CLT)**, **Terceirizado** e **Outro** (estagiário, prestador de serviço) | registra só a presença na sede, por segurança | não soma horas, não tem correção, lançamento nem declaração; não é o ponto oficial dos empregados |

- **Por que assim:**
  - voluntariado sem termo de adesão e com cobrança de horário é o que costuma virar pedido de vínculo
    de emprego na Justiça do Trabalho;
  - o ponto oficial de empregado tem regras próprias (Portaria MTP 671/2021): sistema registrado,
    comprovante a cada marcação, nenhuma marcação apagada ou alterada. O nosso deixa a secretaria
    corrigir, de propósito, porque foi feito para voluntários. Por isso não soma horas de empregado:
    não vira um segundo registro de jornada;
  - as horas dos voluntários e da diretoria dão ao contador o número para reconhecer o trabalho
    voluntário no balanço (ITG 2002).
- **Termo de adesão ao serviço voluntário:**
  - na ficha do voluntário, "Imprimir o termo para assinar" gera o PDF preenchido, em duas páginas.
    Ele traz a entidade (com CNPJ), o voluntário (com CPF e contatos) e 11 cláusulas:
    - objeto, com a função;
    - natureza gratuita e sem vínculo empregatício (art. 1º);
    - dias e horários combinados;
    - registro das horas só para reconhecer, declarar e prestar contas;
    - ressarcimento de despesas autorizadas (art. 3º);
    - compromissos das duas partes e dados pessoais (LGPD);
    - vigência e desligamento, voluntário com menos de 18 anos e foro;
  - a data e as assinaturas ficam em branco na via impressa: voluntário, quem representa a
    instituição e, se for menor de idade, o responsável legal. Há espaço para rubricas e numeração de
    páginas;
  - assinado o termo, a secretaria registra a data no portal. Ficam gravados o modelo do texto
    (`2026-09`) e quem registrou, e o registro entra no histórico. A data pode ser corrigida ou o
    registro removido;
  - **sem o termo registrado, a declaração de horas não sai.** Com ele, a declaração diz que o serviço
    foi prestado "nos termos da Lei nº 9.608/1998 e do termo de adesão assinado em …, sem vínculo
    empregatício". A conferência pública (`/conferir/`) também mostra a data do termo;
  - voluntário sem termo aparece com o selo "Termo pendente" na lista. O número de pendentes aparece
    no quadro, no menu (junto com as saídas esquecidas) e no Início. No ponto, a pessoa vê "Seu termo
    de adesão ao voluntariado ainda não foi registrado. Fale com a secretaria.";
  - **o modelo do termo deve passar pela revisão do jurídico da instituição antes do primeiro uso.** O
    texto está em `mcp_ponto_termo_conteudo()` (`api/lib/ponto.php`). Mudou o texto, muda
    `MCP_PONTO_TERMO_MODELO`.
- **Presença de empregados, terceirizados e outros:**
  - aparece numa lista à parte ("Empregados, terceirizados e outros · só presença");
  - na ficha deles, só a presença do mês;
  - fica fora da planilha de horas e é apagada depois de 90 dias pela rotina `api/comparecimentos.php`
    (a mesma dos comprovantes);
  - a natureza de cada registro fica gravada na entrada (`mcp_ponto.voluntario`). Mudar o vínculo
    depois não transforma presença em horas nem apaga horas antigas.
- **Desligamento:** ao desmarcar "Ativo", a data do desligamento fica registrada (`desligado_em`) e
  some ao reativar.
- **Políticas:** a Política de Privacidade (pt, en e es) ganhou duas atividades:
  - "Ponto da sede: voluntários, diretoria e equipe";
  - "Presença nas aulas presenciais".

  A seção de compartilhamento cita a consulta das aulas à escola. Na guarda:
  - horas de voluntários, até 5 anos depois do fim do voluntariado;
  - presença dos outros vínculos, 90 dias;
  - presença nas aulas, o prazo da matrícula.

  A Política de Cookies lista `mcp_ponto_aparelho` e `mcp_ponto_pessoa`. Tudo é gerado de
  `site/politicas.json` por `scripts/gerar_politicas.py`, com a revisão em 30/09/2026 nas 12 páginas.
- **Código:**
  - `api/lib/ponto.php`: vínculos, termo e retenção;
  - `api/lib/declaracao.php`: PDF do termo, em várias páginas;
  - `api/lib/presenca.php`: a data do termo na conferência pública da declaração;
  - `api/lib/pdf.php`: `novaPagina()`;
  - `api/painel.php`: lista por vínculo, ficha, termo e travas;
  - `api/ponto.php` e `static/ponto.js`: sem horas para quem registra só presença;
  - `api/comparecimentos.php`: a limpeza de 90 dias.
- **Testes:**
  - 10 dos 291 testes de `scripts/testar_checkout.php`: vínculo, termo, PDF de duas páginas e
    declaração citando o termo;
  - 24 dos 100 testes de `scripts/testar_ponto_integracao.php`:
    - termo em PDF, registro com as travas e declaração bloqueada e depois liberada;
    - empregado sem horas, correção, lançamento, declaração nem termo;
    - lista separada e planilha sem ele;
    - limpeza de 90 dias guardando as horas dos voluntários;
    - data de desligamento.
- **Para publicar,** além da lista da seção acima:
  - `api/lib/pdf.php`;
  - as 12 páginas de políticas (`privacidade/`, `cookies/`, `termos/`, `reembolso/` e as versões
    `en/` e `es/`);
  - `ponto/` e `ponto/cartaz/` regeneradas.

  As tabelas do ponto ainda não existem no banco de produção. Por isso, as colunas novas já nascem
  com elas, sem migração.

### Lembretes, comunicados e opinião (30/09/2026)

Guia completo, com os modelos do WhatsApp para a Meta e o passo a passo da secretaria:
[`docs/ponto-comunicacao.md`](docs/ponto-comunicacao.md). **Publicado em 30/09/2026, por volta das 15h53
(horário de Brasília), e nada ligado:** tudo começa desligado no portal, em **Comunicação**.

- **Lembretes automáticos**, cada um com liga e desliga:
  - véspera, às 18h: voluntário e diretoria, nos dias que escolheram ("se vier amanhã, registre a
    chegada e a saída; se não puder vir, tudo bem"); equipe contratada, de terça a sexta (a véspera também
    precisa ser dia útil: nada sai no fim de semana nem em feriado) e só se a própria pessoa pediu (só
    presença, por segurança: lembrete da instituição a empregado pareceria controle de jornada). Nada em
    feriado do Rio nem nos dias sem expediente marcados no portal;
  - saída não registrada, a partir das 9h, para o voluntário com a saída em aberto, com o link para
    informar a hora (a secretaria confere no portal);
  - aula de amanhã, às 18h, para os alunos, pela função `aulas_do_dia` da escola
    (`docs/escola/aulas_do_dia.sql`, ainda não aplicada no banco da escola); WhatsApp só com a
    autorização registrada na escola.
- **Canais:** e-mail (Resend) e WhatsApp em quatro modos: manual (fila no portal, com o botão que abre o
  WhatsApp com o texto pronto), WhatsApp do Palácio Virtual pela Evolution (o que já está conectado; só
  depois do aceite formal do risco no portal), API oficial da Meta (sete modelos; webhook
  `api/whatsapp.php` com a situação das mensagens e o PARAR) e Make (webhook assinado). Janela das 8h às
  20h conferida a cada mensagem, consentimento do WhatsApp com data, autor e como foi dado, preferência
  conferida de novo na hora de mandar, chave única por mensagem, lembretes antes dos comunicados, e-mail
  de reserva quando o WhatsApp falha de vez (e troca para o e-mail perto do prazo, a partir das 19h, com
  o WhatsApp fora do ar), descadastro de um clique (`List-Unsubscribe`) nos e-mails e cota diária de
  e-mails dos avisos (60 por dia; a Resend está no plano grátis, com 100 por dia divididos com a
  matrícula), em que o comunicado usa só o que sobra dos lembretes do dia.
- **Implantação em três fases:** a partir da data do lançamento, o portal prepara quatro comunicados
  (antes, no dia, depois de 2 semanas para colaboradores e para alunos), com prévia do e-mail, do WhatsApp
  e do aviso na tela do ponto, teste para a própria secretaria e agendamento. O "depois" leva o resumo de
  cada voluntário (dias e horas doadas) e a pesquisa de opinião.
- **Páginas pessoais** com link assinado (token depois do `#`, fora do log do servidor; os links das
  mensagens são amarrados à chave da pessoa, e "Invalidar" derruba também os que já saíram): lembretes
  (dias, canais), saída sem registro, opinião (anônima: sem nome para a secretaria, a não ser que a
  pessoa autorize, sem quem clicou e sem data nos comentários; desligada de quem respondeu um mês depois,
  quando a pesquisa fecha) e "não quero mais receber" (alunos).
- **Na tela do ponto:** os avisos dos comunicados (sem link pessoal) e, só no aparelho da recepção, as
  saídas sem registro dos últimos 7 dias para informar ali mesmo e o "saí ontem"; no celular, só o que o
  botão precisa (sem horário de entrada, horas do mês, termo pendente nem link do comprovante), a saída de
  uma entrada de outro dia vira saída informada, o código do dia (desligado de início, liga no portal:
  o celular pede os 4 números da tela do tablet) e a dica de pôr o ponto na tela inicial.
- **Portal:** seção Comunicação (visão geral com o alerta de rotina parada e os dias sem expediente,
  comunicados, fila do WhatsApp, envios com "tentar de novo" e "pediu para parar", resultados com adesão,
  entradas por dia, horas, saídas não registradas na hora, efeito dos lembretes, opinião, planilha dos
  voluntários e relatório para imprimir); em Ponto da sede, as saídas informadas para conferir, a
  importação da planilha de colaboradores e a **lista de emergência** (quem está na sede agora, com os
  alunos em aula, para imprimir numa evacuação); na ficha, "Lembretes e contato" e "Invalidar os links já
  enviados".
- **Sem cron novo:** a rotina do ponto (`api/comparecimentos.php`, a cada 15 minutos) roda os avisos;
  erro nos avisos não derruba os comprovantes.
- **Testes:** 185 testes em `scripts/testar_avisos_integracao.php` (servidores falsos de e-mail,
  WhatsApp oficial, Evolution, Make e escola; nada sai de verdade), 111 no ponto, 303 unitários e 26
  testes pgTAP da `aulas_do_dia`, conferida também pelo PostgREST local.
- **Para ligar em produção** (decisões do Matheus): publicar os arquivos; escolher o WhatsApp (o manual
  funciona já; a Evolution do Palácio exige o aceite do risco de bloqueio do número; a API oficial precisa
  de um número da própria instituição e dos modelos aprovados; a única conexão de WhatsApp no Make,
  "goatlumiar", é de outra empresa e não deve ser usada); aplicar `aulas_do_dia.sql` na escola, se for
  ligar o lembrete das aulas; e, no portal, importar os colaboradores e preparar os comunicados.
- **Para o futuro:** a lista do que ficou combinado para depois está no guia, seção "Para o futuro", a
  começar pelo QR que muda a cada 30 segundos no tablet da recepção (ler o QR e estar na sede confirmam o
  registro pelo celular, sem digitar o código do dia).
- **Publicar** (feito em 30/09/2026, por volta das 15h53, numa sessão aberta pelo Matheus com o
  conector da Hostinger: 25 arquivos copiados do ar antes, 41 enviados, cache limpo; a conferência no ar
  deu as 46 verificações certas e o ponto no celular voltou a poder pedir a localização): são 41 arquivos,
  na ordem de `scripts/publicacao-comunicacao.txt` (os módulos novos antes do `lib.php`, que os carrega;
  `site/politicas.json` fica de fora, é só a fonte das políticas). Com as credenciais TUS exportadas
  (conector da Hostinger, `hosting_files_generate-upload-url`, conta u448697994), sem ecoá-las:
  1. guardar o que está no ar: `scripts/publicar_hostinger.sh --copiar-do-ar /tmp/no-ar $(grep -vE '^(#|$)' scripts/publicacao-comunicacao.txt)`
     (esperado: 25 copiados e 16 em `novos.txt`);
  2. publicar fora da hora das rotinas (a do ponto roda a cada 15 minutos, a dos horários aos 7 de cada
     hora): `scripts/publicar_hostinger.sh $(grep -vE '^(#|$)' scripts/publicacao-comunicacao.txt)`;
  3. limpar o cache (`hosting_cache_clear-website`) e rodar
     `scripts/conferir_publicacao.sh scripts/publicacao-comunicacao.txt` até dar "Tudo certo." (estáticos
     iguais ao repositório, API respondendo, configuração bloqueada, localização liberada só no ponto);
  4. conferir com um Android na sede que o ponto pede a localização e registra, e no portal que a
     Comunicação abre e a Visão geral não mostra "A rotina parou" depois de 15 minutos;
  5. para desfazer: `scripts/desfazer_publicacao.sh a237b7b scripts/publicacao-comunicacao.txt` (cada
     arquivo volta à versão de `a237b7b`, na ordem inversa, e os 16 novos saem, menos o `ponto/.htaccess`:
     nenhum `.htaccess` é apagado por script). A cópia do passo 1 serve para conferir. As tabelas e colunas
     novas podem ficar: o código antigo não as usa e nenhum INSERT dele deixa de listar as colunas.

  A migração do banco é automática na primeira visita e só acrescenta (5 tabelas, 13 colunas e 3 índices
  comuns em tabelas que já existem). Ensaiada em 30/09/2026: o esquema de `a237b7b` com dados de
  exemplo, atualizado pela versão nova, ficou idêntico ao criado do zero (306 colunas, índices e
  tabelas), com os dados preservados e a rotina rodando sem erro e sem enviar nada. Nenhuma função mudou de arquivo e as 270 que já existiam
  mantêm assinaturas compatíveis, então o código no ar convive com as bibliotecas novas durante o envio.
  Na primeira rotina, os registros de freio com mais de 2 dias e os de robôs com mais de 30 são apagados,
  como diz a Política de Privacidade publicada junto.

## Questionário de dias e horários (29/09/2026)

Depois de pagar a inscrição, o aluno diz quais dias e horários são melhores para ele. A secretaria
usa as respostas para montar as turmas e, se a data da turma do aluno não servir, combinar outra.

- **Onde o aluno responde:** em `/matricula-cursos-presenciais/horarios/?t=<token>`, com o mesmo link
  pessoal da tela Parabéns, sem login.
- **As perguntas:**
  1. "Quando você consegue vir?": uma grade de segunda a sábado × manhã (8h às 12h), tarde (13h às
     17h) e noite (18h às 22h). O aluno toca em cada horário possível, ou usa os atalhos "Noites de
     semana", "Sábado", "Manhãs de semana" e "Tardes de semana"; tocar no nome do dia ou do período
     marca a linha ou a coluna. Um contador mostra quantos horários estão marcados;
  2. a partir de quando pode começar: na próxima turma, em cerca de 1 mês, ou em 2 meses ou mais;
  3. se a escola já o colocou numa turma: se a data funciona;
  4. recado opcional para a secretaria, de até 500 caracteres (recolhido, abre com um toque).

  Cada horário é gravado como dia-período ("seg-noite"), então o mapa é exato: quem marca sábado de
  manhã e noites de semana não aparece em "sábado à noite".
- **Avisos a quem ainda não respondeu:**
  - no topo da tela Parabéns (a página da inscrição do aluno), o alerta "Falta 1 passo: seus horários";
    depois de responder, vira o resumo com "Mudar meus horários";
  - no e-mail de inscrição paga, um quadro "Falta 1 passo" logo depois da ação principal (versões A e B);
  - até dois lembretes por e-mail, 24 h e 72 h depois do pagamento, que param assim que ele responde.
    Quem manda é `api/lembretes.php`, rodado pelo cron da Hostinger de hora em hora (só linha de
    comando; por HTTP responde 404 e o `.htaccess` nega). Só entram pagamentos a partir de
    `HORARIOS_LEMBRETES_DESDE` (padrão 30/09/2026) e dos últimos 14 dias.

  O aluno pode mudar as respostas quando quiser. Vale a última, e o portal mostra quantas vezes ele mudou.
- **Onde a secretaria vê:** no portal da secretaria, seção "Horários dos alunos"
  (`api/painel.php?v=horarios`). O login é o link por e-mail do portal. Para cada curso, a seção
  mostra:
  - o mapa de quantos alunos podem em cada dia e período, com os horários mais pedidos;
  - quantos podem começar em cada prazo e para quantos a data da turma serve;
  - quantos pagaram e ainda não responderam, com o link para essa lista em Inscrições (de onde sai o
    lembrete à mão);
  - a lista das respostas, com os contatos;
  - o botão "Baixar planilha": um CSV que abre no Excel e no Google Planilhas, com uma coluna por
    horário ("Seg manhã" … "Sáb noite", marcada com x) para filtrar quem pode em cada um.
- **Também no painel da escola:** a secretaria vê o mesmo mapa na aba **Horários** do painel da
  plataforma da escola (`escola.cursoscruzvermelha.org`). O mapa sai por curso e fica ao lado das
  próximas turmas abertas daquele curso. A aba também mostra quem falta responder e a lista com os
  contatos, e baixa a planilha. A escola lê daqui, servidor a servidor, por `api/escola-horarios.php`:
  - chave `SITE_HORARIOS_TOKEN`, com o mesmo nome e o mesmo valor em `api/config-escola.php` e na escola (Render);
  - sem a chave o endereço responde 404, e chave errada responde 401 (até 20 erros por hora por IP);
  - nunca vai CPF.

  Nada é gravado no banco da escola. Detalhes em [docs/escola/README.md](docs/escola/README.md#fase-2-o-questionário-dentro-da-escola).
- **Aviso por e-mail:** na primeira resposta de cada aluno, a secretaria (`EMAIL_SECRETARIA`) recebe
  o resumo e um botão para o mapa do curso. Mudanças de resposta não geram outro e-mail.
- **Regras:**
  - o questionário só abre com a inscrição paga; antes disso, a API responde 403;
  - cada IP pode enviar até 60 vezes por hora;
  - valores fora da lista são descartados;
  - na planilha, texto que começa com `=`, `+`, `-` ou `@` não vira fórmula;
  - a tela e a API nunca devolvem CPF, e-mail ou telefone.
- **Código:**
  - `api/lib/horarios.php`: regras, mapa, planilha e aviso;
  - `api/horarios.php`: a API;
  - `api/lembretes.php`: os lembretes (cron);
  - `api/painel.php`: a seção "Horários dos alunos" do portal;
  - `static/checkout.js` e `checkout.css`: a tela;
  - `scripts/gerar_checkout.py`: gera a página;
  - tabela `mcp_preferencias`, com uma linha por inscrição, criada sozinha na primeira chamada.
- **Testes:**
  - 49 dos 291 testes de `scripts/testar_checkout.php`;
  - 88 testes de ponta a ponta em `scripts/testar_horarios_integracao.php`: API, tela Parabéns,
    portal da secretaria, planilhas, lembretes e a leitura pelo painel da escola, pelo servidor embutido do PHP contra um MariaDB local. Para rodar:
    `MCP_CONFIG_ARQUIVO=/caminho/config-teste.php php scripts/testar_horarios_integracao.php`. O
    teste recusa banco que não seja local e apaga no fim o que criou.
- **Para publicar:**
  - `api/horarios.php`, `api/lembretes.php`, `api/lib/horarios.php`, `api/lib.php` e `api/.htaccess`;
  - `api/lib/db.php`, `email.php`, `painel.php` e `publico.php`;
  - `api/painel.php` e `api/status.php`;
  - `static/checkout.css` e `checkout.js`;
  - as páginas `checkout/`, `pendente/`, `parabens/` e `horarios/`;
  - depois, criar o cron de hora em hora com `php .../public_html/matricula-cursos-presenciais/api/lembretes.php`.
- **No ar desde 29/09/2026:**
  - os 17 arquivos acima foram publicados, o cache foi limpo e a página, a API e os bloqueios (403 em
    `lembretes.php`, `lib/` e `config.php`) foram conferidos ao vivo;
  - o cron roda de hora em hora, no minuto 7:
    `/opt/alt/php83/usr/bin/php /home/u448697994/domains/cruzvermelhariodejaneiro.org/public_html/matricula-cursos-presenciais/api/lembretes.php`
    (PHP 8.3, o mesmo do site). A saída da última rodada fica no hPanel, em Cron Jobs. A primeira saída
    foi `lembretes: 0 enviados, 0 falhas, 0 inscrições vistas`;
  - os e-mails novos foram enviados em teste para o Matheus e entregues, com os links apontando para a
    inscrição de teste dele.
- **Pendente:** `EMAIL_SECRETARIA` está vazio no servidor (no teste de 28/09 não saiu o aviso de
  inscrição paga). Sem ele, a secretaria não recebe os avisos de inscrição paga nem os de horários; o
  portal mostra tudo mesmo assim. Configurar no `api/config.php` do servidor.
- **Dentro da escola (fase 2):** a mesma pergunta na área do aluno da plataforma da escola, quando
  houver acesso ao código dela. O plano e o contrato dos dados estão em
  [`docs/escola/README.md`](docs/escola/README.md#fase-2-o-questionário-dentro-da-escola).

## Home: seção de contato e botão do WhatsApp (19/09/2026)

- A seção `#contato` da home foi refeita para converter: e-mail institucional em destaque
  (`contato@cruzvermelhariodejaneiro.org`, cartão clicável com `mailto:` e botão "Copiar
  e-mail"), sede com link para o Google Maps, Instagram e Facebook como cartões, CNPJ em nota. Ao
  lado, um cartão no estilo Instagram (`@cruzvermelhabrasileirarj`, botão Seguir) com um mosaico
  de 9 fotos reais dos posts da filial que já estavam em `assets/` (várias trazem a marca
  @cruzvermelhabrasileirarj); a cada 3,5 s uma foto é trocada por outra do conjunto (JSON no
  `#insta-fotos`), respeitando `prefers-reduced-motion`. O Instagram bloqueia leitura anônima do
  perfil (HTTP 429), então as fotos são as do servidor, não um feed ao vivo: para trocar, edite a
  lista no `index.html` e suba a foto em `public_html/assets/`.
- **Bloco "Já escolheu seu curso?"**: o `<select>` nativo (a lista do sistema destoava da página)
  virou pílulas: um `radio` escondido por curso, agrupado como em `cursos.json`, com carga horária
  em cada pílula; o envio vai direto para `checkout/?curso=<slug>`, e sem escolha a página avisa
  em vez de abrir o balão nativo. As pílulas continuam entre os marcadores `matricula:cursos`,
  reescritos por `scripts/gerar_matricula_presencial.py` a cada sincronização do catálogo.
- **Bloco "Educação salva vidas"**: saiu o post com texto (cortado e sem chamada) e entrou a foto
  real da aula de Primeiros Socorros, os três passos com ícone e, no fim, o botão "Fazer o curso
  de Primeiros Socorros" (checkout com o curso escolhido) e o link para todos os cursos. A seção
  passou a converter em vez de só informar.
- O botão flutuante do WhatsApp (`.wpp-float`) saiu da home e de `equipe.html`. Em 19/09, à noite,
  entrou no lugar o chat de contato por e-mail (seção abaixo) e os botões "Chamar no WhatsApp" dos
  cartões de curso viraram "Tirar dúvidas" (abrem o chat com o curso já escolhido).
- `site/assets/` não é versionada (fica só no servidor); há uma cópia local ignorada pelo Git
  só para renderizar a home em testes.

## Chat de contato por e-mail e fim do WhatsApp nas páginas (19/09/2026)

Motivo: tudo o que o site oferecia como contato caía no WhatsApp da secretaria (botões "Chamar no
WhatsApp" da home, o fallback dos botões de matrícula, a copy "a secretaria chama no WhatsApp" nas
telas e nos e-mails), misturando lead do site com o atendimento da escola e gerando confusão. Agora o
canal é **e-mail**, com um chat no site para a pessoa deixar a mensagem.

- **Chat (`site/chat/chat.js` + `chat.css`)**: botão flutuante "Fale com a gente" em todas as páginas
  (home, matrícula, checkout, pendente, parabéns, equipe, doação, agasalho, 404), no lugar do antigo
  `.wpp-float`. Conversa guiada: assunto (chips), curso (quando o assunto é matrícula/curso/pagamento;
  o curso aberto na página vem primeiro), nome, e-mail, telefone opcional, mensagem, revisão e envio.
  Sem dependências; estado na `sessionStorage` (sobrevive à navegação); `Esc` fecha; leitor de tela
  recebe só a fala nova. Abre também por `#chat` na URL (usado no rodapé dos e-mails) e por qualquer
  elemento com `data-abrir-chat` (opcionalmente `data-assunto` e `data-curso`): é o que os botões
  "Tirar dúvidas" dos cartões de curso da home fazem. As tags das páginas levam hash do conteúdo
  (`/chat/chat.js?v=…`), geradas por `scripts/chat_widget.py`; a lista de cursos dentro do `chat.js`
  é reescrita por `gerar_matricula_presencial.py` a partir de `cursos.json`.
- **Identidade do chat (19/09 à noite)**: o Matheus apontou que a caixa estava "sem nossa identidade
  visual e com nosso nome incompleto". Agora o cabeçalho é branco com faixa vermelha no topo, logo da
  filial (`/bio/img/avatar-256.webp`), nome completo e status "Atendimento por e-mail · resposta em
  até 2 dias úteis"; os balões da equipe têm filete vermelho e o botão de fechar fica vermelho no
  hover. Fonte: `NOME`/`LOGO` no início de `chat.js` e `.cv-chat-topo`/`.cv-chat-avatar` em
  `chat.css`. A saudação e os e-mails também usam o nome completo.
- **API (`api/contato.php`)**: mesmas guardas do checkout (POST JSON da própria origem, corpo até
  64 KB, campo armadilha, limites por IP 8/h e por e-mail 4/h), validação com o nome do campo para o
  chat voltar à pergunta certa, tabela `mcp_contatos` (criada sozinha, como as outras), protocolo
  `CV-aammdd-NNNN`, aviso à equipe em `EMAIL_CONTATO` com **responder-para = quem escreveu** e
  confirmação à pessoa (com o botão de matrícula do curso, quando o assunto é curso). O banco é a fonte
  da verdade: se o e-mail falhar, a mensagem fica em `mcp_contatos` com `email_equipe = 'falhou'`.
- **Destino**: `EMAIL_CONTATO` no `config.php` (padrão `contato@cruzvermelhariodejaneiro.org`).
  O aviso de teste de 19/09 chegou na caixa do Matheus, então `contato@` recebe (o MX aponta para
  a Hostinger; a API de e-mail da Hostinger não lista o serviço nesta conta, provavelmente por
  estar em outra conta ou escopo). Se o e-mail do domínio for para o Google Workspace, os passos
  são: TXT de verificação do Admin, MX `smtp.google.com` prioridade 1 no lugar dos MX da Hostinger,
  SPF com `include:_spf.google.com` e DKIM do Gmail.
- **Painel de respostas (`api/painel.php`, 19/09 à noite)**: a equipe responde cada contato por
  e-mail no padrão visual do site e a resposta fica registrada (`status`, `resposta`,
  `respondido_por`, `respondido_em` em `mcp_contatos`). Entrada sem senha para configurar: o aviso
  de cada mensagem traz o botão **"Responder no painel"**, um link assinado (HMAC com um segredo
  gerado no servidor e guardado em `mcp_chaves`) que abre só aquele contato por 90 dias; a lista
  completa exige um link de entrada enviado ao e-mail da equipe (`EMAIL_CONTATO` ou
  `PAINEL_EMAILS`), válido por 20 minutos, que abre uma sessão de 12 h em cookie assinado
  (HttpOnly, Secure, SameSite=Lax). Quem lê a caixa da equipe é quem pode responder. Formulários com
  token anti-CSRF por ação e contato; limite de 5 pedidos de link por hora por IP; página `noindex`
  e `no-store`. A resposta sai de `EMAIL_REMETENTE_CONTATO` (ou do remetente geral) com
  responder-para `EMAIL_CONTATO`, assunto "Resposta da Cruz Vermelha Brasileira Rio de Janeiro · protocolo", assinatura de
  quem respondeu e a mensagem original citada; arquivar sem responder e reabrir também existem.
  Responder direto pelo cliente de e-mail continua funcionando (responder-para = a pessoa), só não
  registra no painel.
- **Cliente sempre avisado de que a resposta vem por e-mail**: a tela final do chat diz para qual
  endereço a resposta vai, em quanto tempo, que o protocolo vem no assunto, para olhar o spam e
  salvar `contato@` nos contatos (com botão para copiar o endereço); a confirmação por e-mail repete
  isso em três passos ("Como funciona a resposta"), com o remetente que vai aparecer; a resposta do
  painel termina com "responda este e-mail para continuar".
- **Páginas e telas sem WhatsApp**: botões de matrícula levam direto ao checkout (`?curso=`) mesmo sem
  JavaScript; "Como funciona", FAQ (com a pergunta nova "Como tiro dúvidas antes de me matricular?"),
  checkout (campo "Telefone (celular)", noscript), tela Parabéns B ("a secretaria escreve para você",
  com link para o chat) e mensagens da API falam em e-mail. O telefone continua obrigatório no
  checkout porque a Unicopag exige `phone_number`. O número da secretaria permanece só no rodapé e no
  JSON-LD da home (dado institucional, não é botão).
- **E-mails no padrão da instituição (`api/lib/email.php`)**: moldura única com faixa vermelha, logo
  (`assets/otim/logo-cvb-rj-480.png`, PNG de 8 KB gerado do `logo-cvb-rj.png` porque WebP não abre no
  Outlook), Inter com reserva de sistema, chapéu, título, rodapé com "Dúvidas? Responda este e-mail",
  CNPJ, endereço e a linha do motivo; componentes reutilizáveis (botão em tabela, caixa de valores com
  total em destaque, passos numerados, bloco do PIX, citação). Cada mensagem tem uma função pura
  `mcp_montar_email_*()` (assunto, html, texto) coberta por `scripts/testar_checkout.php` e renderizada
  por `scripts/previsualizar_emails.php [pasta]` para conferência visual (nove modelos, incluindo a
  resposta do painel e o link de entrada).
- **E-mail de recuperação do PIX** (sai quando o código é gerado): assunto "Falta só o PIX para
  garantir sua vaga em <curso>", prévia com valor e validade, título "Falta só o PIX, <nome>.", caixa
  Curso / Inscrição / custos opcionais / Total, botão único "Concluir pagamento" (tela pendente, com
  `utm_source=email&utm_medium=transacional&utm_campaign=pix-aberto` para medir a recuperação no GA4),
  código copia e cola com o passo a passo, validade em horário de Brasília (criado + 24 h), "O que
  acontece depois" em três passos e a regra de estorno. Antes: título "Sua inscrição está aberta",
  valor, código e "Voltar para o pagamento", com o WhatsApp da secretaria no rodapé.
- **Demais e-mails**: inscrição paga B ("Vaga garantida, <nome>!", comprovante com método e data,
  próximos passos por e-mail), A (acesso da escola na mesma moldura), aviso à secretaria (coluna
  Telefone, responder-para = aluno) e os dois do chat.
- **Rastreamento**: GA4 `contato_aberto` (uma vez por sessão) e `contato_enviado` (assunto, curso,
  página); Meta `Contact` no envio. Detalhes em `docs/rastreamento.md`.
- **Pendências**: decidir se o e-mail do domínio vai para o Google Workspace (acima); no painel,
  filtro por assunto e exportação CSV; um lembrete automático para contatos que ficarem 2 dias
  úteis sem resposta.

## O chat responde sozinho as dúvidas de curso (21/09/2026)

Antes, toda dúvida virava chamado e esperava até 2 dias úteis. Agora o chat responde na hora o que
já está escrito e revisado, e só abre chamado para o que sobra.

### Como funciona

Depois de escolher assunto e curso — **antes** de pedir nome e e-mail — o chat mostra a ficha do
curso (carga horária, escolaridade, valor, inscrição, certificado) e oferece as dúvidas **como
botões**. Tocou, respondeu, e a resposta fica na conversa.

**Botão em vez de adivinhação, de propósito.** Um casador de texto erra, e resposta errada sobre
preço ou certificado numa instituição como a Cruz Vermelha custa caro. Com botão, a resposta é
sempre a que a escola ou a FAQ escreveu — não há como o chat interpretar mal.

De onde vem cada resposta:

| Situação | Fonte |
|---|---|
| Curso escolhido, com FAQ no catálogo | `cursos.json`, campo `faq` de cada curso (5 perguntas) |
| Curso sem FAQ própria, ou assunto sem curso | `site/faq-home.json`, entradas marcadas com `"chat"` |

A marca fica no próprio `faq-home.json`: `"chat": ["voluntariado"]` diz em que assuntos do chat
aquela resposta se oferece, e `"chatRotulo"` dá o texto curto do botão (a pergunta da página
carrega o nome completo da filial, que num botão de celular vira três linhas). Quem edita a FAQ vê
as duas coisas na mesma linha. `scripts/chat_widget.py` gera os dois blocos do `chat.js`
(`chat:cursos` e `chat:respostas`); no máximo 5 botões por tela.

### Quem abre chamado mesmo assim

- **O e-mail de confirmação** passou a levar a ficha do curso, montada no servidor a partir do
  catálogo. Antes só dizia "retornamos em até 2 dias úteis".
- **O aviso à equipe** lista o que a pessoa já leu no chat, sob "Já respondido no chat, antes de
  escrever". A equipe não repete, e saber o que a pessoa leu e mesmo assim não resolveu costuma ser
  a parte mais útil da mensagem.

**Nada vindo do navegador entra num e-mail sem conferência.** O chat manda só o texto das perguntas
lidas; `mcp_perguntas_conhecidas()` (em `api/lib/config.php`) confronta cada uma com as 44 que
existem de verdade — a FAQ dos cursos mais a FAQ da home marcada com `chat` — e descarta o resto.
Testado com texto inventado e com `<script>`: os dois são descartados. A lista não vai para a
tabela (é do atendimento, não do contato): `contato.php` a reanexa depois de reler o registro.

Para isso o `faq-home.json` precisa estar publicado na raiz do site — o PHP o lê de
`public_html/faq-home.json`. É o mesmo conteúdo que já está na home.

### O que medir

Eventos no GA4: `chat_duvida_respondida` (com o curso e a pergunta), `chat_duvida_seguiu` (com
quantas leu antes de abrir chamado) e `chat_duvida_matricula`. A conta que interessa é quantas
conversas terminam sem virar e-mail.

### Falta

O curso **Primeiros Socorros Lei Lucas** é o único sem FAQ própria no catálogo da escola, então cai
na FAQ geral. Vale pedir à escola as cinco perguntas dele — é o curso que as escolas procuram.

## Inglês e espanhol (21/09/2026)

Quatro páginas novas, estáticas, geradas pelo mesmo caminho de sempre:

| Endereço | Página |
|---|---|
| `/en/` · `/es/` | institucional: quem é a filial, o que faz, a sede, os sete princípios, contato |
| `/en/donate/` · `/es/donar/` | doação: como funciona, o idioma da tela de pagamento, transparência, parceria |

O conteúdo fica em **`site/idiomas.json`** e `scripts/gerar_idiomas.py` monta o HTML com o mesmo
esqueleto da home (cabeçalho, rodapé, CSS minificado) e os rótulos traduzidos. Editar texto é
editar o JSON.

### Por que estático, e não tradução em tempo real

Só endereço próprio por idioma faz o Google mostrar o site em busca feita em outro idioma. Widget
de tradução e troca por JavaScript **não são indexados** — o robô vê português e a versão traduzida
não existe para a busca. Servir idiomas diferentes na mesma URL, pelo `Accept-Language`, é pior
ainda: uma URL, uma versão indexada.

E é mais leve: cada visitante baixa uma página só, como hoje. São três arquivos no servidor em vez
de um, e disco não é problema.

### Como o Google entende as versões

- `hreflang` recíproco em **toda** página das três versões, com `x-default` no português — declarado
  na página e também no `sitemap-paginas.xml` (`xhtml:link`), que é o recomendado.
- `canonical` próprio por versão; `lang` no `<html>`; `og:locale`; `inLanguage` no `WebPage`.
- Seletor de idioma **em toda página, nas três versões**: `PT · EN · ES` no cabeçalho, ao lado do
  botão da Plataforma, com a sigla atual destacada. Na primeira rodada ele só existia nas páginas
  traduzidas — quem estava em português não tinha como chegar lá, só o Google enxergava.
- **Sigla em texto, não bandeira.** Bandeira é país, não idioma: espanhol não é a Espanha (são mais
  de vinte países), inglês não é o Reino Unido, e a filial pertence a uma instituição cujo princípio
  é a neutralidade. Para a busca também é melhor: cada sigla é um link rastreável com `hreflang` e
  `lang`, e imagem de bandeira não carrega sinal nenhum. A acessibilidade vem do `aria-label` com o
  nome do idioma por extenso.
- No `/doe/` o seletor aponta para `/en/donate/` e `/es/donar/`, não para a institucional
  (`seletor_da_doacao()` em `gerar_doe.py`): mandar quem está doando para outra página é perder a
  doação. Nas páginas sem tradução própria, ele leva à institucional daquele idioma, que é a porta
  de entrada certa.
- **Nunca** redirecionamento por `Accept-Language`: o Googlebot vem "em inglês", dos EUA, e ficaria
  preso numa versão.

### Decisões que valem registrar

- **O português fica na raiz**, não em `/pt-br/`. Mover significaria redirecionar todas as URLs já
  indexadas — a home, `/doe/`, `/matricula-cursos-presenciais/` — logo depois de zerarmos os
  redirecionamentos internos, e mexer também na Redação, que escreve `/noticias/` e o `sitemap.xml`.
  Idioma padrão na raiz com `x-default` é padrão suportado pelo Google.
- **Sem o widget de chat nessas páginas.** A interface dele é toda em português; abrir um chat em
  português para quem lê em inglês é pior do que não ter chat. O e-mail fica em evidência.
- **A página de doação em inglês e espanhol explica e encaminha para `/doe/`**, que é a engrenagem
  que recebe o dinheiro. Traduzir aquele fluxo é mexer em página que recebe pagamento, com texto
  espalhado por `doe.js`, e não entrou aqui. As páginas dizem, com todas as letras, que a tela de
  pagamento é em português, e traduzem os botões que a pessoa vai encontrar (`Doar`, `Cartão`,
  `PIX`, `Doar anonimamente`, `Copiar código PIX`).
- **O cenário de fora do Brasil ganhou seção própria nas duas páginas de doação**, logo depois do
  botão, que é onde o doador estrangeiro bateria na parede: "Donating from outside Brazil: card
  only" / "Donar desde fuera de Brasil: solo con tarjeta". Ela separa as duas travas, que são de
  naturezas diferentes: **o PIX é impossível de fora por construção** (é sistema do Banco Central,
  move dinheiro entre contas de bancos brasileiros, não existe PIX saindo de banco estrangeiro),
  enquanto **o cartão atravessa fronteira sem problema** e só esbarra no CPF que o nosso formulário
  pede. Dizer as duas coisas juntas ("não dá de fora") esconderia que a segunda é removível.
- **Quem doa pelo site precisa de CPF e telefone brasileiro — nos dois meios de pagamento.** A
  primeira versão destas páginas dizia "tax ID or passport" e "card works from anywhere". Está
  errado: `site/doe/static/doe.js` roda `cpfValido()` (11 dígitos com dígito verificador) e exige
  telefone de 10 a 11 dígitos **antes** de abrir cartão *ou* PIX. Quem está fora do Brasil sem CPF
  não passa do formulário. As duas páginas agora abrem por "Who can donate online"/"Quién puede
  donar en línea", e a seção final ("Donating from outside Brazil") manda escrever para a filial,
  que combina a transferência por fora. Mexer na validação de `doe.js` é mexer em página que recebe
  pagamento; a saída honesta custou uma seção de texto, não um refactor.
- **O nome da instituição** ficou "Brazilian Red Cross — Rio de Janeiro Branch" e "Cruz Roja
  Brasileña — Filial Río de Janeiro". Trocar é editar `instituicao` no `idiomas.json` e regerar.

### Conferência de 21/09

Depois de publicar, passei sitemap, ortografia e copy das quatro páginas:

- **Sitemap: limpo.** Os 5 sitemaps em 200, `robots.txt` declarando `sitemap-index.xml` e
  `sitemap.xml`, o índice listando os 4, `sitemap-paginas.xml` com 13 URLs e 24 `xhtml:link`.
  Cruzamento sitemap × página ao vivo: 0 problema em 13 URLs — `canonical` igual ao `loc` e
  `hreflang` idêntico nos dois lugares. Rastreio: 0 redirecionamento interno, 0 4xx/5xx, 0 órfã,
  0 fora do sitemap, 0 âncora fraca.
- **Ortografia: nada.** `pyspellchecker` acusou 10 palavras em inglês (CPF, CVB-RJ, centre,
  organisation, recognised, first-aid…) e 114 em espanhol — todas legítimas: grafia britânica,
  compostos hifenizados e dicionário pobre. Correções de língua que saíram: "thematic
  coordinations"→"coordination teams", "volunteers the branch trains itself"→"volunteers trained by
  the branch itself", "first-aid capability"→"first-aid training", "inscrita con el CNPJ"→
  "registrada", "Campaña del Abrigo"→"Campaña de Ropa de Abrigo", "Primeros Auxilios Básico,"→
  "Básicos,", vírgula em "Praça da Cruz Vermelha, 10".
- **Copy: um erro de fato**, o do CPF acima — o único achado sério da conferência.
- **Descrições fora do limite.** As quatro estavam entre 178 e 224 caracteres, enquanto as em
  português respeitam ~160 e o Google corta por volta disso. Reescritas para 148–158.
- **`og:locale`** saiu do código para o `idiomas.json` e o espanhol virou `es_LA`, não `es_ES`: a
  copy é de espanhol latino-americano e a Espanha não é o público.

### As quatro camadas (21/09/2026)

A primeira versão em inglês e espanhol era duas páginas de 588 palavras contra 4.324 da home em
português, 17 links internos contra 119, nenhum `h3`. O Matheus apontou: para **posicionamento**
isso é pior do que para busca — Sociedade Nacional irmã ou parceiro internacional que cai no `/en/`
vê uma brochura enquanto o site em português é uma operação inteira. Ele estava certo, e a ideia de
construir em camadas é dele.

Só que espelhar 1:1 a home em português seria errado por outro motivo: ela é 60% catálogo de cursos
presenciais, em português, no Rio, com checkout que pede CPF. Ranquear em inglês para "first aid
course Rio de Janeiro" e entregar um beco sem saída é pior do que não ranquear. **A regra que ficou
é espelhar por intenção, não por página**: para cada página em português, "o leitor de fora
consegue agir com isso?".

| | antes | depois |
|---|---|---|
| páginas por idioma | 2 | 5 |
| palavras na home | 588 | 1.044 |
| texto/HTML na home | 11,5% | 16,7% |
| `h3` na home | 0 | 9 |
| links internos na home | 17 | 24 |

1. **FAQ** (`/en/faq/`, `/es/preguntas-frecuentes/`) — 20 perguntas, ~1.900 palavras, `FAQPage`
   JSON-LD. Das 26 em português ficaram 15: saíram as de cauda longa doméstica (curso gratuito,
   babá, Nova Iguaçu, MEC) e entraram 5 que só o leitor de fora faz — se somos a Cruz Vermelha
   nacional, se o curso é em inglês, se dá para doar de fora, se estrangeiro pode ser voluntário,
   e com quem falam Sociedade Nacional irmã e empresa. É a camada de melhor retorno: pergunta e
   resposta é o que os motores de resposta citam, e eles respondem no idioma de quem pergunta.
2. **Cursos** (`/en/courses/`, `/es/cursos/`) — a ficha honesta, não a página de vendas traduzida.
   A restrição vem antes da tabela de preços. Carga horária, escolaridade e valor saem de
   `cursos.json`, a mesma fonte da página em português.
3. **Equipe** (`/en/our-team/`, `/es/nuestro-equipo/`) — diretoria, as onze coordenações e o
   Palácio. Rende pouco em busca e muito em posicionamento. `ler_equipe()` extrai as pessoas do
   próprio `equipe.html` na hora de gerar e aborta se a página mudar de forma; só os rótulos são
   traduzidos, porque duas listas de nomes divergiriam um dia.
4. **Home adensada** — o Movimento (as três partes, e por que o emblema não é marca), as cinco
   frentes da filial e quatro "portas de entrada" que linkam para as camadas novas.

**hreflang, três casos diferentes.** A FAQ e os cursos formam par `en`+`es`, porque em português a
FAQ é seção da home (e âncora não serve de hreflang) e a página de cursos é a de matrícula, com
checkout — outro tipo de página. A equipe forma cluster de três, e para isso `equipe.html` ganhou
as quatro linhas de hreflang e o seletor dele passou a apontar para as traduções em vez da home:
reciprocidade de verdade, não declaração unilateral do sitemap. Sitemap e páginas declaram
exatamente a mesma coisa nas 19 URLs — há verificação que cruza os dois.

**Defeito antigo corrigido de passagem**: os três blocos da home recebiam os ids
`sobre`/`principios`/`contato`, então `principios` ficava duplicado (o outro é a seção dos sete
princípios) e o `#contato` do menu caía na seção da sede. Agora são `sobre`/`atuacao`/`sede`, e a
seção de contato tem o id que o menu aponta.

### Rastreamento das páginas novas (21/09/2026)

Revisão pedida para não desperdiçar verba de tráfego pago. A **copy passou limpa**: cruzei 16 fatos
(inscrição de R$ 99, os cinco preços de curso, CNPJ, as duas leis de utilidade pública, 192/193,
CEP, e-mail, WhatsApp do voluntariado, prazo de 2 dias úteis, horário, Lei Lucas) nas 14 páginas
dos três idiomas — nenhum aparece com valor diferente, nenhum valor velho, nenhum nome curto
proibido, nenhum e-mail no domínio morto da nacional.

O rastreamento não passou. **As 10 páginas em inglês e espanhol subiram com GA4 mas sem o Meta
Pixel**: `gerar_idiomas.py` injetava `partes['ga4']` e nunca `partes['pixel']`. Corrigido — o
`<noscript>` de fallback vem junto, e o bloco é byte a byte igual ao da home. Enquanto esteve
assim, anúncio do Meta que caísse numa dessas páginas não construía público, não atribuía
conversão e não alimentava a otimização de entrega.

**Links internos continuam sem UTM**, que é o certo: UTM em link interno reinicia a sessão no GA4 e
apaga a origem real da doação. Confirmado nas páginas novas.

### O que ficou em aberto no rastreamento

- **`/noticias/` e as matérias não têm Pixel** — só GA4. É da Redação, e lá não existe suporte a
  Pixel nenhum (`esqueleto.ts` só tem o link do perfil no rodapé). É a área que mais recebe
  tráfego de conteúdo.
- **Não existe CAPI (Conversions API) em lugar nenhum.** O `Purchase` do `doe.js` já sai com
  `eventID: token + '-doacao'`, ou seja, a deduplicação foi preparada e a metade servidor nunca
  foi escrita. Sem ela, pixel de navegador perde as conversões de quem usa bloqueador, iOS ou
  Safari, e o Meta otimiza com dado incompleto.
- **PIX é subcontado.** O `Purchase` dispara quando o navegador chega na tela de obrigado. O PIX
  confirma por webhook, de forma assíncrona: quem paga no app do banco e fecha a aba nunca dispara
  o evento. O `webhook.php` já reconsulta a API e decide o status — é exatamente o ponto onde o
  CAPI resolveria as duas coisas de uma vez.

### O que ainda não está traduzido, de propósito

O checkout, o chat, os e-mails transacionais e as notícias (da Redação). As páginas em inglês e
espanhol dizem isso em vez de fingir. Ampliar é acrescentar texto ao `idiomas.json` — a base
técnica já está de pé.

**Decisão em aberto, e vale tomar antes de ter cinquenta páginas**: o motor de conteúdo em camadas
é `/noticias/`, que **não mora neste repositório** — é da Redação (Next.js na Vercel). Enquanto
não for decidido, o português cresce toda semana e as outras línguas ficam congeladas no número de
páginas que tiverem. As opções são `/en/news/` servido daqui ou notícia multilíngue dentro da
própria Redação (minha recomendação), e **não traduzir tudo**: escolher o que tem alcance
internacional de verdade — o apelo da IFRC para o Chocó, por exemplo — em vez de traduzir
interdição de ciclovia. Isso muda estrutura de URL, então é decisão de agora.

### Revisão

Escrevi os textos, não são tradução automática, mas **pedem revisão humana** antes de virarem a voz
oficial da filial em outro idioma — em especial os nomes próprios e o enquadramento institucional.

## Inglês: notícias e as páginas que faltavam (26/09/2026)

Pedido do Daniel (Comunicação): levar o site institucional e as notícias para o inglês. A escola
ficou de fora, porque os cursos são dados em português.

| Endereço | O que é | Fonte do texto |
|---|---|---|
| `/en/news/` | índice das notícias em inglês, em dois grupos (filial e cidade; guias de curso) | `traducoes/en/paginas.json` |
| `/en/news/<slug>/` | as 19 matérias da Redação no ar em 26/09, traduzidas | `traducoes/en/noticias/<slug>.md` |
| `/en/winter-clothing-drive/` | Campanha do Agasalho | `traducoes/en/paginas.json` |
| `/en/privacy/` · `/en/terms/` | tradução de cortesia; vale o português, e a página diz isso | `traducoes/en/paginas/*.md` |
| `/en/404.html` | página de erro de tudo que está sob `/en/` (`site/en/.htaccess`) | `traducoes/en/paginas.json` |

`scripts/gerar_ingles.py` monta essas páginas com a moldura de `gerar_idiomas.py` (mesmo cabeçalho,
rodapé e CSS). Rodar **depois** de `gerar_idiomas.py`. Ele recusa campo acima do limite da Redação
(título 120, linha fina 200, endereço 80), marcador ⟦ ⟧ esquecido e link interno para página em
inglês que não existe, e grava `traducoes/en/mapa-hreflang.json` (original → tradução), que
`gerar_sitemaps.py` lê.

- **Cada .md é uma matéria pronta para a Redação**: o cabeçalho traz os campos (título, linha fina,
  capa, legenda, crédito) e o nome do arquivo é o endereço. Se um dia a Redação tiver versão em
  inglês, é importar daqui.
- **A matéria em inglês aponta para a original**: hreflang pt-BR/en com x-default no português, a
  frase "First published in Portuguese on …" com o link e `translationOfWork` no JSON-LD. As
  imagens são as da original (`/noticias/<slug-pt>/…`), sem cópia.
- **Guias de curso**: dizem que o curso é em português, trocam o botão de matrícula pela página
  `/en/courses/` e pela página do curso na escola, e o WhatsApp por e-mail.
- **Menu em inglês**: "News" entrou no lugar de "Our principles" (seção da home, que também está
  no rodapé). Com um item a mais, o menu quebrava linha entre 1321 e 1440 px; assim ele fica mais
  curto que antes e deixou de quebrar a partir de 1441 px. Rodapé: "News", e Privacidade e Termos
  apontam para as versões em inglês. O espanhol não muda (`gerar_idiomas.py` só age com as chaves
  novas do `idiomas.json`, que o espanhol não tem).
- **Revisão do inglês existente** (`idiomas.json`, `faq-idiomas.json`): grafia britânica uniforme
  (organised, licence), "Five fronts" → "Five areas of work", "Ways in / Four doors" → "Get
  involved / Four ways to take part", tradução do nome da escola na primeira menção, a quadra do
  Palácio descrita pelas quatro ruas, e a porta "Donate" da home, que dizia "From outside Brazil,
  card only" — o formulário pede CPF nos dois meios, como a página de doação já explica.
  "Recognised as being of municipal public utility" virou "officially recognised as a
  public-interest organisation": em inglês, *public utility* é empresa de água e luz.
- **Nomes de curso só no inglês** (aprovados pelo Daniel em 26/09): Punção Venosa virou
  "Peripheral IV Cannulation" (em inglês, *venipuncture* é sobretudo a coleta de sangue; o curso
  ensina o cateter que fica na veia) e "curso livre" virou "non-accredited course" (antes "open
  course", que sugere curso aberto ou gratuito). O português não muda: são chaves do bloco `en`
  de `idiomas.json` e `faq-idiomas.json`, que só `gerar_idiomas.py` lê.

**Falta, na Redação**: as matérias em português, `/noticias/`, `/privacidade/` e `/termos/` ainda
não declaram hreflang para o inglês. `esqueleto.ts` já aceita `alternativas`; o par de cada matéria
está em `traducoes/en/mapa-hreflang.json`. Até lá, o sitemap declara só o lado em inglês. Notícia
nova entra em português primeiro; a tradução segue este mesmo caminho (um .md, gerar, publicar).

## O que a Unicopag valida no documento (21/09/2026)

Sondado direto na API de produção em 21/09, porque a resposta muda quem consegue doar e quem
consegue se matricular. `POST /public/v1/payments` com `customer.document`:

| documento | resposta |
|---|---|
| ausente | 422 `customer.document` obrigatório |
| `X1234567` (alfanumérico) | 422 **"O documento do cliente deve ser numérico"** |
| `123456789` (passaporte de 9 dígitos) | **passa** — nenhum erro em `customer.document` |

**A Unicopag exige que o documento seja numérico e nada além disso.** Ela não confere dígito
verificador, não exige 11 dígitos, não exige que seja um CPF. Quem valida CPF somos nós:
`cpfValido()` em `site/doe/static/doe.js:79` e `mcp_cpf_valido()` em `site/doe/api/doacoes.php:38`
(mesma dupla no checkout da matrícula). Isso derruba a premissa registrada no briefing de que "V1 =
CPF porque a Unicopag exige o documento" (`docs/briefing-matricula-cursos-presenciais.md:507`): a
exigência é de *um documento numérico*, e o passaporte numérico de um doador estrangeiro serve.

Consequência prática: dá para aceitar doador e aluno de fora do Brasil **com o documento verdadeiro
deles**, sem inventar CPF. Gerar CPF aleatório para "destravar" é o caminho errado e está descartado:
um CPF válido sorteado tem chance na ordem de 1 em 4 de pertencer a uma pessoa real (~250 milhões
emitidos num espaço de 1 bilhão), a doação ficaria registrada na Unicopag, na adquirente e no livro
da filial no CPF de um estranho, e documento fabricado em série é motivo de encerramento da conta —
o que pararia todas as doações, não só as de fora.

**Técnica da sonda sem cobrança**: omitir `postback_url` de propósito. A API valida o payload inteiro
e devolve todos os erros de uma vez, então, se `customer.document` não aparece na lista, aquele
documento passou — e nenhuma transação é criada (422 não abre cobrança). Script em
`scratchpad/sondar_limites.php`.

### Ainda não sondado

Faltou rodar a matriz de limites (o classificador de ações barrou a segunda rodada). Em aberto:
faixa de tamanho aceita no documento numérico; se `phone_number` aceita telefone internacional com
código de país ou só o formato brasileiro; e o que fazer com passaporte que tem letra
(Portugal `N123456`, Alemanha `C01X00T47`), que a API recusa — cortar as letras do documento de
alguém não é opção.

## Por que a resposta da equipe é bloqueada pelo Gmail (21/09/2026)

Sintoma: a equipe responde o contato pela caixa do Google e volta um `Mail Delivery Subsystem`
dizendo "Mensagem bloqueada". **Não é e-mail inválido do destinatário** — o endereço está certo e o
chat já valida com `FILTER_VALIDATE_EMAIL`. O erro literal é:

```
550 5.7.26 Your email has been blocked because the sender is unauthenticated.
Gmail requires all senders to authenticate with either SPF or DKIM.
DKIM = did not pass
SPF [cruzvermelhariodejaneiro.org] with ip: [209.85.220.41] = did not pass
```

Consultado na zona em 21/09:

| registro | estado |
|---|---|
| `MX` do domínio raiz | `smtp.google.com` — a caixa é Google Workspace |
| **SPF do domínio raiz** | **não existe** (o único TXT na raiz é um `prtoolkit-verification`) |
| **DKIM do Google** (`google._domainkey`) | **não existe** |
| `_dmarc` | existe: `p=none`, `adkim=s`, `aspf=s` |
| `send.` (SPF + MX) e `resend._domainkey` | existem — são da Resend |

Ou seja: a raiz não autoriza ninguém a enviar por ela. O Google manda do IP dele (209.85.220.41),
o Gmail do destinatário confere e não acha nem SPF nem DKIM que cubram aquele IP, e recusa. Vale
para qualquer destinatário no Gmail — que é a maioria de quem escreve pelo chat.

**A correção são dois registros, nenhum deles toca a Resend:**

1. `TXT` em `@` (raiz): `v=spf1 include:_spf.google.com ~all` — sozinho já destrava, porque o
   Gmail exige SPF **ou** DKIM.
2. `TXT` em `google._domainkey`: a chave gerada no Admin do Google (Apps → Google Workspace →
   Gmail → Autenticar e-mail → gerar registro de 2048 bits, seletor `google`), e depois "Iniciar
   autenticação" no próprio Admin. Só o Admin gera essa chave.

**Não mexer** em `send.cruzvermelhariodejaneiro.org` (SPF e MX) nem em `resend._domainkey`: são da
Resend e derrubam todo o e-mail automático do site. O SPF novo vai na **raiz**, que hoje não tem
SPF nenhum, e não afeta a Resend porque o envelope dela é o subdomínio `send.`, que tem SPF próprio
— SPF se confere contra o envelope, não contra o `From:` visível.

`~all` (softfail) e não `-all`: com o DMARC em `p=none`, softfail não derruba nada que hoje
funcione, e ainda assim satisfaz a exigência do Gmail.

## Comprovante de inscrição em PDF (23/09/2026)

Todo aluno que paga a inscrição recebe, anexado ao e-mail de confirmação, um comprovante em PDF no
estilo do modelo que a filial enviou (o da Punção Venosa de 22/09): faixa vermelha, logo, título,
caixa do participante com borda vermelha, dados da inscrição, pagamento, empresa recebedora e rodapé.
Cores, posições e tamanhos foram lidos do próprio PDF modelo.

- **Onde**: `mcp_email_aluno_pago()` em `api/lib/email.php` gera o PDF e anexa. Vale para as duas
  versões do e-mail (com e sem acesso da escola) e para o reenvio de quando a escola devolve o acesso.
- **Nunca trava a confirmação**: a geração fica num `try`. Se falhar, o e-mail sai do mesmo jeito,
  sem anexo, e o texto volta a dizer "este e-mail é o seu comprovante" em vez de prometer um anexo
  que não está lá. O registro da inscrição anota "com/sem comprovante PDF".
- **Sem biblioteca**: `api/lib/pdf.php` escreve o PDF à mão (a Hostinger não tem Composer aqui e o
  FPDF não é baixável deste ambiente). Helvetica padrão do PDF, texto em cp1252, métricas oficiais
  para quebrar linha, logo como PNG de paleta lido direto dos blocos IDAT — sem GD no servidor.
  Cabe numa página A4 em qualquer caso: se nome, curso, custos e data de pagamento empurrarem o
  rodapé para fora, o espaço entre linhas aperta (nunca a fonte).
- **Logo**: `api/lib/comprovante-logo.png`, 1325 px (300 dpi no tamanho impresso), 32 cores, 31 KB,
  gerado do original de 1730x520 por `scripts/gerar_logo_comprovante.py`.
- **Empresa recebedora**: `O-CVB FILIAL RIO DE JANEIRO ENSINO LTDA - EPP`, CNPJ
  `67.733.551/0001-35` — a empresa de ensino da filial, que recebe a matrícula; **não** é o CNPJ da
  filial (08.560.973/0001-97, o das doações). Veio do comprovante UnicoPag de uma compra real pelo
  checkout e foi confirmado pelo Matheus em 23/09. `RECEBEDOR_NOME` e `RECEBEDOR_CNPJ` no
  `config.php` sobrepõem.
- **Código da compra** é o `unicopag_hash`, o mesmo que o comprovante da UnicoPag mostra.
- **Quatro ajustes em relação ao modelo**: "CPF:" em vez de "CPF/CNPJ:" (o checkout só aceita pessoa
  física); rótulos em caixa de frase, como no resto do site (o modelo misturava "Data do Pedido" com
  "Código da compra"); o rodapé diz de onde vêm os dados em vez de "comprovante fornecido"; e avisa
  "Este comprovante não substitui nota fiscal." (pedido do Matheus, 23/09). O nome
  do aluno sai com as iniciais maiúsculas e as partículas minúsculas ("joana maria dos santos" →
  "Joana Maria dos Santos"), sem baixar letra de ninguém ("McDonald" fica).
- **Conferir o visual**: `php scripts/previsualizar_comprovante.php` gera quatro casos (o do modelo,
  PIX com custos pago horas depois, nome e curso longos, e o pior caso) sem banco nem segredos.
- **Ordem de publicação**: `lib/pdf.php`, `lib/comprovante.php`, `lib/comprovante-logo.png` e
  `lib/email.php` **antes** de `lib.php`. O `lib.php` passa a exigir os dois arquivos novos: subir ele
  primeiro derruba o checkout inteiro até os outros chegarem.
- **No ar desde 23/09/2026**, conferido no próprio servidor (PHP 8.3.33): um diagnóstico temporário,
  já apagado, gerou o comprovante com dados fictícios e o PDF saiu idêntico byte a byte ao gerado
  aqui, fora a data de criação nos metadados. Os PHP publicados foram comparados com os do
  repositório pela API de arquivos.
- **Dados de exemplo são fictícios**: o comprovante real que serviu de modelo não deixa nome, CPF,
  código da compra nem horário no repositório (testes, pré-visualização e esta seção).

## Prazo de resposta: 3 dias úteis, por enquanto (23/09/2026)

Pedido do Matheus enquanto o fluxo da secretaria normaliza: todo lugar que prometia **2** dias úteis
passou a prometer **3** — contato da secretaria depois da inscrição e resposta ao chat. Para voltar,
são estas fontes (35 ocorrências), e depois regerar tudo:

`site/matricula-cursos-presenciais/api/lib/email.php` (`MCP_EMAIL_PRAZO`, vale para todos os
e-mails) · `site/chat/chat.js` (`PRAZO` do cabeçalho do chat) ·
`site/matricula-cursos-presenciais/static/checkout.js` · `site/faq-home.json` ·
`site/faq-idiomas.json` e `site/idiomas.json` ("three business days" / "tres días hábiles") ·
`scripts/gerar_matricula_presencial.py` · `scripts/gerar_bio.py` · `site/equipe.html` ·
`scripts/testar_checkout.php` (dois testes conferem o texto).

Regerar nesta ordem: `gerar_faq_home` → `gerar_matricula_presencial` → `gerar_checkout` →
`gerar_bio` → `gerar_doe` → `gerar_404` → `gerar_idiomas` → `chat_widget` (o `chat.js` muda de hash
e toda página que carrega o chat precisa da tag nova).

## Convenção de nome (19/09/2026)

"Cruz Vermelha Brasileira" sozinha é a instituição nacional. Em todo texto da filial o nome é o
completo, **Cruz Vermelha Brasileira Rio de Janeiro** (ou "Filial Rio de Janeiro"/"Filial do Estado
do Rio de Janeiro" onde já estava assim). A forma curta "Cruz Vermelha RJ" **não vale em texto
visível**: saiu do chat, dos e-mails, dos títulos, das descrições, dos `alt` e dos JSON-LD em 19/09 à
noite, a pedido do Matheus (a caixa do chat mostrava "Cruz Vermelha RJ"). Ela sobrevive só como
`alternateName` no JSON-LD da home, porque é o termo que as pessoas digitam no Google. Títulos seguem
"Assunto | Cruz Vermelha Brasileira Rio de Janeiro", até cerca de 60 caracteres (a home usa
"Cruz Vermelha Brasileira Rio de Janeiro | Site oficial"; a matrícula, "Cursos e matrícula | …").
Nos e-mails, `mcp_email_nome_oficial()` (`api/lib/email.php`) troca um nome curto vindo do
`config.php` (`EMAIL_REMETENTE`, `EMAIL_REMETENTE_CONTATO`) pelo nome completo, mantendo o endereço;
um nome próprio (ex.: "Secretaria de Cursos") é respeitado. `scripts/gerar_faq_home.py` recusa o nome
incompleto na FAQ. Os textos do catálogo da escola (`cursos.json`) são normalizados na geração da
página de matrícula por `nome_filial()` em `scripts/gerar_matricula_presencial.py`, então não
precisam ser editados à mão.

**Domínio antigo da filial: nenhuma ligação** (23/09/2026, a pedido do Matheus). O domínio que a
filial usava antes deste está em disputa judicial: não citar, não linkar, não redirecionar para cá,
não usar em e-mail nem em dados estruturados, em nenhum projeto. Todas as menções foram retiradas do
código e das páginas nessa data; as notícias da Redação no ar também foram conferidas.

## E-mail do domínio: Google Workspace e Resend (auditado em 20/09/2026)

Dois caminhos, que não se misturam: **as caixas da equipe** ficam no Google Workspace, no domínio
raiz; **os e-mails automáticos** (matrícula, doação, chat, newsletter) saem pela Resend, de
subdomínios próprios. Auditoria feita com consultas DNS reais e conferindo mensagens recebidas.

| O que | Estado | Onde |
| --- | --- | --- |
| MX do domínio | ✅ `1 smtp.google.com` | Workspace recebe tudo do domínio raiz |
| Verificação do domínio | ✅ `google-site-verification=OzGrLD5…` | TXT no `@` |
| SPF | ✅ `v=spf1 include:_spf.google.com ~all` | TXT no `@` |
| **DKIM do Google** | ❌ **não existe** | falta `google._domainkey` (e nenhum outro seletor responde) |
| DMARC | ⚠️ `p=none`, alinhamento estrito | só monitora; não age sobre falsificação |
| Caixa `contato@` | ✅ ativa | o próprio Google manda os avisos de onboarding para ela |
| Resend, subdomínio `info.` | ✅ DKIM + `send`/`rsend` | remetente de matrícula e doação |
| Resend, subdomínios `noticias.`, `parceria.` | ✅ | newsletter e parcerias |
| Serviço de e-mail da Hostinger | ❌ não existe nesta conta | `mail_listOrdersV1` devolve zero |

**O que falta fazer, e só o administrador do Workspace consegue**: gerar o DKIM em
_Admin console → Apps → Google Workspace → Gmail → Autenticar e-mail_, escolher o domínio, **Gerar
novo registro** (2048 bits, prefixo `google`) e depois **Iniciar autenticação**. O console devolve um
TXT; com ele em mãos, é um registro a acrescentar na zona (nome `google._domainkey`, TTL 3600). Sem
DKIM, mensagens enviadas pelo Gmail do domínio dependem só do SPF e ficam mais sujeitas a spam e a
falsificação.

**Resíduos do e-mail antigo da Hostinger**, para apagar no hPanel (DNS da zona). Três caminhos pela
API foram tentados em 20/09 e nenhum funciona, então não insista: `DNS_deleteDNSRecordsV1` responde
**422** sem filtro e o conector não repassa o filtro (nem como `filters`, nem como `zone`);
`DNS_updateDNSRecordsV1` com `is_disabled: true` responde "Request accepted" mas **ignora o campo** —
os registros voltam com `is_disabled: false`. A zona não foi danificada em nenhuma tentativa (os 422
são recusados antes de gravar). Pelo painel é seguro e leva um minuto:

- `autodiscover` CNAME → `autodiscover.mail.hostinger.com.`
- `autoconfig` CNAME → `autoconfig.mail.hostinger.com.`
- `hostingermail-a._domainkey`, `hostingermail-b._domainkey`, `hostingermail-c._domainkey` (CNAME)

Os dois primeiros são os piores: fazem Outlook e Thunderbird tentarem configurar uma conta na
Hostinger, que não existe mais. Os três DKIM são inertes. Nada disso derruba e-mail: o MX é do Google
e a entrega não passa por esses registros; é limpeza, não urgência.

Caminho no painel: **hPanel → Domínios → cruzvermelhariodejaneiro.org → DNS / Nameservers → Gerenciar
registros DNS**, localizar cada um dos cinco nomes e clicar em excluir. A Hostinger tira um snapshot
da zona antes de cada alteração, então dá para voltar atrás pelo próprio painel.

**Depois do DKIM**, vale endurecer o DMARC para `p=quarantine` e, mais adiante, `p=reject`. O
alinhamento estrito já em uso passa pelo DKIM da Resend (`d=` é o domínio) e pelo SPF do Gmail.

**Corrigido em 20/09**: os e-mails de doação saíam como `matricula@info.cruzvermelhariodejaneiro.org`,
porque `EMAIL_REMETENTE_DOACAO` estava vazio e caía no remetente da matrícula. Agora saem como
`doacao@info.cruzvermelhariodejaneiro.org`, com resposta para `contato@` (Workspace).

## Doação em `/doe/` (20/09/2026)

> **Religada em 19/10/2026** (seção "Google Ad Grants, 2ª recusa … etapa site 2"): o texto abaixo descreve a
> suspensão e serve de roteiro para suspender de novo.
>
> **Fora do ar de 25/09 a 19/10/2026, a pedido do Matheus.** `/doe/`, `/en/donate/` e `/es/donar/`
> respondem **503** com o aviso `site/doacao-indisponivel.html` (gerado por
> `scripts/gerar_doacao_indisponivel.py`, com o cabeçalho e o rodapé da home). 503 diz à busca que a
> saída é temporária. As regras ficam num `.htaccess` em cada uma das três pastas, e não na raiz: um
> `ErrorDocument 503` na raiz trocaria pelo aviso o 503 que a API da matrícula devolve quando o
> banco cai. A API não cria cobrança nova (`doacoes.php` responde 503), mas `webhook.php` e
> `status.php` seguem de pé para os pagamentos já iniciados, e `/doe/obrigado/` continua abrindo.
> Os links para `/doe/` (menu "Doe", FAQ, chat, campanha, bio, 404) continuam e levam ao aviso.
> **Para voltar:** apagar `site/doe/.htaccess`, `site/en/donate/.htaccess` e
> `site/es/donar/.htaccess`, aqui e no servidor (pela API do gerenciador de arquivos, como está em
> `scripts/publicar_hostinger.sh`), e limpar o cache da Hostinger.

A doação saiu do subdomínio `doar.cruzvermelhariodejaneiro.org` (app separado na Vercel) e passou a
acontecer **dentro do domínio principal**, em `https://cruzvermelhariodejaneiro.org/doe/`, com o
pagamento pela Unicopag. Motivo: endereço melhor para busca orgânica, um só padrão visual e o mesmo
backend que já cuida das matrículas. A inspiração de fluxo é a página da Cruz Vermelha de São Paulo
(`paybox.doare.org`): um cartão só, valor → dados → pagamento, sem sair da página.

- **Página** (`scripts/gerar_doe.py` → `site/doe/index.html`): cabeçalho, rodapé, CSS, GA4, Meta Pixel
  e chat vêm da home. Hero com o cartão de doação, "para onde vai sua doação", transparência
  (CNPJ, utilidade pública, verbete da Wikipédia), como funciona e 7 perguntas frequentes com
  `FAQPage`. JSON-LD: `WebPage`, `BreadcrumbList`, `DonateAction` e `FAQPage`.
- **Tela de agradecimento** (`site/doe/obrigado/index.html`, `noindex`): endereço próprio
  `/doe/obrigado/?t=<token>`, como o `/thankyou/<id>` de São Paulo. Mostra o PIX a pagar (QR, copia e
  cola) ou o comprovante, confirma sozinha pelo `status.php` e é para onde os e-mails apontam.
- **Front-end** (`site/doe/static/doe.js` + `doe.css`): valores sugeridos, valor livre, PIX ou cartão,
  opção de cobrir os custos de processamento, máscaras e as mesmas validações do servidor. Eventos
  GA4 (`begin_checkout`, `add_payment_info`, `purchase`) e Meta (`InitiateCheckout`, `AddPaymentInfo`,
  `Purchase`), com UTMs guardadas na `sessionStorage`.
- **Backend** (`site/doe/api/`): `info.php`, `doacoes.php`, `status.php`, `webhook.php`. Reaproveita o
  bootstrap do checkout (`site/matricula-cursos-presenciais/api/lib.php`): mesmo banco, mesmo cliente
  da Unicopag, mesma moldura de e-mail. O que é próprio da doação fica em `lib/doacao.php` (tabela
  `mcp_doacoes`, criada sozinha) e `lib/email_doacao.php` (PIX em aberto, comprovante de doação
  confirmada e aviso à equipe). `mcp_unicopag()` ganhou um parâmetro de chave, porque a **conta da
  Unicopag das doações é outra**, configurada em `site/doe/api/config.php` (só no servidor, fora do
  repositório; modelo em `config.example.php`). O que não estiver lá cai para a configuração geral do
  checkout: banco, Resend, `SITE_URL`, taxas e e-mails.
- **Quem processa e para onde vai**: a Unicopag recebe a doação e repassa o valor à filial, do mesmo
  jeito que a Cruz Vermelha de São Paulo usa o Doare (no PIX dela aparece "Doare Servicos
  Financeiro"). Isso é dito **uma vez só**, na pergunta "A doação é segura? Quem processa o
  pagamento?", para o nome no extrato não surpreender quem doou sem roubar o foco da doação. O selo
  de confiança e a transparência falam da filial, não do meio de pagamento.
- **Doação mensal** (29/10/2026, código pronto, desligada): assinatura no cartão pela API de assinaturas da
  Unicopag (`https://subscription.unicopag.com.br/api/v1`, `Authorization: Bearer`), um plano mensal só e o valor
  de cada doação na própria assinatura; cada mês pago vira uma linha de `mcp_doacoes` com comprovante. Liga com
  `DOACAO_MENSAL = 1` e `DOACAO_MENSAL_PLANO_ID` no `config.php` do servidor. Funcionamento, roteiro para ligar,
  teste e volta atrás em [`docs/doacao-mensal.md`](docs/doacao-mensal.md).
- **E-mail de agradecimento** (`mcp_doacao_montar_email_confirmada`): personalizado, não genérico.
  O assunto leva o primeiro nome e o valor ("Obrigado, Maria! Sua doação de R$ 105,00 foi
  confirmada"); o corpo abre com o nome no título, mostra um selo com o valor e a data, e um bloco
  **"o que esse valor sustenta"** que muda conforme a faixa doada (`mcp_doacao_impacto()`: até R$ 60
  material de primeiros socorros, até R$ 100 educação preventiva, até R$ 250 voluntariado, acima
  disso ação comunitária — as mesmas referências de `IMPACTO` em `scripts/gerar_doe.py`, que precisam
  ser mudadas nos dois lugares). Depois vêm os parágrafos que só aparecem quando cabem: cobriu os
  custos, doação anônima, doação mensal. Fecha com o comprovante (protocolo e CNPJ), o convite para
  acompanhar as ações e para se cadastrar como voluntário, e a assinatura da equipe. A versão em
  texto puro acompanha as mesmas variações.
- **Doação anônima**: caixa "Quero doar anonimamente" antes do aceite. Grava `anonimo` em
  `mcp_doacoes` (coluna criada sozinha por `mcp_garantir_colunas`), aparece como "Divulgação: doação
  anônima" no comprovante e no aviso à equipe, e a tela de agradecimento confirma. Nome, CPF, e-mail
  e telefone continuam obrigatórios porque a Unicopag exige, mas a filial não usa o nome em
  agradecimento público. Mesma ideia do `discloseDonorCheckbox` da página de São Paulo.
- **Marcação de origem**: os botões da Campanha do Agasalho levam
  `?utm_source=site&utm_medium=agasalho&utm_campaign=campanha-agasalho` e o da home
  `utm_medium=home`; o `doe.js` guarda as UTMs e elas entram na doação e no aviso à equipe. O link do
  menu fica sem marcação, porque é navegação.
- **Endereços antigos**: `/doacao.html` responde **301** para `/doe/` (regra em `site/.htaccess`); o
  arquivo continua no repositório, mas a regra vem antes. O subdomínio
  **`doar.cruzvermelhariodejaneiro.org` saiu da Vercel em 20/09/2026**: virou subdomínio da Hostinger
  (`hosting_createWebsiteSubdomainV1` trocou o CNAME da Vercel por um ALIAS do CDN da Hostinger) com a
  pasta `site/doar/`, cujo `.htaccess` responde 301 para `/doe/`. Certificado emitido e ativo. O
  projeto antigo na Vercel continua existindo, sem tráfego: pode ser apagado lá quando quiser.
- **Testes**: `php scripts/testar_doacao.php` (59 testes, sem banco e sem rede) cobre configuração,
  valores, protocolo, visão pública (sem CPF, hash do provedor, IP ou telefone) e os três e-mails.

## Verificação de documentos em `/verificar/` (24/09/2026, escondida)

Página que confere documentos e publicações que a filial registrou na trilha pública de auditoria:
ofícios, certificados de curso, comunicados à imprensa, matérias, documentos do portal de
transparência, parcerias (MROSC) e a página de canais oficiais. O registro é encadeado por hash e fecha
um lote por dia, com carimbo de tempo RFC 3161 (FreeTSA), âncora no Bitcoin (OpenTimestamps) e manifesto
assinado (Ed25519). A página só consulta: quem registra, fecha os lotes e grava as provas é a Redação
(`POST https://redacao.cruzvermelhariodejaneiro.org/api/publico/verificar`, construída em paralelo).

**Escondida, de propósito.** O lançamento é discreto:

- `noindex, nofollow, noarchive` na meta tag e no cabeçalho `X-Robots-Tag` de `site/verificar/.htaccess`,
  que vale para a pasta inteira, inclusive para o que a Redação gravar por FTP em `lotes/`.
- Nenhum link para `/verificar/` em página, menu, rodapé, sitemap, hreflang, `llms.txt` ou `robots.txt`
  (pôr no `robots.txt` seria anunciar o caminho). `conferir_links.py` e `validar_jsonld.py` deixam a pasta
  de fora; `conferir_links.py` e `rastrear_site.py` acusam como falha qualquer link de página pública para
  ela; `gerar_sitemaps.py` tem lista fechada e ainda descarta página com `noindex`.
- **O código na URL funciona como senha do registro** (`?c=` vem do QR code), então nada de terceiros:
  sem GA4, sem Meta Pixel, sem Google Fonts (a "Inter Reserva" segura o texto na fonte do aparelho, nas
  medidas da Inter) e sem o chat, que manda o endereço da página, com o código, no aviso à equipe. Soma-se
  `Referrer-Policy: no-referrer` (meta e cabeçalho), uma CSP com o hash de cada script inline
  (`default-src 'none'`; `connect-src` só para a API e, para o teste local, localhost),
  `frame-ancestors 'none'` e um 404 próprio da pasta: o 404 geral do site carrega GA4 e Pixel.
- O endereço da API é fixo no código. `?api=` troca o servidor só com a página em `localhost` ou
  `127.0.0.1`, com a faixa "Modo de teste" na tela. No domínio de verdade, um link com `?api=` mostraria
  "Confere" vindo do servidor de qualquer um.

**Três jeitos de consultar.** Digitando o código (26 caracteres; 32 no ofício; `XXXX-XXXX` no
certificado; também vale a impressão digital SHA-256, de 64, e o link inteiro colado), pelo link do QR
code (`/verificar/?c=<código>` consulta sozinho) ou soltando o arquivo: o navegador calcula o SHA-256
(`crypto.subtle`) e só ele vai para a API, com limite de 100 MB. O arquivo não sai do aparelho. A
validação no navegador é leve (tamanho e caracteres) e vai o que a pessoa digitou, sem as bordas; quem
decide é o servidor.

| Resposta da API | O que a página mostra |
| --- | --- |
| 200, `vigente`, com lote | **Confere** (verde, ícone de confirmação): "Confere: ofício autêntico" |
| 200, `vigente`, lote nulo | **Registrado — prova em confirmação** (azul, relógio): registrado, lote do dia ainda aberto |
| 200, `substituido` | **Substituído** (âmbar), com a data e a versão nova (código, link e botão para verificá-la) |
| 200, `revogado` / `retirado` | **Revogado** (vermelho) / **Retirado do ar** (cinza), com a data |
| 200, `encontrado: false` | **Não encontrado**, com "Isso não prova que o documento seja falso…" |
| 400 / 429 | **Código não reconhecido** / **Limite de consultas** (com o tempo do `Retry-After`) |
| 5xx, erro de rede, 20 s sem resposta | **Serviço indisponível**, tente mais tarde |

Cada resultado traz o tipo em palavras, as datas no horário de Brasília (as de classe V e C, que chegam
só com o dia, saem como vieram, sem passar por fuso, senão 01/09 viraria 31/08), versão, título e link
(só classe P), o bloco do certificado (classe C), as impressões digitais com botão de copiar, o estado das
provas (Bitcoin, RFC 3161, manifesto assinado, cadeia íntegra) e os arquivos para baixar. Tudo o que vem
da API entra como texto (`textContent`, nunca `innerHTML`); só vira link o que começa com `https://`,
sempre com `rel="noopener noreferrer"`. "Imprimir relatório" gera o "Relatório de verificação" com a
consulta, o `consultado_em` e o resultado inteiro, sem menu, rodapé e botões. Abaixo do formulário ficam
"O que é esta página" e "Como conferir sem depender da Cruz Vermelha" (`sha256sum`, `ots verify`,
`openssl ts -verify` com os certificados da FreeTSA, `openssl pkeyutl -verify -rawin` e o
`sha256sum compromisso.bin`).

**Arquivos de prova**, gravados pela Redação por FTP (podem ainda não existir; a página não depende deles
para funcionar): `/verificar/chave-publica.pem` (e uma cópia permanente de cada chave em
`/verificar/chaves/<chave_id>.pem`, para conferir lotes antigos depois de uma troca de chave),
`/verificar/lotes/indice.json` e, por dia,
`/verificar/lotes/AAAA-MM-DD/` com `manifesto.json`, `manifesto.json.sig`, `manifesto.json.tsr`,
`compromisso.bin` e `compromisso.bin.ots`. O `.htaccess` da pasta dá o tipo certo a `.ots`, `.sig`,
`.bin`, `.tsr` e `.pem` e manda revalidar `.json` e `.ots` (a prova do Bitcoin é completada depois da
publicação). Sem regra de rewrite, para não mexer nesses arquivos.

**Regenerar**: `python3 scripts/gerar_verificar.py` grava `site/verificar/index.html` e
`site/verificar/404.html`. Rodar de novo quando mudarem o cabeçalho, o rodapé ou o CSS da home; não
editar o HTML gerado. O gerador trava se faltar o `X-Robots-Tag` no `.htaccess`, se aparecer script,
fonte ou pixel de terceiros, se o JS usar `innerHTML` ou se sobrar marcador. Ícones novos da página
(estados, imprimir, baixar) entraram em `scripts/icones.json`.

**Testar localmente**:

```
python3 scripts/gerar_verificar.py
python3 -m http.server 8767 --bind 127.0.0.1 --directory site
```

e abrir `http://127.0.0.1:8767/verificar/?api=http://127.0.0.1:8799&c=<código>`, com uma API falsa em
`127.0.0.1:8799` que responda `POST /api/publico/verificar` pelo contrato e o `OPTIONS` do CORS
(`Access-Control-Allow-Origin: http://127.0.0.1:8767`, `Access-Control-Allow-Headers: Content-Type`,
`Access-Control-Expose-Headers: Retry-After`). A API de verdade só aceita a origem do site e não serve
para teste local; sem API nenhuma, a página mostra "Serviço indisponível", o que basta para conferir o
layout. Para renderizar igual ao ar, o `site/assets/` local precisa de `otim/logo-cvb-rj-520.webp`,
`favicon.svg` e `favicon.png`. Testado assim em 24/09/2026, no Chromium (Playwright), com uma API falsa
com um cenário por estado: 190 conferências, entre elas o SHA-256 do navegador igual ao `sha256sum`
(seletor e arrastar), dados hostis da API (marcação, `javascript:`, `http:`, `data:`) virando texto, as
mesmas datas com o aparelho em Honolulu e Tóquio, `?api=` ignorado fora de localhost, impressão,
teclado, 360 px sem rolagem lateral e nenhum pedido de rede além do site e da API.

### Checklist de abertura

Antes de publicar (a página vai ao ar, ainda escondida):

1. API da Redação no ar, com CORS para `https://cruzvermelhariodejaneiro.org` (preflight `OPTIONS`
   incluído) e `Access-Control-Expose-Headers: Retry-After`. Sem esse cabeçalho, o navegador não deixa a
   página ler o tempo de espera, e o 429 diz "aguarde alguns minutos".
2. `python3 scripts/gerar_verificar.py` sem erro.
3. Publicar nesta ordem, para a página nunca ir ao ar sem o cabeçalho `noindex`:
   `scripts/publicar_hostinger.sh site/verificar/.htaccess site/verificar/404.html site/verificar/index.html`,
   e limpar o cache.
4. Conferir ao vivo: `curl -sI https://cruzvermelhariodejaneiro.org/verificar/ | grep -i x-robots-tag`, o
   mesmo numa URL inexistente dentro da pasta (tem de cair no 404 próprio) e, quando houver, num arquivo
   de `lotes/`; abrir com um código real e com um inventado; no DevTools, aba Rede, só pedidos ao próprio
   site e à API.
5. Nenhuma referência ao caminho fora da pasta: `grep -rnE 'verificar(/|"|\?|#)' site --exclude-dir=verificar
   --exclude=config.php` vazio e `python3 scripts/conferir_links.py` sem "link para página escondida".
6. A Redação publica `chave-publica.pem` em `/verificar/` e fecha o primeiro lote em `/verificar/lotes/`;
   rodar uma vez, à mão, os comandos de "Como conferir" com esses arquivos.

Para abrir ao público, quando for decidido:

1. Tirar o `noindex` da página (meta tag no gerador) e passar o `X-Robots-Tag` do `.htaccess` da pasta para
   um `.htaccess` em `lotes/`: as provas continuam fora da busca.
2. Canonical, descrição e Open Graph próprios no gerador.
3. Link no rodapé (na home, que os geradores copiam), entrada em `PAGINAS` do `gerar_sitemaps.py` e no
   `llms.txt`.
4. Tirar `verificar` de `ESCONDIDAS` em `conferir_links.py`, `validar_jsonld.py` e `rastrear_site.py`.
5. Continuar sem GA4, Pixel, fontes de terceiros e chat, com `no-referrer`: o código segue indo na URL.

## Acervo em `/acervo/`: a parte pública (24/09/2026)

`cruzvermelhariodejaneiro.org/acervo/` é a parte pública do acervo da filial. A parte privada é a
tela **Acervo** da Redação (`redacao.cruzvermelhariodejaneiro.org/acervo`, com login): lá a equipe
manda os arquivos para o R2, cataloga cada item e decide o que vai para o site. O que não for
publicado fica só no R2, fora do site. `/acervo/equipe/` é a porta da equipe no domínio principal:
um 302 para essa tela, fora da busca (`Disallow` no `robots.txt` e `rel="nofollow"` no link).

Quem é dono de quê (nada deste repositório escreve dentro de `site/acervo/`: a pasta é da Redação
e seria sobrescrita na publicação seguinte):

| O quê | Quem gera | Como chega ao ar |
| --- | --- | --- |
| `/acervo/` (apresentação), `/acervo/<coleção>/` e `pagina/N/`, `/acervo/<coleção>/<item>/`, `/acervo/arquivos/` (WebP e PDF) e `/acervo/.htaccess` | Redação (`lib/acervo/paginas.ts` e `publicacao.ts`) | FTP, a cada item publicado; o botão "Atualizar páginas" refaz tudo |
| as coleções e os itens no `sitemap.xml`, com a imagem de cada item | Redação (`lib/site/sitemap.ts`) | idem |
| `/en/archive/` e `/es/acervo/` | `scripts/gerar_idiomas.py` (textos em `site/idiomas.json`) | `scripts/publicar_hostinger.sh` |
| link "Acervo" no rodapé | as páginas daqui; a Redação põe o mesmo link nas dela | idem |
| `robots.txt` | os dois repositórios gravam o mesmo conteúdo (a Redação regrava a cada notícia) | idem |
| `site/assets/otim/og-acervo.jpg` (1200×630, imagem de compartilhamento) | `scripts/gerar_og_acervo.py` | idem (`site/assets/` não é versionada) |
| `/acervo/`, `/en/archive/` e `/es/acervo/` no `sitemap-paginas.xml`, com os três hreflang | `scripts/gerar_sitemaps.py` | idem; o gerador só inclui o que já responde 200 |

O que as páginas levam para a busca:

- **Endereço permanente.** Depois da primeira publicação, coleção e endereço do item não mudam
  (trava no banco da Redação). Retirar um item do site apaga a página e os arquivos dele.
- **Dados estruturados.** `CollectionPage` + `Collection` na apresentação, `CollectionPage` +
  `ItemList` em cada coleção (24 itens por página, com `rel=prev/next` na navegação), `ItemPage`
  em cada item com `ImageObject` (licença, crédito, autoria e aviso de direitos, que o Google
  Imagens mostra como "Detalhes da licença"), `VideoObject` (miniatura do YouTube ou do Vimeo) ou
  `DigitalDocument` (PDF), sempre com `BreadcrumbList`.
- **Imagens.** Três larguras em WebP (480, 960 e 1600), sem EXIF (a localização de uma foto não
  vaza), com `srcset`, texto alternativo obrigatório e `max-image-preview:large`.
- **Compartilhamento.** `og:image` e cartão grande do X por item (a própria foto; PDF e vídeo sem
  imagem usam `og-acervo.jpg`).
- **PDF.** Servido pelo próprio domínio, com cabeçalho `Link: rel="canonical"` apontando para a
  página do item: a busca junta os dois em vez de indexar o PDF solto.
- **Idiomas.** O catálogo é em português (a língua do material). `/en/archive/` e `/es/acervo/`
  apresentam o acervo e levam ao português; os três se declaram por `hreflang` (e `x-default` no
  português), no HTML e no sitemap.

Primeira publicação (cada passo depende de aprovação):

1. Redação: aplicar a migração `20260926003000_cvrj_acervo.sql`, pôr `R2_BUCKET_ACERVO=cvrj-acervo`
   (e as outras `R2_*`) na Vercel e publicar.
2. Aqui: `python3 scripts/gerar_og_acervo.py` e publicar `/en/archive/`, `/es/acervo/`, as páginas
   com o rodapé novo, `robots.txt`, `llms.txt` e `site/assets/otim/og-acervo.jpg`. A apresentação
   `/acervo/` e o `.htaccess` dela saem do código da Redação: publicados junto na primeira vez, e a
   Redação passa a regravá-los.
3. Conferir: `/acervo/` 200, `/acervo/equipe/` 302 para a Redação, `/acervo/nao-existe/` 404.
4. `python3 scripts/gerar_sitemaps.py`, publicar os sitemaps e limpar o cache.
5. Search Console: inspecionar `/acervo/` e pedir a indexação.

**Publicado em 24/09/2026** (passos 2 a 4): `/acervo/` (apresentação sem itens, gerada com o código
da Redação) e o `.htaccess` dela, `/en/archive/`, `/es/acervo/`, o rodapé novo em 20 páginas,
`robots.txt`, `llms.txt`, `og-acervo.jpg` e os sitemaps. Conferido ao vivo: os arquivos iguais aos
do repositório, `/acervo/` 200, `/acervo/equipe/` 302 para a Redação, `/acervo` 301 para a barra,
página inexistente 404, `/verificar/` continua fora (404) e os 90 links internos respondem 200.
Falta o passo 1 (Redação no ar): até lá, `/acervo/equipe/` leva a uma tela que ainda não existe na
Redação publicada, e os itens só entram quando a tela Acervo estiver no ar.

## Acervo no Cloudflare R2: cópia do site (24/09/2026)

O acervo da filial fica no bucket privado `cvrj-acervo` do Cloudflare R2 (buckets, travas e tokens
em `docs/armazenamento-r2.md`, no repositório da Redação). `scripts/copiar_site_para_o_acervo.sh`
copia o site como está no ar para `site/AAAA-MM-DD/`, com um `MANIFESTO.sha256` (conferir com
`sha256sum -c`) e um `SOBRE.txt`:

```bash
R2_ACCOUNT_ID=… R2_ACCESS_KEY_ID=… R2_SECRET_ACCESS_KEY=… scripts/copiar_site_para_o_acervo.sh
```

- Segue os links a partir da home com `wget`: entra o que o público vê (as notícias da Redação
  incluídas). O que não tem link, como `/verificar/`, e o que o servidor não entrega
  (`config.php`, `api/`) ficam de fora por construção.
- A pasta `site/` do bucket tem trava de 30 dias: uma cópia enviada não se apaga nem se troca, e
  rodar duas vezes no mesmo dia é recusado.
- Usar um token do R2 só do bucket do acervo (Object Read & Write), nunca o de administrador.
- A primeira cópia, de 24/09/2026, tem 145 arquivos (21,7 MB) e foi conferida arquivo por arquivo
  pelo manifesto, baixada de volta do R2.

## Revisão de erros, informações e SEO depois das atualizações de 24/09 (25/09/2026)

Pedido do Matheus: uma revisão de todo o site depois de um dia de muitas atualizações, com atenção
ao SEO e às informações. Três frentes: as auditorias automáticas (`rastrear_site.py`,
`conferir_links.py`, `validar_jsonld.py`, `auditar_seo.py`), a conferência de cada informação
contra a fonte (catálogo da escola ao vivo, `/doe/api/info.php`, Wikipédia, o próprio código) e a
auditoria das páginas que a Redação gera (`/noticias/`, `/privacidade/`, `/termos/`, `/acervo/`).

### Site estático (publicado em 25/09, conferido ao vivo)

| Estava assim | Ficou | Onde |
|---|---|---|
| FAQ (PT, EN, ES e chat) prometia escolher "única ou mensal" na doação | a doação mensal ainda não existe (`"mensal": false`): por enquanto é avulsa | `faq-home.json`, `faq-idiomas.json` |
| "Últimas vagas" no Cuidador de Idosos e "próxima turma em breve" na Punção | a escola não tem turma aberta de Cuidador; agora escolaridade mínima e "datas na plataforma da escola" | `index.html` |
| FAQ mandava ver datas e escolher turma na página de matrícula | a página não mostra datas nem turma: a secretaria confirma por e-mail | `faq-home.json` |
| "10h às 17h" como horário dos cursos | é o horário de receber donativos; curso segue o horário da turma (Bombeiro Civil é à noite) | FAQ PT/EN/ES |
| R$ 99 de inscrição sem explicar os R$ 100 da escola; EN/ES diziam "sem parcelas" | R$ 99 pelo site, R$ 100 direto na escola; a escola parcela com juros | FAQ, matrícula, `idiomas.json`, `llms.txt` |
| EN/ES: filial "servindo desde 1908" | 1908 é a nacional; a pessoa jurídica da filial é de 2006 | `idiomas.json` |
| LinkedIn e TikTok no rodapé apontando para a página inicial das redes | só Facebook e Instagram (como já dizia o briefing) | home, equipe e as 22 páginas geradas |
| Menu por cima do seletor PT/EN/ES entre 1181 e ~1300 px e entre 1367 e ~1420 px | sanfona até 1320 px e menu compacto até 1440 px; folga mínima de 22 px com a Inter | CSS da home e da equipe |
| `llms.txt` com resposta em 2 dias úteis | 3 dias úteis | `llms.txt` |
| "tombado pelo IPHAN" | tombamento provisório federal, comunicado em 2021 | `equipe.html` |
| Bio citava campanha de alimentos | não existe; só a Campanha do Agasalho | `gerar_bio.py` |
| `/index.html` e `/en/index.html` respondiam 200 (cópias) | 301 para o endereço com barra | `.htaccess` |
| Sitemap de notícias sem as 7 matérias de 24/09 | 20 matérias | `gerar_sitemaps.py` |

Também: `og:site_name` e o `WebSite` do JSON-LD como "Cruz Vermelha Brasileira Rio de Janeiro"; o
nó da organização das homes EN/ES com o mesmo nome e a mesma URL da home em português (o `@id` é
o mesmo, então os dados não podem se contradizer); `availableLanguage` pt-BR, en, es; "8 hours" na
página de cursos em inglês; ÚnicoPag com a grafia da empresa; aviso sem JavaScript certo em cada
página do checkout; Lei Lucas sem "Stop the Bleed" (a escola tirou do curso).

**Ordem dos geradores quando o `chat.js` muda** (a FAQ muda o `chat.js`): `gerar_faq_home` →
`chat_widget` → geradores das páginas (`gerar_matricula_presencial`, `gerar_checkout`, `gerar_bio`,
`gerar_doe`, `gerar_404`, `gerar_idiomas`, `gerar_verificar`) → `chat_widget` de novo →
`aplicar_imagens_otimizadas`. Rodar o `chat_widget` só no fim deixa as páginas geradas com o hash
velho do chat, e rodar antes do `gerar_404` apaga as tags do chat do 404.

### Páginas da Redação (PR #201 da Redação, em produção)

Títulos de 96 a 104 caracteres, JSON-LD incompleto, datas que zeravam a cada republicação, PNG de
1,5 a 2 MB sem medidas, cabeçalho e rodapé diferentes da home, WhatsApp e Markdown cru com o
endereço `/api/private-blob` à mostra: tudo corrigido no gerador. O detalhe está no PR e em
`ARQUITETURA.md` §7.6 da Redação. **"Regerar as páginas das notícias"** (Configurações, só admin)
refaz as matérias no ar com o molde novo; precisa de login de admin, então é um clique do Matheus
depois do deploy.

### Conteúdo das matérias (banco da Redação, aprovado pelo Matheus em 25/09)

- Lei Lucas e SBV: WhatsApp da secretaria trocado pelo chat do site (o atendimento é por e-mail).
- SBV e Primeiros Socorros Básico: link do SAMU atualizado (o antigo redirecionava); a notícia de
  2024 do Ministério passou a pedir login e saiu das fontes.
- "Cruz Vermelha RJ" pelo nome completo em quatro textos e no título do Setembro Amarelo; título da
  ciclovia fora da caixa alta.
- `/noticias/7-de-setembro/` fica (subtítulo que estava cortado, legenda que descreve o cartaz e
  "cadastro encerrado" no lugar do botão sem link). As duas duplicatas do chamado saíram do ar, com
  301 para ela (`REDIRECIONAMENTOS_DAS_NOTICIAS` na Redação; o `.htaccess` de `/noticias/` já foi
  enviado e as pastas velhas foram apagadas do servidor).
- A versão anterior de cada matéria ficou em `content_versions` (ponto de restauração) e cada
  correção tem registro em `activity_log`. `updated_at` não mudou: a correção é pontual, e assim o
  "Regerar" não pula essas matérias.

### Ficou de fora, de propósito

- **Telefone (21) 99992-2864 no rodapé e no JSON-LD**: é o WhatsApp da secretaria, e a FAQ diz que
  o atendimento é por e-mail. Mantido por coerência de nome, endereço e telefone com o Google; se o
  número não deve atender, sai do rodapé e do `telephone`.
- **Trilha de auditoria**: as migrações ainda não estão em produção; a republicação só registra a
  versão na trilha quando a RPC existir.

## Visitas de pessoas × robôs no Google Analytics (27/09/2026)

Pergunta do Matheus: quantas das visitas de outros países no GA4 são de gente? O GA4 descarta
sozinho só os robôs que se declaram (lista da IAB). Navegadores automatizados que rodam o
JavaScript a partir de data centers (raspadores, ferramentas de SEO e de velocidade, robôs de IA,
as ondas vindas da China e de Singapura) entram como visitas, quase sempre de outro país, sem
engajamento e numa página só.

- **Desde 27/09, o aviso de cookies funciona como filtro:** o GA4 só carrega depois de um clique
  em "Aceitar", e robô não clica. O preço é não contar quem recusa. Comparar o antes e o depois
  por país mostra o tamanho do problema: país cuja audiência "some" depois do aviso era robô.
- `scripts/analisar_visitantes_ga4.py` lê o GA4 pela Data API e classifica cada combinação de
  país, cidade, navegador, sistema, resolução, idioma, origem e página de entrada em robô, provável
  robô, pessoa ou indefinido. Por país, mostra a faixa de pessoas reais (mínimo: só sessões
  engajadas; máximo: tudo que não parece robô), antes e depois do aviso, por onde as pessoas de
  fora chegam e as maiores fontes de robô. `--teste` confere a classificação sem rede.
- **A Data API não aceita chave de API**, só conta de serviço. Para rodar: criar uma conta de
  serviço no projeto do Google Cloud (sem papel nenhum no projeto), gerar a chave JSON, adicionar o
  e-mail dela como **Leitor** na propriedade do GA4 e passar `GA4_CHAVE_JSON` (caminho da chave,
  fora do repositório) e `GA4_PROPRIEDADE` (ID numérico). A chave só lê o Analytics; apagar
  depois do uso.

## Aviso de cookies, políticas obrigatórias e fim dos convites para doar (27/09/2026)

Pedido do Matheus: as páginas de política que todo site precisa ter, o aviso de cookies, nas três
línguas, em todos os sites feitos para a filial; e tirar do ar tudo o que convida a doar dinheiro
(a doação online está suspensa desde 25/09). Decisão dele sobre o encarregado: **sem nome por
enquanto**, com `contato@cruzvermelhariodejaneiro.org` como canal do titular (art. 11 da Resolução
CD/ANPD nº 2/2022, agente de pequeno porte).

### Aviso de cookies (LGPD; Guia de Cookies da ANPD, 2022)

- `site/consentimento/consentimento.js` (cache de um ano; a URL leva o hash do conteúdo): aviso
  com **Rejeitar, Personalizar e Aceitar todos**, do mesmo tamanho; painel com Necessários (sempre
  ligados), Estatística e Marketing (desligados até a pessoa ligar); textos pela língua da página.
  Qualquer elemento com `data-cvrj-cookies` reabre o painel ("Preferências de cookies" em todo
  rodapé). Esc fecha e devolve o foco; o painel prende o Tab.
- A escolha fica no cookie `cvrj_consentimento` (`v=1&e=0|1&m=0|1&t=<unix>`, 12 meses,
  `Domain=.cruzvermelhariodejaneiro.org`): quem escolheu no site principal não é perguntado de novo
  nos subdomínios (Impacto das Cores, Punção Venosa, Redação).
- O bloco de medição da home (entre `<!-- Google tag (gtag.js) -->` e `<!-- End Meta Pixel Code -->`)
  começa com o Consent Mode v2 negado. **Modo de consentimento avançado do Google (02/11/2026, decisão
  do responsável):** o gtag.js é baixado em **toda** visita, depois do `load` (na bio, na hora), com ou
  sem escolha; sem "sim" para estatística ele não grava `_ga` nem guarda identificador, e manda só
  sinais da visita e dos eventos, que o Google usa para estimar os totais (GA4 e Google Ads). Quem já
  escolheu tem a escolha aplicada no próprio `<head>`, antes do `gtag('config')`, para o `page_view`
  já sair com ela; `url_passthrough` leva o `gclid` pelo endereço quando não há cookie de anúncio. O
  bloco é o único que baixa o gtag.js (uma vez por página); o `consentimento.js` só baixa o
  `/assets/medicao-eventos.js` (desde 02/11/2026; `docs/rastreamento.md`). O
  **fbevents.js continua só com permissão de marketing** (`window.cvrjMedicao.aplicar`, que também
  chama `fbq('consent', 'grant')`). Revogar manda o consentimento `denied` ao gtag (que volta a medir
  sem cookie), chama `fbq('consent', 'revoke')` e apaga `_ga*`, `_gid`, `_fbp` e `_fbc`. A chave
  `ga-disable-G-HDYZZ5JZHF`, que o "não" ligava até 02/11/2026, saiu: ela cortaria também os sinais
  sem cookie. O aviso diz no primeiro nível, numa frase, que a medição sem cookies acontece; a
  Política de Cookies e a de Privacidade (tratamento próprio, por legítimo interesse) explicam o
  resto. A `REVISAO` do aviso (2) não mudou: ela trata do que vai à Meta, e isso não mudou. Lista de
  publicação: `scripts/publicacao-consentimento-avancado.txt`. O pixel em `<noscript>` saiu (sem JavaScript não há escolha). **Não há
  `fbq('consent', 'revoke')` antes do `init`:** de 27/09 a 02/10 essa linha travou o Pixel, que
  baixava e não enviava nada, nem para quem aceitou (detalhes em `docs/rastreamento.md`).
- `scripts/consentimento.py` carimba o hash do aviso na home e copia o bloco para as páginas
  mantidas à mão (equipe, campanha, `doacao.html` e o Impacto das Cores, este com o endereço
  completo do aviso). Rode **antes** dos geradores, que copiam o bloco da home.
- A origem da visita (utm, fbclid, gclid) só vai com a inscrição, com a mensagem do chat ou para a
  escola (bio) se a pessoa permitiu estatística.
- Conferido no Chromium, página por página (33 páginas, antes do modo avançado de 02/11/2026; desde
  então o gtag.js é baixado antes da escolha, sem cookies): nenhum pedido ao Google ou à Meta antes da
  escolha; "Aceitar todos" baixa os dois scripts; revogar apaga os cookies; a Política de Cookies
  mostra a escolha atual.
- Baixar o script não basta: `scripts/conferir_pixel.js` exige que os eventos cheguem à Meta
  (PageView, ViewContent, InitiateCheckout) depois de aceitar, e nada sem permissão. Os envios
  são abortados no teste. Com `--repositorio`, usa as páginas de `site/` no lugar das do ar, para
  conferir antes de publicar.

### API de Conversões da Meta (02/10/2026)

Os eventos do funil saem também pelo servidor, com o mesmo id que o Pixel usa no navegador, e a Meta junta
os dois. Só para quem aceitou marketing no texto atual do aviso, marcado no cookie com `r=2` (quem tinha
aceitado antes, ou no aviso da Punção, é perguntado de novo). O token da inscrição nunca vai: os ids da
compra são um hash dele (`id_compra`). Depois da inscrição, quem abre o link só consegue retirar a
permissão. Detalhes, tabela de eventos e o que fica guardado em `docs/rastreamento.md`.

- `api/lib/meta.php`: monta e envia os eventos, depois da resposta ao aluno; nunca derruba o pagamento.
  Lead e AddPaymentInfo saem de `pagamentos.php`; Purchase, de `mcp_pos_pagamento` (inclusive pelo postback);
  Contact, de `contato.php`. Nome, e-mail e telefone vão em hash SHA-256; o CPF nunca vai.
- `api/medicao.php`: repasse dos eventos de página (PageView, ViewContent, InitiateCheckout) que o bloco de
  medição manda (`window.cvrjMedicao.servidor`), com teto de 120 por minuto no site e freio por IP (20 por
  minuto, 120 em 10 minutos).
- **Para ligar:** o token vem do Gerenciador de Eventos (conjunto de dados `2224500131617302` >
  Configurações > API de Conversões > Gerar token de acesso). No hPanel, em
  `public_html/matricula-cursos-presenciais/api/`, crie `config-meta.php` com
  `<?php return ['META_CAPI_TOKEN' => 'o token'];`. Para conferir, acrescente `'META_CAPI_TESTE' =>
  'o código da aba Testar eventos'` e tire depois. Sem o token, nada é enviado nem guardado.
- Mudou o texto do aviso sobre o que vai à Meta: suba juntos `MCP_META_REVISAO` (`api/lib/meta.php`),
  `REVISAO` (`site/consentimento/consentimento.js`) e `REVISAO` do bloco de medição de `site/index.html`, rode
  `scripts/consentimento.py` e os geradores e copie o bloco para `lib/site/analytics.ts` da Redação.
- Testes: `php scripts/testar_checkout.php` (funções), `scripts/testar_meta_integracao.php` (ponta a ponta,
  com banco local e uma Meta falsa) e `scripts/conferir_pixel.js` (navegador: o mesmo id no Pixel e no repasse).

### Políticas em português, inglês e espanhol

`scripts/gerar_politicas.py` gera 12 páginas a partir de `site/politicas.json` (o texto, com as
fontes no código anotadas); o português usa o cabeçalho e o rodapé da home, o inglês e o espanhol a
`moldura()` de `gerar_idiomas.py`, com hreflang recíproco e seletor de idioma para a mesma política.

| Política | Português | Inglês | Espanhol |
|---|---|---|---|
| Privacidade (LGPD) | `/privacidade/` | `/en/privacy/` | `/es/privacidad/` |
| Cookies | `/cookies/` | `/en/cookies/` | `/es/cookies/` |
| Termos de Uso | `/termos/` | `/en/terms/` | `/es/terminos/` |
| Cancelamento e reembolso | `/reembolso/` | `/en/refunds/` | `/es/reembolsos/` |

- Privacidade: controladora e canal do titular; cada tratamento com dados, finalidade e **base
  legal** (art. 7º); compartilhamento (ÚnicoPag, plataforma da escola, Hostinger, Resend, Vercel e
  Supabase, Google e Meta só com permissão, Spotform); transferência internacional (art. 33); guarda
  por critério (o código não tem rotina de exclusão automática, então não se prometeu prazo que não
  existe, salvo a guarda legal de registros de pagamento); direitos do art. 18 e prazo do art. 19.
- Reembolso: **7 dias de arrependimento** (CDC, art. 49) com devolução integral, as regras que já
  valiam (estorno sem horário compatível ou antes da confirmação da turma), como pedir (chat, com
  confirmação imediata por protocolo, ou e-mail) e quem vende (Decreto 7.962/2013). Checkout,
  página de matrícula e e-mails ao aluno citam os 7 dias; o checkout mostra CNPJ e endereço e
  avisa que pagar é aceitar os termos e as regras de reembolso.
- Termos: foro do domicílio do consumidor nas relações de consumo (CDC, art. 101, I).
- `/privacidade/` e `/termos/` eram da Redação: saíram de lá (`publicarPaginasJuridicas` e as
  pastas na lista do FTP) e entraram aqui (`.gitignore` atualizado).

### Doação em dinheiro fora do site

- Sem "Doe" no menu (home, equipe, Redação, inglês e espanhol) e sem "Fazer uma doação" na home
  (virou "Seja voluntário"); FAQ e chat com "Como ajudar" (voluntariado, Campanha do Agasalho,
  parcerias); assunto do chat "Campanha do Agasalho e parcerias".
- Campanha do Agasalho: só entrega de roupas na sede e voluntariado (saíram o checkout, a faixa
  "Doação online", o agradecimento com cursos gravados e o botão fixo de doar).
- Impacto das Cores (`site/projetocores/index.html`, antes só no servidor): convida para o
  voluntariado, com canonical, `og:image` absoluta, aviso de cookies e políticas no rodapé.
- Bio, 404, `llms.txt` e sitemaps sem doação. `/en/donate/` e `/es/donar/` deixam de ser geradas.
- Para a doação voltar: `DOACAO_NO_AR = True` em `gerar_idiomas.py` e `gerar_doe.py`, rodar os
  geradores, tirar as regras 503 de `site/doe/.htaccess`, `site/en/donate/.htaccess` e
  `site/es/donar/.htaccess` e rever a FAQ, a campanha e as políticas. **Feito nas fontes em 19/10/2026**
  (etapa site 2 do Ad Grants); falta apagar os três `.htaccess` no servidor ao publicar.
- As 5 matérias da Redação que chamavam para a página de doação (Chocó, Helicóptero, Ciclovia,
  Setembro Amarelo, "Recebemos") passam a chamar para o voluntariado, no padrão da revisão de 25/09
  (versões guardadas, `updated_at` intacto, `conteudo_corrigido_na_revisao`), depois do "Regerar".

### Ordem de geração

`consentimento.py` → `gerar_noticias_home.py` → `gerar_faq_home.py` → `chat_widget.py` → `gerar_matricula_presencial.py` →
`gerar_checkout.py` → `gerar_escola_presencial.py` → `gerar_bio.py` → `gerar_dia_das_criancas.py` → `gerar_404.py` → `gerar_idiomas.py` → `gerar_verificar.py` →
`gerar_doacao_indisponivel.py` → `gerar_doe.py` → `gerar_politicas.py` → `gerar_institucional.py` → `gerar_gestao.py` →
`gerar_voluntariado_cadastro.py` → `gerar_pedido_documentos.py` → `chat_widget.py`, e `gerar_ingles.py` depois de
`gerar_idiomas.py` (notícias e 404 em inglês). Os quatro antes do último `chat_widget.py` também copiam o bloco de
medição da home (as páginas institucionais, `/gestao/` e o cadastro de voluntários; o pedido de documentos não tem o
bloco): sem eles, essas páginas ficam com o aviso de cookies antigo (anotado em 02/11/2026).
`gerar_escola_presencial.py` (24/11/2026, página de venda do curso Lei Lucas) copia o bloco de medição da home e as tags do
chat, e lê `cursos.json`, `oferta.json` e `cupons.php`: entra depois do `gerar_matricula_presencial.py`.
Depois de publicar, `gerar_sitemaps.py` (confere tudo ao vivo).

### Pendências para a filial

- Nomear o encarregado quando houver (trocar o parágrafo "Canal de privacidade" em `politicas.json`).
- Se o limite de agente de pequeno porte deixar de valer (faturamento, tratamento de alto risco), o
  encarregado passa a ser obrigatório (Resolução CD/ANPD nº 18/2024).
- Confirmar com os fornecedores (Google, Meta, Resend, Vercel) as cláusulas-padrão da ANPD.
- Resposta automática em `contato@` ajudaria a confirmar na hora pedidos de reembolso feitos por
  e-mail (pelo chat, a confirmação já é imediata).

## Revisão de SEO e gargalos de alcance orgânico (23/09/2026)

Pedido do Matheus: rever todo o SEO e o que trava o alcance orgânico. Rastreio ao vivo, auditoria
on-page, Lighthouse no celular simulado, e duas frentes paralelas (Semrush; notícias, subdomínios e
escola). **Conclusão: o site estático está tecnicamente limpo; o alcance trava em autoridade, em
arquitetura de conteúdo e nas propriedades que não são deste repositório.**

### O que está bem (e não precisa de trabalho)

- Rastreio a partir da home (`scripts/rastrear_site.py`): zero link interno que redireciona, zero
  4xx/5xx, zero órfã, zero página fora do sitemap, profundidade máxima 3.
- On-page nas 19 páginas do sitemap (`scripts/auditar_seo.py`): títulos e descrições no tamanho,
  canonical, Open Graph, Twitter Card, JSON-LD, imagens com `alt` e dimensões, brotli. Única
  observação: título da Campanha do Agasalho com 62 caracteres (decisão registrada em 20/09).
- Links e recursos internos (`scripts/conferir_links.py`): 87 URLs, todas 200. JSON-LD
  (`scripts/validar_jsonld.py`): 0 erros (os avisos são as referências de propósito a `#organizacao`).
- Lighthouse: **SEO 100 em todas as páginas medidas**. Servidor em São Paulo (IP da Hostinger em
  AS47583), página inexistente responde 404 de verdade.

### Velocidade: o que foi corrigido e publicado

Lighthouse, celular simulado (a nota oscila de uma medição para outra; LCP e CLS são o que conta):

| Página | Antes | Depois | O que era |
| --- | --- | --- | --- |
| Home | 62 · LCP 4,2 s | 73–79 · LCP 2,2–2,4 s | o LCP no celular é o hero (fundo em CSS) e baixava com prioridade normal, enquanto a miniatura do "Impacto das Cores", lá embaixo, tinha `fetchpriority=high` sem lazy |
| `/doe/` | CLS 0,208 | CLS 0,002 | a Inter chegava depois da primeira pintura, o texto quebrava de outro jeito e empurrava o cartão de doação |
| Equipe | 72 · LCP 4,1 s | 75 · LCP 3,3–3,5 s | o celular baixava a foto de 1440 px (129 KB) no topo |
| `/en/` | 83 · LCP 1,9 s | 85 · LCP 1,3 s | Google Fonts bloqueando a renderização nas páginas em inglês e espanhol |

- **Reserva da Inter com as mesmas medidas** (`@font-face` "Inter Reserva" e "Inter Reserva
  Android" no primeiro `<style>` da home, copiado por todos os geradores; `equipe.html` e
  `campanha-agasalho.html` à mão). `size-adjust` e `ascent/descent-override` calculados com
  fontTools sobre o texto do próprio site, para Arial e gêmeas métricas (Arimo, Liberation) e para
  Roboto, regular e negrito. No navegador, com a Inter bloqueada, a altura das páginas ficou igual
  à da Inter carregada (0 a 30 px de diferença, contra 77 a 681 px sem a reserva). **Fonte nova ou
  pesos novos: recalcular** com `python3 scripts/calcular_reserva_fonte.py` (precisa de `fonttools`
  e `brotli`) e conferir no navegador antes de publicar.
- `scripts/aplicar_imagens_otimizadas.py` dava a prioridade alta a **toda** ocorrência da imagem
  principal; agora só à primeira, e as repetições levam lazy.
- Inglês e espanhol: imagem de compartilhamento `og-home.jpg` (1200x630) no lugar do logo de 520 px
  em WebP, que o LinkedIn não exibe e que ficava miúdo no WhatsApp.

O que sobra e é decisão, não defeito: **Pixel da Meta e Google Tag** respondem pela maior parte do
bloqueio da thread principal (≈ 900 ms na home, depois do `load`). Carregar só na primeira
interação tiraria esse custo, mas deixaria de contar quem abre e sai (visualizações da página de
destino dos anúncios). Mantido como está, como em 19/09.

### Gargalos que travam o alcance, por impacto

| # | Gargalo | Evidência | Onde se resolve |
| --- | --- | --- | --- |
| 1 | **Nenhuma página própria por curso** no domínio principal | Os 7 cursos dividem `/matricula-cursos-presenciais/`; as variações `?curso=` se canonicalizam para ela. Quem aparece em "curso de bombeiro civil rio de janeiro" ou "cuidador de idosos rio de janeiro" (escolas de bombeiro, Senac, UERJ, Fiocruz) tem uma URL por curso. O catálogo já tem, por curso, de 130 a 190 palavras e 5 perguntas (menos Lei Lucas, sem perguntas) | Este repositório: `/cursos/<slug>/` gerado de `cursos.json`, com `Course`, FAQ e botão para o checkout (plano de 19/09, item 2) |
| 2 | **A escola não tem SEO básico e é lenta** | `escola.cursoscruzvermelha.org`: sem `robots.txt`, sitemap, canonical, description, Open Graph e JSON-LD; o mesmo HTML em 4 hosts (dois `.onrender.com` e o apelido no domínio principal); títulos sem "Rio de Janeiro"; TTFB de 2 a 5 s estável (processamento, não cold start); `/login` e `/cadastro` indexáveis | App da escola (Render). O kit em `escola/` vale, com três ajustes: description por página (não fixa), `noindex` em `/login` e `/cadastro` em vez de bloquear no robots, e `Course` por curso |
| 3 | **Notícias lentas e com falhas no gerador** | LCP de 15 s (capas PNG de 1,3 a 2,6 MB, sem dimensões nem `srcset`); título da matéria ainda com a assinatura longa (`tituloDaAba()` só foi ligado às páginas fixas, não a `artigo-html.ts`); Markdown dentro de negrito sai cru (`lib/content-blocks.ts`); sem `author`, `publisher` sem `@id`, sem `BreadcrumbList`; data de publicação zerada ao republicar; cabeçalho e rodapé sem `/doe/` e sem a matrícula; índice, termos e privacidade sem `og:image`; alts "aaa" e nome de arquivo. E o banco ainda guarda os links antigos (`/cursos.html` em 8 corpos, `/doacao.html` em 5): republicar uma matéria antiga desfaz as correções feitas no servidor | Repositório da Redação (código e corpos no banco) |
| 4 | **Autoridade e entidade fora do site** | A página da filial no site nacional, no top 10 de "cruz vermelha", não linka `cruzvermelhariodejaneiro.org` e publica um e-mail que não entrega; Perfil da Empresa no Google não conferido; item no Wikidata vazio (Q141635343; ver o mapa institucional de 11/10/2026); ícones de LinkedIn e TikTok no rodapé apontam para as home pages genéricas das redes | Matheus e parceiros (pedido à nacional, Perfil da Empresa, Wikidata); rodapé: trocar pelos perfis certos ou tirar os ícones |
| 5 | **Cópias indexáveis e exposição** | `puncao-3312.vercel.app` e `puncao-five.vercel.app` com canonical para si mesmas, `pulcaovenosav0.vercel.app` com canonical errado; em `puncaovenosav1.` sete rotas com canonical da raiz (`alternates` no `app/layout.tsx`) e rotas internas (`/secretaria`, `/minha-inscricao`, `/validar/*`) indexáveis; `redacao.` indexável; **o Cérebro está público, sem login e indexável, em três endereços `.vercel.app`, expondo o radar editorial interno** | Painel da Vercel (redirecionar ou proteger os aliases; proteger o Cérebro) e `puncaovenosa-fullautomatic` (canonical por página, `noindex` nas rotas internas, `robots`/`sitemap`) |
| 6 | **Nada responde perguntas informacionais** | Plano de 20/09: símbolo, direito internacional humanitário, voluntariado e certificado (~2.400 buscas/mês, dificuldade baixa); mais explicações de curso ("o que é a Lei Lucas", "quem pode ser bombeiro civil"), cada uma linkando para a página do curso | Redação (pauta) + páginas por curso (item 1) |
| 7 | **Scripts de terceiros** | Pixel da Meta e Google Tag: ~900 ms de bloqueio na home | Decisão de negócio (ver acima) |

Menores, anotados pelo agente: `projetocores.` sem canonical e com `og:image` relativa (os CTAs vão
para `doar.`, que redireciona); `http://www` chega ao apex em dois saltos; `/noticias/index.html` e
afins respondem 200 (o canonical resolve); sem sitemap do Google News nem RSS; "Leia também" das
matérias congelado na publicação.

### Correções feitas nas páginas da Redação (direto no servidor)

- `/noticias/curso-de-primeiros-socorros-domine-com-poucas-aulas/`: a única matéria sobre os
  cursos mandava o leitor para a **home com `?curso=`** (duas vezes) e exibia **Markdown cru** em
  dois itens em negrito (`[Primeiros Socorros Lei Lucas…](https://…)`). Os cinco links viraram
  âncoras para `/matricula-cursos-presenciais/?curso=<slug>`. A causa está no gerador da Redação
  (ver os gargalos); uma nova publicação dessa matéria desfaz a correção até a fonte ser consertada.

### Dados que não vieram

- **Semrush**: a conta tem assinatura, mas **sem unidades de API** para o acesso por MCP (todas as
  chamadas voltaram `no_api_units`; o Traffic Overview nem está no plano). Sem posições, volumes
  ou backlinks novos. Unidades em https://www.semrush.com/mcp-access.
- **PageSpeed Insights** sem cota no dia (a API pública anônima), então sem dados de campo do
  Chrome (CrUX). As medições acima são do Lighthouse 12 rodado localmente, celular simulado.

## Leitura de tráfego e lacunas de medição (20/09/2026)

Não há conector de Google Analytics, Search Console ou Ads nesta sessão — só Gmail e Drive. A
leitura abaixo vem do rastro de e-mails do Search Console, da lista de consultas que o Matheus
colou (`docs/seo-consultas-2026-09.md`) e de testes feitos direto no site.

**A medição é nova, então quase não há histórico.** Pelos e-mails: a propriedade de domínio foi
verificada por volta de 14–15/09; em 17/09 o Google avisou que "as impressões começaram a ser
coletadas"; em 19/09 o Search Console foi associado à propriedade do Analytics "Cruz Vermelha Rio de
Janeiro" e `contato@` virou proprietário. Ou seja: falar de "últimas semanas" é falar de poucos dias
de dados confiáveis. A lista de consultas some ~66 cliques e ~370 impressões acumulados, o que dá
cerca de dois cliques por dia vindos da busca.

**Avisos de indexação recebidos** (sc-noreply@google.com): em 16/09, "Cópia sem página canônica
selecionada"; em 20/09, "Página alternativa com tag canônica adequada" e **"Não encontrado (404)"**,
com uma validação de correção concluída no mesmo dia. O primeiro e o segundo são esperados
(`www` → apex, `doacao.html` → `/doe/`). O 404 era real: foram encontrados e corrigidos em 20/09.

**404 que viraram 301** (`site/.htaccess`): `sos-venezuela.html` (a campanha que a página de links
antiga do Instagram apontava) → `/doe/`; `install.php` (o instalador que o antigo `/links/` servia)
→ `/bio/`; e as variações sem extensão que gente e robô tentam: `/cursos`, `/matricula`,
`/inscricao`, `/equipe`, `/campanha-agasalho`, `/doacao`, `/doar`, `/voluntario`, `/voluntariado`,
`/contato`.

**Lacunas de medição encontradas**, em ordem de importância:

| Onde | Situação | Por que importa |
| --- | --- | --- |
| `escola.cursoscruzvermelha.org` | **sem GA4** (só Meta Pixel) | é onde a matrícula termina; no Analytics a jornada some quando a pessoa sai do nosso site |
| `puncaovenosav1.` | sem GA4 | landing de curso invisível no Analytics |
| `/noticias/` e notícias individuais | **sem Meta Pixel** (GA4 ok) | não dá para remarketing de quem lê conteúdo |
| entre domínios | sem medição entre domínios configurada | mesmo pondo GA4 na escola, sem isso ela aparece como "referral" do próprio site e a origem real se perde |
| `projetocores.` | GA4 e Pixel ok | — |
| `/termos/`, `/privacidade/` | GA4 ok | — |

## Revisão de SEO de 20/09/2026

Rodada de `python3 scripts/auditar_seo.py` (páginas ao vivo) mais uma varredura de links e atalhos.

- **Sem problemas**: home, `/matricula-cursos-presenciais/`, `/doe/`, `equipe.html`. Títulos dentro de
  60 caracteres, descrições até 160, canonical, Open Graph, Twitter Card, JSON-LD e imagens com
  dimensões.
- **Atalhos consertados**: `/links/` e `/link/` respondiam 302 para `install.php` (404), o instalador
  do "CVB Links" que nunca foi usado; agora respondem **301 para `/bio/`**, e os subdomínios `links.`
  e `link.`, servidos dessas pastas, vão junto. `site/links/.htaccess` e `site/link/.htaccess`.
- **`robots.txt`**: passou a declarar `sitemap-index.xml` além do `sitemap.xml` da Redação (o índice
  já contém os dois). Atenção: quem publica a Redação também escreve esse arquivo; se ele voltar ao
  conteúdo antigo, é só republicar `site/robots.txt`.
- **Links internos**: as 38 URLs internas das páginas principais respondem 200 ou 301; nenhuma
  quebrada.
- **Redirecionamentos ativos**: `/doacao.html` → `/doe/`, `/cursos.html` →
  `/matricula-cursos-presenciais/`, `/escola` → plataforma da escola, `/doe` → `/doe/`, `/bio` →
  `/bio/`, `/links/` e `/link/` → `/bio/`, `doar.` → `/doe/`.
- **Fica em aberto, fora do nosso alcance**: `/noticias/`, `/termos/` e `/privacidade/` (Redação, na
  Vercel) estão sem `og:image` e sem `twitter:card`, e as notícias têm títulos longos; a escola
  (`escola.cursoscruzvermelha.org`, outra conta) está sem descrição, canonical, Open Graph e JSON-LD.
- **Título da Campanha do Agasalho** ficou em 62 caracteres: encurtar exigiria tirar "Campanha do
  Agasalho" (que é o termo buscado) ou abreviar o nome da filial, que a convenção não permite.

## Relatórios do Semrush: busca por IA e palavras-chave (20/09/2026)

Quatro relatórios de auditoria e visibilidade em IA, mais o construtor de estratégia de
palavras-chave. O que saiu de cada um:

### Dados estruturados (56 dos erros da auditoria)

Eram 7 erros repetidos nas 8 URLs da página de matrícula: `Course.url` e `Offer.url` apontavam
para `?curso=<slug>`, que se canonicaliza para a página sem parâmetro. O Semrush lia isso como
oferta sem URL própria. Agora apontam para as âncoras `#curso-<slug>`, que existem na página, e o
`ItemList` declara `numberOfItems`. Os links de navegação continuam usando `?curso=`, que
pré-seleciona o curso no formulário — isso é função, não SEO.

### Visibilidade em IA

Já somos citados em "cursos de primeiros socorros no RJ" e em "cruz vermelha no rio de janeiro".
Os prompts com **zero menção à marca** viraram FAQ (19 → 26 perguntas) e blocos do `llms.txt`:
duração dos cursos, presencial × online, MEC, comparação de preços, curso gratuito de cuidador de
idosos e que formação precisa quem trabalha com crianças.

Um erro em circulação: o Google AI responde "Primeiros Socorros Básicos (4h)". O básico tem **8
horas**; o de 4 horas é o Suporte Básico de Vida. O dado está certo no catálogo, na home e na
página de matrícula — a citação veio da `cursos.html` antiga, hoje 301, e vai envelhecer.

Regra que seguimos: os maiores volumes da lista (enfermagem, necropsia, cuidador infantil,
cartão do idoso) são de cursos que **não oferecemos**. Não se persegue esse volume; o `llms.txt`
diz explicitamente o que não temos, para a IA parar de errar a nosso respeito.

### Palavras-chave institucionais: não aparecemos em nada

O relatório de páginas traz 20 termos, **15.550 buscas/mês**, todos informacionais e quase todos
com AI Overview. `cruzvermelhariodejaneiro.org` **não aparece em nenhum**. Quem ranqueia falando
de nós é a nacional.

| Página proposta | Buscas/mês | Dificuldade |
|---|---|---|
| cruz vermelha (o termo da marca) | 12.900 | KD 52 — São Paulo é o #1 |
| o que é trabalho voluntário | 760 | KD 23 |
| direito internacional humanitário | 670 | KD 14–28 |
| símbolo da cruz vermelha | 490 | KD 16–35 |
| história da cruz vermelha | 280 | KD 28–32 |
| certificado de primeiros socorros | 250 | KD 19–27 |
| voluntária social / portal de voluntários | 200 | KD 36–45 |

O site é todo transacional (cursos, doação) e não responde nenhuma pergunta institucional.
Recorte recomendado: **símbolo, direito internacional humanitário, voluntariado e certificado** —
~2.400 buscas/mês, dificuldade baixa e autoridade legítima nossa. O termo "cruz vermelha" puro
fica de fora: é KD 52 e disputa interna do Movimento.

### O achado mais caro, e não é técnico

`cruzvermelha.org.br/pb/filiais/rio-de-janeiro/` está no **top 10 do Google para "cruz vermelha"**
(12.100 buscas/mês) e é a página mais visível que existe sobre a filial. Ela publica:

- um e-mail de contato que **não entrega mensagem nenhuma**;
- telefones antigos;
- **nenhum link** para `cruzvermelhariodejaneiro.org`.

Pedir à nacional que corrija o contato e inclua o link vale mais que qualquer página nova. A
Wikipédia, essa sim, já linka para a home — é por isso que aparecemos nas respostas de IA sobre a
sede e o endereço.

## Rodada de erros e advertências do Semrush (20/09/2026, noite)

Segunda passada na auditoria, depois que os 56 erros de dados estruturados e os 19 arquivos não
minificados zeraram.

### O que era nosso, e foi resolvido

- **`sitemap.xml` listava `cursos.html` e `doacao.html`**, que respondem 301. Esse arquivo é escrito
  pela **Redação**, por FTP, a cada publicação — corrigi na fonte
  (`lib/site/sitemap.ts` no repositório `redacao-cruzvermelhariodejaneiro`, branch
  `claude/blissful-newton-7jpef4`) e também no arquivo que já estava no servidor, para não esperar a
  próxima matéria. Enquanto aquele PR não for para produção, uma publicação da Redação desfaz a
  correção do servidor. `site/sitemap.xml` entrou no `.gitignore`: a fonte é lá, não aqui.
- **O `robots.txt` da Redação apagava o nosso `sitemap-index.xml`.** Ele é escrito por cima do que
  está no servidor e declarava só o `sitemap.xml`, então cada matéria publicada derrubava a linha do
  índice. Agora `gerarRobots()` declara os dois. Era a causa do "se ele voltar ao conteúdo antigo, é
  só republicar" anotado na seção anterior.
- **32 links internos passavam por 301.** Dois culpados: `/privacidade` sem barra no rodapé de dez
  páginas e `/doacao.html` em três respostas da FAQ. Corrigidos na fonte (a home, o
  `site/faq-home.json` e o `scripts/gerar_doe.py`).
- **`equipe.html` com pouco texto.** Passou de 164 para 666 palavras, com o que faltava e é nosso por
  direito: a relação da filial com o Movimento, os sete princípios fundamentais, o que cada
  coordenação responde, o Palácio da Cruz Vermelha e como entrar na equipe. Os textos das onze
  coordenações foram escritos a partir do nome de cada área — **valem uma revisão de quem conhece
  cada uma**.
- **UTM em link interno.** A campanha do agasalho e a home apontavam para
  `/doe/?utm_source=site&…`. O GA4 lê qualquer `utm_source` como campanha nova: abre outra sessão e
  apaga a origem real, então uma doação vinda do Google orgânico era registrada como "site". Os links
  internos passaram a usar `?de=<pagina>`, que o GA4 ignora; `doe.js` traduz isso para a nossa própria
  tabela, que continua sabendo de onde veio a doação. UTM agora é só para campanha externa.

### Dois scripts novos, para não repetir o erro

| Script | O que faz |
|---|---|
| `scripts/validar_jsonld.py` | Confere o JSON-LD contra o vocabulário oficial do Schema.org: propriedade inexistente, propriedade fora do domínio do tipo, tipo inexistente, `@id` solto. Foi o que achou o `courseMode` em `Course`. |
| `scripts/conferir_links.py` | Testa todo link e recurso interno ao vivo. **Redirecionamento conta como falha**: link interno deve apontar para o destino final. `--local` testa contra um servidor em 127.0.0.1:8767. |

### O que sobrou, e por quê

- **Da Redação** (repositório e deploy separados): 1 erro 4xx e 1 link interno quebrado, ambos o
  `COLE_AQUI_O_LINK_DO_FORMULARIO` publicado em `/noticias/7-de-setembro/`; 19 links externos
  quebrados; 10 títulos longos; e `/termos/` com pouco texto.
- **Correto como está**: os 7 checkouts aparecem como "bloqueados para rastreio" porque são
  `noindex` de propósito; `/sitemap-subdominios.xml` é "sitemap órfão" porque lista subdomínios, que
  nenhuma página do site linka.
- **Texto/HTML abaixo de 10% em `/bio/` e `equipe.html`**: metade do peso dessas páginas é o CSS
  embutido (30 KB), copiado em toda página. A saída real é um CSS externo, servido uma vez e
  guardado em cache — mudança de arquitetura que toca todos os geradores e não entrou nesta rodada.
  `/bio/` é uma página de links: encher de texto para cruzar um limiar seria escrever para o robô.

## Rastreabilidade e Links internos: de 93% e 89% para o limite (20/09/2026, tarde da noite)

A auditoria dá duas pontuações temáticas que não fecham sozinhas com a lista de problemas.
`scripts/rastrear_site.py` (novo) percorre o site ao vivo a partir da home, como um robô de busca,
e reporta o que essas pontuações medem — status, profundidade, links de entrada e de saída,
noindex, canonical, órfãs, âncoras e redirecionamentos.

**Armadilha do ambiente**: este contêiner sai por um proxy, e a primeira linha de cabeçalho é o
aperto de mão dele (`HTTP/1.1 200 Connection Established`). Ler esse bloco fazia todo 301 parecer
200 — o rastreador descarta o bloco do proxy. Quem escrever outra ferramenta que lê cabeçalho
precisa fazer o mesmo.

### O que o rastreio achou, e onde estava

| Achado | Onde nascia |
|---|---|
| 3 links internos que respondiam 301 (`/cursos.html`, `/doacao.html`, `/privacidade`) | lista fixa de links que a IA sugere, em `app/actions/ia.ts` na Redação, e matérias antigas |
| 1 erro 404 | `COLE_AQUI_O_LINK_DO_FORMULARIO`, lugar-comum publicado em `/noticias/7-de-setembro/` |
| 10 títulos acima de 60 | a assinatura ` — Cruz Vermelha Brasileira — Rio de Janeiro` tem 43 caracteres: qualquer manchete acima de 17 estourava |
| `/index.html` alcançável | `equipe.html`, `doacao.html` e `campanha-agasalho.html` linkavam `index.html#secao` em vez de `/#secao` |
| `/bio/` com um único link de entrada | só duas respostas da FAQ apontavam para lá |
| `/doe/?de=agasalho` como endereço próprio | o parâmetro de origem criava uma URL duplicada para rastrear |

### O que foi feito

- **Na Redação** (branch `claude/blissful-newton-7jpef4` daquele repositório): a lista de links da
  IA passou a apontar para `/doe/` e `/matricula-cursos-presenciais/`; `tituloDaAba()` limita o
  `<title>` a 60 caracteres cortando na última pausa, sem terminar em preposição e **sem a forma
  curta "Cruz Vermelha RJ"**, que a convenção de nome não permite em texto visível — quando a
  assinatura não cabe, fica só a manchete; e `atalho-noticias.ts` aceita `/privacidade` e
  `/privacidade/`, porque a home mudou para a forma com barra e o enxerto recusaria por uma barra.
- **Nas páginas já publicadas** (que o conserto na fonte só alcança na próxima publicação): as doze
  matérias, a privacidade e os termos foram corrigidas direto no servidor — só o conteúdo da tag
  `<title>` e três URLs mortas. O 404 do lugar-comum virou texto em negrito, sem link.
- **No site**: `index.html#secao` → `/#secao`; "Links oficiais" para `/bio/` no rodapé; e a origem
  da doação passou a vir do **referenciador interno** em vez de um parâmetro na URL — `doe.js` lê
  `document.referrer`, então nenhum endereço duplicado é criado e a tabela continua registrando de
  onde veio cada doação.

### Estado final do rastreio

Zero em: links internos que redirecionam, 4xx/5xx, páginas órfãs, páginas fora do sitemap, links
sem texto âncora, nofollow interno e profundidade maior que 3. O rastreio caiu de 42 para 35 URLs —
sete endereços duplicados deixaram de existir.

Sobram, e são corretos assim:

- **7 checkouts como "bloqueados para rastreio"**: são `noindex` de propósito. Página de pagamento
  não vai para o índice.
- **4 matérias com um único link de entrada**: são linkadas pelo índice de notícias, que é o normal
  de um site de notícias.
- **19 links externos quebrados**: testei as 32 URLs externas do site com agente de robô e de
  navegador. Só uma falha, e é o **nosso próprio Instagram devolvendo 429** — limite de requisições
  para robôs, não link quebrado. O Facebook responde 200 (a página existe). Dois links sociais do
  rodapé apontam para `linkedin.com` e `tiktok.com` na raiz: respondem 200, mas **são
  lugares-comuns** — ou apontam para os perfis da filial, ou os ícones saem.
- **Título de 62 caracteres na Campanha do Agasalho**: encurtar exigiria tirar "Campanha do
  Agasalho", que é o termo buscado, ou abreviar o nome da filial, que a convenção não permite.
- **Texto/HTML abaixo de 10% em `/bio/`, `equipe.html` e `/termos/`**: metade do peso dessas
  páginas é o CSS embutido (30 KB), repetido em cada uma das doze. A saída é um CSS externo, baixado
  uma vez e guardado em cache — vale para quem navega, não só para a métrica, e é mudança de
  arquitetura que toca todos os geradores e a home, que é a fonte do CSS. Não entrou nesta rodada.

## Referência da Wikipédia (20/09/2026)

O verbete **[Cruz Vermelha Brasileira - Rio de Janeiro](https://pt.wikipedia.org/wiki/Cruz_Vermelha_Brasileira_-_Rio_de_Janeiro)**
(pt.wikipedia.org) entrou no site como referência da filial, a pedido do Matheus:

- `sameAs` do JSON-LD `NGO` da home (`site/index.html`), ao lado do Instagram e do Facebook: é o
  sinal que liga a entidade do site ao verbete para o Google.
- Parágrafo na seção Institucional da home ("utilidade pública municipal, Lei 5.153/2010, e estadual,
  Lei 9.984/2023", fatos do verbete) com o link para o verbete.
- Link "Verbete na Wikipédia" no rodapé de todas as páginas (o rodapé da home é copiado pelos
  geradores; `equipe.html`, `doacao.html` e `campanha-agasalho.html` têm rodapé próprio e foram
  editadas à mão).
- Pergunta "O que é a Cruz Vermelha Brasileira Rio de Janeiro?" abrindo o grupo "Instituição, doações,
  sede e contato" da FAQ, com o link; `scripts/gerar_faq_home.py` passou a aceitar essa URL em
  `PERMITIDOS`.

Atualização de 11/10/2026: o item no Wikidata já existe (Q141635343, criado em 04/10/2026), mas está quase vazio; completar antes de pôr no `sameAs` (ver `docs/institucional/mapa-leis-principios-2026-10.md`, seção 3.4).

## Doação de brinquedos para o Dia das Crianças (`/dia-das-criancas/`, 05 e 06/10/2026)

Campanha de doação de brinquedos para as crianças da ação de Dia das Crianças da filial, em **13/10/2026**.
**A ação é fechada**, só para as crianças participantes; o que é público é a doação. Gerada por
`scripts/gerar_dia_das_criancas.py`, com o cabeçalho, o rodapé, o CSS, o GA4 (grupo de conteúdo
`campanhas`), o Pixel e o chat da home.

- **Histórico:** a primeira versão (05/10, à tarde) era um convite aberto para a praça, com horário, agenda
  (`.ics` e Google Agenda) e JSON-LD `Event`. No mesmo dia entraram a doação de brinquedos, o formulário e a
  medição completa, saiu o cadastro de voluntário (inscrições fechadas) e o horário passou para as 13h às
  16h. Em 06/10 o Matheus avisou que a ação é fechada: a página virou só a campanha de doação, sem horário
  nem local da ação, sem agenda (o `.ics` saiu do repositório e do servidor) e sem `Event` (o Google
  mostraria um evento aberto). O `AddType text/calendar .ics` do `.htaccess` ficou, sem uso.
- **O que a página diz:** o que doar (brinquedos novos ou em bom estado, limpos e com todas as peças), onde
  entregar (na sede, de segunda a sexta, das 10h às 17h, o horário de recebimento da Campanha do Agasalho)
  e para quem (as crianças da ação de 13/10, com os setores de Juventude, Primeiros Socorros e Educação e
  Saúde como contexto), com a nota "a ação é fechada; a doação é aberta a todos".
- **Formulário de doação maior ou específica:** nome, e-mail, telefone (opcional), empresa ou grupo
  (opcional) e o que quer doar. Vai para `api/contato.php` com o assunto `brinquedos` ("Doação de brinquedos
  (Dia das Crianças)"), o mesmo atendimento do chat: grava em `mcp_contatos`, aparece no painel da
  secretaria, manda o aviso à equipe e a confirmação com protocolo. A empresa entra no começo da mensagem.
  Os e-mails dizem que veio do formulário, não do chat (`mcp_contato_canal`). Sem campo novo no banco.
- **Card na home** ("Campanha de doação", o primeiro de "Campanhas ativas") e **cartão na bio** (o primeiro
  da lista; a foto fica em `/assets/otim/dia-criancas-cartao-700/420.webp`, de `CARTOES_BIO` em
  `otimizar_imagens.py`, com a chave `"pasta"` de `gerar_bio.py`, porque `site/bio/img/` vai para o Git).
- **Fotos:** cinco fotos de ações anteriores com crianças, com autorização de uso de imagem dos
  responsáveis (confirmada pelo Matheus em 05/10/2026). Ficam fora do Git, como o resto de `site/assets/`,
  e sem EXIF/GPS; as versões otimizadas saem de `scripts/otimizar_imagens.py` (a do topo também em AVIF).
- **No fim da página**, "Ajude a espalhar a campanha" (WhatsApp e copiar o link) e a chamada para as
  notícias. No celular, a foto vem logo depois do título e os quatro fatos viram uma lista.
- **Medição** (detalhe em `docs/rastreamento.md`): GA4 com `dia_criancas_click` (acao), `dia_criancas_secao`
  (cada seção vista uma vez), `share`, `form_start` e `generate_lead`; Pixel com `ViewContent`, `Contact`
  (o formulário) e `DiaCriancasClick`; API de Conversões com os mesmos ids (ViewContent pelo `medicao.php`,
  com a chave `conteudo` = `dia-das-criancas-2026`; Contact pelo `contato.php`). O `medicao.php` ainda
  aceita o Schedule dessa chave, mas a página não o manda mais. Tudo com o consentimento do aviso de
  cookies; o formulário funciona igual para quem recusa.
- **Contraste:** os textos de apoio usam `#5b6576` (5,9:1 no branco) no lugar do `--muted` da home
  (`#718096`, 4,0:1), e o verde do WhatsApp é `#0e7266` (5,8:1). O que o Lighthouse ainda aponta é o rodapé
  da home, igual em todas as páginas.
- **Testes:** `scripts/testar_meta_integracao.php` (repasse da página e formulário: assunto, Contact e os
  dois e-mails) e o teste no navegador (cliques, seções, formulário com e sem cookies).
- **Publicações:** 05/10 às 17h35 (primeira versão: fotos, página, `.ics`, `.htaccess`, home e bio), 05/10 às
  18h05 (`lib/email.php`, `medicao.php`, página, home e bio; o `lib/email.php` do ar já tinha o certificado
  de amostra da `main`, e a branch foi rebaseada sobre a `main` antes) e sitemaps às 18h07. A campanha de
  doação foi publicada em **06/10 às 11h40** (`scripts/publicacao-dia-das-criancas-doacao.txt`): página, home
  e bio na versão do PR #64 (`a888bdc`), **sem** o PR #63 (transparência no menu, na home e no rodapé, de
  outra sessão, que ainda não estava no ar), o `.ics` apagado do servidor (404) e os sitemaps regerados com o
  gerador da mesma versão, para não adiantar `/transparencia/` e `/canais-oficiais/` (entram quando o PR #63
  for publicado, pela lista dele). Conferido: os arquivos no ar iguais aos do PR #64, a página sem convite,
  horário, agenda ou `Event`, sem erro de JavaScript e sem medição antes do aceite dos cookies.
- **Observação:** o `chat.js` no ar ainda é o anterior; a `main` tem uma versão nova (sem algumas perguntas
  das fichas dos cursos), e a página de matrícula publicada já aponta para ela pelo `?v=`. Nada quebra.
- **Depois da ação (a partir de 14/10):** tirar o card da home, o cartão da bio e a página do sitemap (ou
  trocá-la por um "como foi", com fotos do dia autorizadas).

## Slider de campanhas da home (02/10/2026)

O topo da home é um slider (`#campaignSlider`): troca sozinho a cada 6 s, e a altura dele é a do banner
visível. Regras:

- **Todo banner em 1920x901.** Um banner com outra proporção muda a altura a cada troca automática, e a
  página inteira pula (CLS). O CSS (`aspect-ratio: 1920 / 901` com `object-fit: cover`) segura a altura
  mesmo assim, mas cortaria as bordas da arte: ajuste a arte antes.
- **Só o primeiro slide entra na carga da página:** preload no `<head>` com `fetchpriority="high"` (no
  computador ele é o maior elemento da página, o LCP). Os outros têm `loading="lazy"`. 1,5 s antes da
  troca, o script baixa a imagem do próximo slide, mas só com a página carregada, a aba visível, o slider
  na tela e sem a economia de dados ligada: quem rolou para baixo ou saiu não paga por ela.
- **O CSS do slider fica no segundo `<style>` da home.** O primeiro é copiado pelos geradores para todas as
  páginas, e só a home tem o slider.
- Pontos e setas ficam sobre um fundo escuro translúcido, porque os brancos puros sumiam num banner de
  fundo claro.

**Banner da Força-Tarefa Humanitária – Ações El Niño** (primeiro slide desde 02/10/2026). Só
informativo, sem link, a pedido do Matheus: o slide leva a classe `sem-link` (cursor normal, sem a mão de
link do slider), e o `alt` traz o texto da arte.

- A arte veio em 1916x821 (`site/assets/forca-tarefa-el-nino-arte.webp`, no servidor).
  `forca-tarefa-el-nino-banner.png` é a mesma arte com 1920 de largura e 78 linhas brancas a mais na
  faixa branca de baixo: 42 acima e 36 abaixo da linha do rodapé, que continua centralizada. Nada da arte
  foi cortado.
- `scripts/otimizar_imagens.py` gera 640, 960, 1200, 1440 e 1920 px em AVIF (qualidade 60) e em WebP
  (78): de 23 a 95 KB em AVIF e de 32 a 122 KB em WebP. O `<picture>` serve o AVIF a quem aceita, e o
  preload é `type="image/avif"` (quem não aceita ignora o preload e pega o WebP do próprio `<img>`).
- Lighthouse, mediana de 3, servidor local com as fotos do ar, home de antes e de depois:

  | | Nota | LCP | CLS | Página |
  | --- | --- | --- | --- | --- |
  | Celular, antes → depois | 81 → 88 | 3,31 → 3,00 s | 0,001 → 0,001 | 493 → 420 KB |
  | Computador, antes → depois | 98 → 98 | 1,10 → 1,03 s | 0 → 0 | 717 → 568 KB |

  O banner baixado na carga caiu de 115 para 39 KB no celular e de 218 para 66 KB no computador.
- **Trocar o primeiro slide:** arte em 1920x901 em `site/assets/`, entrada em `FOTOS` (e em `AVIF`) de
  `scripts/otimizar_imagens.py`, rodar o script e, na home, o `<picture>` do slide e o preload do `<head>`
  com os mesmos `srcset` e `sizes` (se diferirem, o navegador baixa duas vezes). O slide que sai da frente
  passa a ter `loading="lazy"` no lugar de `fetchpriority="high"`.
- Publicação: `scripts/publicacao-banner-el-nino.txt` (as imagens antes da página que as pede).
- **No ar desde 02/10/2026, 17h51 (Brasília)**, depois de copiar a home do ar (igual à última publicação).
  O LiteSpeed da Hostinger mandava `.avif` como `text/plain`: o `.htaccess` da raiz ganhou
  `AddType image/avif .avif` (publicado com cópia do anterior; home, páginas, redirecionamentos, 404 e
  HSTS conferidos logo depois). Conferido no ar: AVIF escolhido na largura certa, só o primeiro slide na
  carga, próximo slide pronto na troca, alturas iguais, CLS ≤ 0,0002, sem erro de JS, e
  `conferir_pixel.js` nos 12 cenários.

## FAQ da home (19/09/2026, à noite)

A FAQ da home tinha cinco respostas de uma frase. Agora é uma seção de conteúdo pensada para busca
orgânica: **20 perguntas em 4 grupos** (Cursos e matrícula; Primeiros socorros, Lei Lucas e formação
profissional; Voluntariado; Instituição, doações, sede e contato), cada resposta com 60 a 110 palavras, o nome
completo da filial, fatos tirados do repositório (`cursos.json`, página de matrícula, doação, Campanha
do Agasalho, bio) e links para páginas do próprio domínio. As perguntas saíram das consultas do Search
Console (`docs/seo-consultas-2026-09.md`): "cursos gratuitos", hospital/emergência, endereço e
horário, telefone/WhatsApp, cursos técnicos/enfermagem (não há), Nova Iguaçu/Cabo Frio, Lei Lucas,
bombeiro civil, cuidador de idosos, BLS.

- **Fonte**: `site/faq-home.json` (`titulo`, `subtitulo`, `grupos[].perguntas[]` com `pergunta`,
  `resposta` e `links[{texto,url}]`). Para mudar uma resposta, edite o JSON, rode
  `python3 scripts/gerar_faq_home.py` (reescreve o trecho entre `<!-- faq:inicio -->` e
  `<!-- faq:fim -->` de `site/index.html` e o bloco `FAQPage`, `<script id="faq-ld">`) e publique
  `site/index.html`.
- **Regras do gerador**: recusa "Cruz Vermelha Brasileira" sem "Rio de Janeiro"; só aceita links
  internos, da escola ou do formulário do voluntariado; o texto do link precisa estar literalmente na
  resposta; avisa se a resposta sai de 40 a 120 palavras. A primeira pergunta abre por padrão. Os
  links "chat do site" apontam para `/#chat`, que abre o chat em qualquer página.
- **O que a FAQ afirma e convém a filial confirmar** (o que não tinha fonte ficou de fora ou foi
  suavizado): a homologação do Bombeiro Civil é paga à parte, valor a consultar; a chave PIX do CNPJ
  **foi desativada em 20/09/2026** e saiu da Campanha do Agasalho (caixa "Pix CNPJ", cartão "Pix
  direto", faixa de informações e o script que copiava a chave); quem quer doar por PIX passa por
  `/doe/`, que gera o código na hora, e o CNPJ segue no site só como identificação da filial; o horário "segunda a sexta, 10h às 17h" é o da entrega de donativos da campanha,
  não um horário geral da sede; não afirmamos que a formação de voluntários é gratuita, só que
  voluntariado e cursos são caminhos separados; a resposta sobre emergências não diz se a filial tem
  ou não hospital, só que este site não agenda consultas e que emergência é 192/193; o resumo da Lei
  Lucas (Lei 13.722/2018) é conhecimento geral, não do repositório. Se a filial quiser afirmar mais
  (curso gratuito, boleto, atendimento de saúde), basta editar o JSON e gerar de novo.

## Página de links da bio do Instagram (`/bio/`, 19/09/2026)

A bio do Instagram apontava para `smartpa.ge/rWPY`, uma página de links fora do domínio. Agora
ela mora em **https://cruzvermelhariodejaneiro.org/bio/**, gerada por `scripts/gerar_bio.py` no
padrão da home (cabeçalho, rodapé, CSS, GA4, Meta Pixel e chat), para o tráfego do Instagram entrar
no domínio e ser medido.

- **Conteúdo**: avatar e chamada da página original ("Maior rede de ajuda humanitária do 🌎 / Doe
  e nos ajude a salvar vidas!") e, por decisão do Matheus, **só três destinos, com os links
  exatamente como estavam**: cursos na plataforma da escola
  (`https://escola.cruzvermelhariodejaneiro.org`), formulário do voluntariado
  (`https://form.spotform.com.br/voluntariocruzvermelharj`) e o WhatsApp do voluntariado
  (`api.whatsapp.com/send?phone=+5521970360264…`, número do voluntariado, não o da secretaria).
  Saíram: desfile de 7 de Setembro (evento passado), SOS Venezuela (campanha encerrada; o link
  original apontava para `/sos-venezuela.html`, que não existe), e-mail do RFL, endereço e bloco do
  Instagram. Os blocos ficam na lista `BLOCOS` do gerador; para mudar, edite e gere de novo.
- **Imagens** em `site/bio/img/` (versionadas): avatar 256/512, cartões de cursos e voluntário em
  700 e 420 px (WebP das artes originais) e `og-bio.jpg` 1200x630 para compartilhamento.
- **SEO**: título e descrição próprios, canonical `/bio/`, `index, follow`, Open Graph, JSON-LD
  (`WebPage` ligada à `WebSite` e à `Organization` da home, `BreadcrumbList`), entrada no
  `sitemap-paginas.xml`.
- **Revisão de 19/09 à noite**: título "Cruz Vermelha Brasileira Rio de Janeiro | Links oficiais",
  descrição com 145 caracteres e nome completo em todo o texto; seta dos botões como ícone SVG,
  `alt=""` nas artes dos cartões (o texto do link já descreve), cinza dos textos secundários com
  contraste AA, preload do avatar com `imagesrcset`; nesta página o `gtag.js` carrega imediato (para
  não perder o clique de quem entra e sai em segundos) e o Pixel continua depois do `load`.
- **Rastreio**: cada clique dispara GA4 `bio_click` (`link_id`, `link_url` com host e caminho até 100
  caracteres, `link_text`) e Meta
  `BioClick`. Endereço para colar na bio:
  `https://cruzvermelhariodejaneiro.org/bio/?utm_source=ig&utm_medium=social&utm_content=link_in_bio`.
- **Aviso**: `/links/` e `links.cruzvermelhariodejaneiro.org` apontam para a pasta
  `public_html/links/`, um projeto "CVB Links" em PHP que nunca foi instalado (responde com o
  instalador). Não foi tocado; se quiser, `/links/` pode virar um redirecionamento para `/bio/`.

## Revisão de SEO (19/09/2026)

Relatório completo em `docs/seo-revisao-2026-09.md` (antes/depois, pendências por projeto,
Search Console, Perfil da Empresa no Google, conteúdo). Resumo do que mudou aqui:

- **Imagens**: `scripts/otimizar_imagens.py` gera versões WebP em larguras fixas e as imagens de
  compartilhamento (1200x630) em `site/assets/otim/`; `scripts/aplicar_imagens_otimizadas.py`
  reescreve as tags `<img>` das páginas à mão com `srcset`, `sizes` (medidos ao vivo), `width`/`height`,
  `loading="lazy"` fora da primeira dobra e `fetchpriority="high"` na principal. Home: 11,7 MB → 2,5 MB.
  Os originais continuam no servidor; `site/assets/otim/` precisa ser publicada junto.
- **Cabeçalho das páginas**: canonical, Open Graph, Twitter Card, títulos até 60 e descrições até
  160 caracteres, JSON-LD (`WebSite`, `WebPage`, `BreadcrumbList`, `DonateAction`) e H1 limpo na matrícula.
- **`site/.htaccess` (raiz do public_html)**: `www` → apex em 301 e `ErrorDocument 404 /404.html`
  (`scripts/gerar_404.py` gera a página com o cabeçalho e o rodapé da home).
- **`scripts/auditar_seo.py`**: auditoria on-page de qualquer lista de URLs ao vivo.
- **Velocidade** (Lighthouse celular: home 50→68, matrícula 39→81, doação 55→79, equipe 54→75,
  agasalho 59→78): GA4 e Pixel carregam depois do `load` (filas preservam os eventos), Font Awesome
  substituído por SVG inline (`scripts/icones.py` + `scripts/icones.json`; os geradores chamam
  `icones.converter()` e as páginas à mão passam por `python3 scripts/icones.py site/index.html
  site/equipe.html`), Google Fonts sem bloquear, QR code com `defer`, preload da imagem principal,
  cache de 30 dias em `assets/otim/` e `matricula-cursos-presenciais/img/`. Ícone novo: acrescentar
  o desenho em `scripts/icones.json` (viewBox e path do SVG) e usar `<i class="fa-solid fa-nome"></i>`.

## Rastreamento (19/09/2026)

Verificado ao vivo e documentado em `docs/rastreamento.md`: cobertura de GA4 e Pixel por página,
funil da matrícula com eventos padrão de comércio (`view_item`, `select_item`, `begin_checkout`,
`generate_lead`, `add_payment_info`, `purchase` com `transaction_id`; no Meta `ViewContent`,
`InitiateCheckout`, `Lead`, `AddPaymentInfo`, `Purchase` com `eventID`), Pixel acrescentado na
doação, no agasalho e na 404, linker do GA4 para o domínio da escola, e a lista do que depende da
escola, da Vercel e da Redação. O segundo ID do GA4 (`G-Z5NWV4RBTT`) vem da configuração da Google
tag, não do código.

## Revisão das palavras-chave do Desengasgo e da busca (06/12/2026) — publicado

Pedido do Matheus, depois da vitrine de downloads em `/desengasgo/`. Lido no Search Console (30 dias) e no
planejador de palavras-chave. O que mudou neste repositório:

- **`<title>` da matrícula**: de "Cursos presenciais | …" para "Curso de primeiros socorros no Rio | Cruz Vermelha
  Brasileira Rio de Janeiro". A página está na posição 6 para "curso de primeiros socorros" e "curso de primeiros
  socorros rj" e o título antigo não tinha essas palavras. Fica com 75 caracteres, acima dos 60 da convenção: o que a
  busca corta é o nome da filial. Troca a regra 1.1 da construção de 09/10 ("o `<title>` fica como está no ar");
  `scripts/testar_checkout.php` acompanha. Os títulos por curso e o `og:title` não mudam.
- **Guia `/rcp-e-manobra-de-heimlich/`**: a seção do engasgo ganha um parágrafo para quem tem bar, restaurante ou
  lanchonete, com link para `/desengasgo/#cartaz` (o cartaz de parede em A4 e A3) e para a matéria da Lei 15.556.

Do lado do Palácio (PR 443 de lá): `/desengasgo/` ganha título e descrição com "cartaz de desengasgo", "baixar",
"imprimir" e "PDF", e uma seção que liga o guia e as matérias do assunto. No Google Ads, os dois anúncios do grupo
"Cartaz de desengasgo" passaram a apontar para `/desengasgo/#cartaz` (antes, `/engasgo/`, que redireciona para o guia
e troca a marcação do anúncio pela do cartaz impresso).

Medido e não mexido: o guia de RCP mira "manobra de heimlich" (33 mil buscas por mês) e teve 1 aparição em 30 dias;
está indexado desde o fim de novembro, e o Google ainda só registra o sitemap como origem. As matérias de DEA, SBV,
desmaio e choque aparecem entre as posições 8 e 14 e quase não recebem clique.

Publicado em 06/12/2026, com o OK do Matheus: os dois arquivos de `scripts/publicacao-busca-matricula-e-guia.txt`,
cache limpo e `conferir_publicacao.sh` "Tudo certo.".
Conferido: `testar_checkout.php` (907, 0 falhas), `validar_jsonld.py` (0 erros). `conferir_links.py --local` acusa os
links para `/desengasgo/` e `/noticias/`, que são pastas do Palácio e não existem neste repositório.

## Foto do cartaz no comprovante da Campanha do Desengasgo (14/12/2026) — NÃO publicado

Pedido do Matheus: no comprovante de participação (`/desengasgo/p/<código>`), pedir ao dono do estabelecimento uma
foto de onde colou o cartaz, para divulgar a casa como participante e incentivar outros. O envio, a conferência pela
equipe e a galeria "O cartaz na parede de quem participa" são do Palácio Virtual (ARQUITETURA §7.41 de lá,
"A foto do cartaz no lugar"). Neste repositório:

- **Política de Privacidade** (`site/politicas.json`, pt, en e es; revisão 14/12/2026): no bloco "Cadastro de
  estabelecimento e mapa", o que fica da foto (o arquivo sem os dados da câmera, o texto da autorização, a data e o
  IP), que a equipe confere antes de publicar e apaga a que não é publicada, onde a foto aparece (página da campanha,
  com nome, bairro e cidade, sem o endereço, e canais oficiais da filial), que a autorização é própria e não depende
  da do mapa, como retirar, a base legal (consentimento) e a guarda.
- **Lista**: `scripts/publicacao-foto-do-cartaz.txt` (as três páginas de privacidade). Publicar só depois que o envio
  da foto estiver no ar no Palácio; se o dia for outro, acertar a data no texto.

Conferido: `gerar_politicas.py` e `chat_widget.py` (só as três páginas mudaram), `validar_jsonld.py` (0 erro).

## Pontos de atenção encontrados

- **Checkout, pendências para fechar**: (1) aviso de inscrição paga à secretaria **desligado**
  (`EMAIL_SECRETARIA` vazio, decisão de 18/09). ~~A caixa `contato@` não existe~~: resolvido, o MX
  é o do Google Workspace (`smtp.google.com`, conferido em 19/10/2026) e a seção de 20/09 deste README
  registra a caixa ativa; falta só decidir preencher `EMAIL_SECRETARIA` e testar. Enquanto vazio, a secretaria acompanha pela
  tabela `mcp_inscricoes` (status `pago`) ou pelo painel da Unicopag; (2) acesso à escola (versão A)
  depende da API da escola (`ESCOLA_API_URL`), que ainda não existe; (3) as transações de teste
  (R$ 1 e R$ 99, "Teste Integracao", não pagas) aparecem no painel da Unicopag até expirarem.
  Resend configurado em 18/09 com remetente `matricula@info.cruzvermelhariodejaneiro.org`.
- ~~Menu mobile sem links na home e em `equipe.html`~~: corrigido em 18/09/2026 (regra
  `.main-header .header-collapse .nav-links { display: flex !important; }` dentro do
  `@media (max-width: 920px)` das duas páginas; a matrícula herda pelo CSS copiado da home).
- **Subdomínios (visto ao montar o sitemap, 19/09)**: em `puncaovenosav1.` as páginas
  `/inscricao`, `/politica-de-privacidade` e `/politica-de-reembolso` declaram o canonical da raiz
  (o Google as trata como cópias da home; ficaram fora do sitemap). Corrigir no projeto
  `puncaovenosa-fullautomatic` com canonical por página. `redacao.` é ferramenta interna e está
  indexável (sem `noindex`): acrescentar `noindex` ou `robots.txt` no projeto da Redação. `doar.`
  não declara canonical.
- ~~`links.cruzvermelhariodejaneiro.org` redireciona para `install.php`~~: resolvido, em 19/10/2026 responde 301
  para `/bio/`.
- ~~Ícones de LinkedIn e TikTok genéricos no rodapé da home~~: resolvidos, não há mais nenhum (só os links de
  compartilhamento das matérias, que são legítimos).
- `cursos.html` saiu do ar em 18/09/2026 (301 para a matrícula), mas o `sitemap.xml` da Redação
  ainda a lista entre as páginas fixas: retirar da lista no projeto da Redação, para o sitemap
  parar de apontar para um redirecionamento.
- ~~`www` sem redirecionar para o apex~~: resolvido, `www` responde 301 para o apex (conferido em 19/10/2026).
- DMARC em `p=none` (19/10/2026). Depois de conferir os relatórios, evoluir para `quarantine`.
- `scripts/conferir_links.py` tem pontos cegos (L13): só lê os HTML do repositório (não vê `/noticias/`, `/acervo/`, `/transparencia/`, `/canais-oficiais/`), ignora links externos, resolve `projetocores` contra o domínio principal e acusa a string JS de `gestao` (falso positivo).

## Estrutura do repositório

```
site/                                   páginas estáticas mantidas à mão (espelho do public_html; .htaccess e 404.html incluídos)
  assets/otim/                          imagens otimizadas geradas (fora do Git, como o resto de assets/; publicar junto)
  matricula-cursos-presenciais/         página gerada (index.html), cursos.json e img/*.webp
  dia-das-criancas/                     página gerada da campanha de doação de brinquedos para o Dia das Crianças (index.html)
  sitemap-index.xml                     índice de sitemaps (o endereço a enviar no Search Console)
  sitemap-paginas.xml                   páginas fixas com data real e imagens (gerado)
  sitemap-subdominios.xml               landing pages doar., projetocores. e puncaovenosav1. (gerado)
  sitemap-escola.xml                    cópia do sitemap da escola (outro domínio; enviar à parte)
escola/                                 kit de SEO para o app da escola (robots, sitemap, canonical, JSON-LD)
docs/briefing-matricula-cursos-presenciais.md   definição do produto (fonte da verdade)
docs/plano-matricula-express.md         plano de implementação do backend (checkout, secretaria)
scripts/sincronizar_catalogo.py         cursos.json a partir do catálogo público da escola
scripts/gerar_imagens_matricula.py      fotos dos cursos (img/*.webp, 4:3) a partir das imagens da escola
scripts/gerar_matricula_presencial.py   gera a página a partir de cursos.json e da home
scripts/gerar_checkout.py               gera checkout/, pendente/ e parabens/ (mesmo cabeçalho e rodapé)
scripts/testar_checkout.php             testes das funções puras do backend (php scripts/testar_checkout.php)
site/matricula-cursos-presenciais/api/  backend PHP do checkout: endpoints, lib.php (bootstrap) e lib/ (módulos)
site/matricula-cursos-presenciais/static/  checkout.css e checkout.js das três telas do checkout
scripts/gerar_sitemap_escola.py         regenera os sitemaps da escola a partir do catálogo público
scripts/gerar_sitemaps.py               gera sitemap-index, -paginas, -noticias e -subdominios conferindo tudo ao vivo
scripts/auditar_seo.py                  auditoria de SEO on-page das páginas ao vivo
scripts/otimizar_imagens.py             versões WebP e imagens de compartilhamento em site/assets/otim/
scripts/aplicar_imagens_otimizadas.py   reescreve as <img> das páginas à mão com srcset, sizes, dimensões e lazy
scripts/calcular_reserva_fonte.py      medidas da "Inter Reserva" (fonte do aparelho do tamanho da Inter, sem CLS)
scripts/gerar_404.py                    gera site/404.html com o cabeçalho e o rodapé da home
scripts/gerar_dia_das_criancas.py       gera site/dia-das-criancas/ (campanha de doação de brinquedos) com o cabeçalho e o rodapé da home
scripts/gerar_verificar.py              gera site/verificar/ (verificação de documentos, escondida: noindex, nada de terceiros)
site/verificar/                         página de verificação e 404 próprio (gerados) e .htaccess (X-Robots-Tag da pasta)
scripts/icones.py + icones.json         ícones em SVG inline no lugar do Font Awesome (sprite por página)
docs/rastreamento.md                    cobertura de GA4 e Pixel por página e eventos do funil da matrícula
docs/seo-revisao-2026-09.md             relatório da revisão de SEO e velocidade (antes/depois e pendências por projeto)
scripts/publicar_hostinger.sh           envia arquivos de site/ para a Hostinger (TUS); --copiar-do-ar guarda o que está no ar, --apagar desfaz os novos
scripts/publicacao-comunicacao.txt      os 41 arquivos da publicação dos lembretes e comunicados, na ordem de envio
scripts/publicacao-dia-das-criancas.txt os arquivos da página do Dia das Crianças (fotos, .htaccess, página, .ics, home), na ordem de envio
scripts/conferir_publicacao.sh          confere uma publicação no ar (estáticos, API, bloqueios, localização do ponto)
scripts/desfazer_publicacao.sh          desfaz uma publicação: volta à versão do commit anterior (Git), na ordem inversa
```

## Verificação do domínio na Meta (18/10/2026)

- `site/index.html`: meta `facebook-domain-verification` (`do9q0dflq8ccbbgi7alfkxf0tyoex9`) no `<head>`, logo depois do
  viewport, para o Gerenciador de Negócios da Meta verificar `cruzvermelhariodejaneiro.org` (identificação
  2284862222364226). Não tirar: a Meta confere de tempos em tempos e o domínio volta a "Not Verified".
- Publicado: cópia do ar idêntica ao HEAD antes, envio por TUS, cache limpo, conferência por HTTP e HTTPS (a meta
  aparece dentro do `<head>`; o ar é idêntico ao local). Credencial TUS apagada.

### Publicado em 19/10/2026 (segunda recusa do Ad Grants)

- Publicação por TUS na Hostinger, na ordem do cabeçalho de `scripts/publicacao-ad-grants-2.txt`: 95 arquivos de `site/` mais
  `assets/otim/hero-turma-cbfi-640.webp` (fora do Git). Cópia do ar antes em `/tmp/no-ar-ad-grants-2` (90 arquivos; 5 eram novos:
  `es/.htaccess`, `es/404.html`, `faq-idiomas.json`, `institucional.json`, `politicas.json`).
- Removidos do servidor (204): `doe/.htaccess`, `en/donate/.htaccess`, `es/donar/.htaccess` (a doação voltou) e a notícia em inglês
  sobre micropigmentação. Cache limpo (`hosting_cache_clear-website`).
- Conferido por HTTP: os 93 arquivos publicáveis idênticos ao Git; `/doe/`, `/en/donate/` e `/es/donar/` em 200; home sem "Plataforma".
  `gerar_sitemaps.py` lido do ar e os 4 sitemaps publicados e conferidos. A matéria em português sobre micropigmentação segue no
  `sitemap-noticias.xml` porque vem da Redação (decisão pendente: tirar do ar ou do sitemap pelo plano de conteúdo).
- Pendente fora do código: deploy da Redação (menu novo nas notícias, transparência e canais), correções de conteúdo das matérias
  (`plano.sql`), prestação de contas no portal, CNPJ "Inapta", domínio no nome da filial e reenvio do pedido no Google for Nonprofits.
- Para desfazer: roteiro no cabeçalho de `scripts/publicacao-ad-grants-2.txt`.

### Publicado em 24/10/2026 (tudo o que estava pendente na `main`)

- Inventário de todos os arquivos de `site/` contra o servidor (API de arquivos): 167 iguais, 74 diferentes, nenhum faltando.
  Os 74 eram a `main` mais nova: 23 estavam no ar numa versão antiga da própria `main`, 35 só diferiam em espaços e quebras de
  linha, e 16 tinham conteúdo antigo (revisão de SEO de 22/10, Pixel sem o `revoke`, e `cursos.html`/`doar/` com o GA4 carregado
  sem consentimento). Nenhum PHP, JS ou CSS estava diferente.
- Publicados 72 por TUS, depois cache limpo. Os dois `.htaccess` (raiz e `/en/`) ficaram de fora: só diferiam em espaços, e um
  `.htaccess` errado derruba o site. Cópia de todo o ar antes, fora do Git.
- Conferido: 72/72 no servidor iguais à `main`; páginas principais em 200 (`cursos.html`, `doacao.html` e `doar/` em 301, como
  antes); `conferir_ad_grants.py --url`, `conferir_pixel.js` e `conferir_ga4_conversoes.js` no ar sem falhas. Credencial TUS apagada.
- Não publicado: regerar as páginas em inglês ainda acrescenta o link "How we produce our content" ao rodapé de 43 páginas (já
  era assim na `main`); isso pede regerar e publicar à parte.

### Publicado em 21/10/2026 (turma nova na matrícula)

- Banner do computador (`aula-turma-salao`, 480/960/1200), banner do celular e galeria (`aula-turma-vertical`, 480/591) e
  `og-matricula-turma.jpg`, gerados das fotos da turma de 21/10 (WhatsApp, 1200×1600; ficam fora do Git). Paisagem e imagem de
  compartilhamento são faixas da foto `14.35.58`; o retrato é a coluna da esquerda da mesma foto (instrutor, manequim e bolsa).
- O `index.html` enviado é a cópia do ar + só as trocas de imagem (o patch de `b4ad945..a265752`), não o arquivo do Git: o
  `main` ainda tem 14 linhas da matrícula não publicadas. Cópia do ar antes tirada com `--copiar-do-ar` (as 6 imagens eram novas).
- Envio por TUS, cache limpo (`hosting_cache_clear-website`), `scripts/conferir_publicacao.sh` tudo certo (os 7 arquivos idênticos
  ao enviado; API e bloqueios como esperado) e página conferida no Chromium a 1366 px e 390 px: banner certo em cada largura,
  galeria com a foto nova, nenhum recurso com erro. Credencial TUS apagada.
- Para desfazer: republicar a cópia do ar do `index.html` (ou a versão de `b4ad945` com as 14 linhas pendentes, se já for a hora)
  e apagar as 6 imagens com `publicar_hostinger.sh --apagar`.

### Publicado em 21/10/2026 (doação, bio e história em inglês)

- `site/doe/index.html`, `site/bio/index.html` e `site/en/history/index.html` do branch `claude/magical-einstein-kz4v7i`
  (commit `d40798f`), por TUS, com cópia do ar antes. `/doe/` estava atrás do Git: ainda prometia "Acesso futuro a cursos
  gravados gratuitos" (a correção de `d7f4e82`, de 19/10, não tinha chegado ao ar); agora sai também sem essa promessa e sem o
  "em breve" da doação mensal. `/bio/` sem o valor da inscrição; `/en/history/` troca "Visit the Archive" por "Donate".
- Cache limpo; os três no ar idênticos ao branch (HTTP 200), sem a frase antiga, sem erro de recurso ou de JS a 1366 px e
  390 px. Credencial TUS apagada.

### Publicado em 21/10/2026 (legenda do certificado na matrícula)

- `site/matricula-cursos-presenciais/index.html` da `main` (`d8d89d3`): as 7 legendas do modelo de certificado passam a dizer
  "Imagem ilustrativa do modelo fornecido pela filial. Confirme com a escola o modelo, o emissor e as condições do certificado da
  sua turma antes de se inscrever." (de `d7f4e82`, revisão do Ad Grants). Era a única diferença entre a `main` e o ar nessa página.
- Cópia do ar antes, envio por TUS, cache limpo; no ar idêntico à `main`, sem erro de recurso ou de JS a 1366 px e 390 px.
  Credencial TUS apagada.

### Publicado em 21/10/2026, 20h26 UTC (revisão Ad Grants na matrícula)

- `scripts/publicacao-ad-grants-matricula.txt`, na ordem da lista: os 10 arquivos da matrícula de `d7f4e82` que estavam no ar
  como em `d7f4e82^` (conferido antes, `.php` incluídos, pela API de arquivos) e a página principal (só o comentário do CSS).
  Sai a contribuição de R$ 14,90 para a divulgação (`info.php` responde `divulgacao_centavos: 0`); nota legal do checkout com a
  O-CVB Filial Rio de Janeiro Ensino Ltda; custos de processamento "da taxa de inscrição da escola".
- Cópia do ar antes, envio por TUS, cache limpo. Conferido: os dois `.php` no servidor iguais ao Git; `conferir_publicacao.sh` e
  `conferir_ad_grants.py --url` sem falhas (antes: 2); checkout no Chromium a 1366 px e 390 px sem a opção de divulgação, com a
  nota nova e o `checkout.js?v=266b655575`, sem erro de recurso ou de JS (POSTs bloqueados no teste: nenhuma inscrição ou cobrança
  criada). Credencial TUS apagada.
- Para desfazer: roteiro no cabeçalho da lista.

### Correções pontuais publicadas em 21/10/2026

- `/doe/` (FAQ sem promessa de doação mensal "em breve", também no FAQPage), `/bio/` (sem o valor da inscrição) e `/en/history/`
  (botão "Donate" no lugar de "Visit the Archive"). Cópia do ar antes em `/tmp/no-ar-3-correcoes`; cache limpo; os 3 arquivos
  conferidos por HTTP, idênticos ao Git.

### Doações na Donaty (código pronto, desligado; 21/10/2026)

- **O que é**: `DOACAO_GATEWAY` em `/doe/api/config.php` (só no servidor) escolhe o gateway **das doações**: `unicopag` (padrão) ou `donaty`.
  A matrícula dos cursos não muda. `mcp_unicopag()` ganhou o parâmetro `$gateway` (base, prefixo e Bearer); `mcp_doacao_api()` e
  `mcp_doacao_gateway_opcoes()` em `lib/doacao.php` o usam. Voltar atrás é trocar a configuração para `unicopag`, sem deploy.
- **Contrato da Donaty** (documentação que a filial recebeu): `POST https://api.donaty.com.br/api/public/v1/payments` com
  `Authorization: Bearer dnt_sk_…`; a resposta traz `hash`, `payment_status` e `pix.pix_qr_code`; consulta em
  `GET /api/public/v1/transactions/{hash}`; o aviso `transaction.updated` vai para `postback_url` (`/doe/api/webhook.php`, que só usa o
  hash como gatilho e confirma pela consulta). Só PIX está documentado: com `donaty` a página oferece apenas PIX (`info.php` devolve
  `metodos`; `doe.js` esconde o cartão; o servidor recusa `cartao`).
- **Chave**: `DONATY_API_KEY` (e, se preciso, `DONATY_BASE_URL`) só em `/doe/api/config.php` no servidor. Nunca no repositório.
- **Testes**: `php scripts/testar_doacao_donaty.php` (11), `testar_doacao.php` (59) e `testar_checkout.php` passam.
- **O que NÃO foi feito, e precisa antes de ligar**: (1) uma cobrança PIX real de teste (R$ 5, paga pela própria filial) para conferir que os
  campos extras (CPF, telefone, `metadata`, `expire_in_days`) são aceitos, os nomes de `payment_status` (status desconhecido vira
  "pendente", então um PIX pago não confirmaria) e o formato do postback; (2) trocar nos textos públicos a ÚnicoPag como processadora
  das doações (`gerar_doe.py` FAQ, `politicas.json` PT/EN/ES, `traducoes/en/paginas/privacy.md`, termos e reembolso) e republicar;
  (3) colocar `DOACAO_GATEWAY` e `DONATY_API_KEY` no `config.php` do servidor; (4) cadastrar no painel da Donaty o domínio autorizado, se pedir.

### Backend da Donaty publicado em 21/10/2026 (ainda na Unicopag)

- Publicados por TUS: `matricula-cursos-presenciais/api/lib/unicopag.php`, `doe/api/lib/doacao.php`, `doe/api/doacoes.php`,
  `doe/api/info.php`, `doe/api/webhook.php` e `doe/static/doe.js`, nessa ordem (bibliotecas antes dos endpoints). Cópia do ar antes em
  `/tmp/no-ar-backend-donaty` (os 6 arquivos estavam idênticos ao Git). Cache limpo; os 6 conferidos, idênticos ao branch.
- Comportamento igual ao de antes: `DOACAO_GATEWAY` não existe no `config.php` do servidor, então vale `unicopag`. `info.php` devolve
  `"metodos":["pix","cartao"]`; `/doe/`, `/doe/obrigado/`, a matrícula e a home respondem 200; `status.php` com token inexistente
  responde 404 JSON.
- **Não provado ao vivo**: o caminho da matrícula pela Unicopag (nenhuma consulta real chegou a ela) e a coluna `gateway` em
  `mcp_doacoes` (criada no primeiro acesso ao banco; a consulta de status não deu erro). Cobertura: 871 testes do checkout, 59 e 19 da doação.
- Próximo: `docs/virada-donaty.md`, passo 2 em diante (precisa da chave nova, da cobrança de teste real e dos textos).

### Virada das doações para a Donaty feita em 21/10/2026

- **No ar desde 21/10/2026**: `/doe/api/config.php` (servidor, fora do Git) ganhou `DOACAO_GATEWAY='donaty'`, `DONATY_API_KEY` e
  `DONATY_BASE_URL`; as 9 chaves antigas ficaram intactas (conferido por comparação, valores nunca impressos). `info.php` devolve
  `"metodos":["pix"]`. Voltar atrás: `DOACAO_GATEWAY='unicopag'` no mesmo arquivo; cada doação consulta o gateway em que nasceu.
- **Provado ao vivo**: uma doação de teste (R$ 5, protocolo CVD-261021-0004, PIX, e-mail da filial) criou a cobrança na Donaty com os campos
  extras aceitos (CPF, telefone, `metadata`), devolveu o código PIX válido e a consulta de status responde `pendente`.
- **NÃO provado**: que um PIX **pago** vira "pago" (nome de `payment_status` e postback `transaction.updated`). A Donaty não tem rota
  de listagem. Pagar o PIX do teste (R$ 5) e conferir que `status.php` muda para `pago` e o comprovante chega por e-mail.
- **Textos publicados** (38 arquivos, política e termos com revisão de 21/10/2026, `DATA_VIRADA_DOACAO = 2026-10-21`): doação por PIX
  e Donaty; inscrição segue na ÚnicoPag. Sem os acréscimos opcionais F1 a F9 (razão social, repasse, país dos dados) e sem revisão
  jurídica final. Cópia do ar antes em `/tmp/no-ar-virada-textos`; backend em `/tmp/no-ar-backend-donaty`.
- **Pendente**: trocar a chave (foi colada no chat e a filial decidiu mantê-la), F1 a F9, revisão jurídica, e o merge do branch na `main`
  (a `main` ganhou o parâmetro `?de=home` nos links "Doe agora" da home, enquanto o ar usa `?utm_source=site&utm_medium=home`: resolver no merge).

### SEO: títulos, descrições e links das notícias em inglês (22/10/2026, não publicado)

- Conferência de 22/10 (`auditar_seo.py`, `rastrear_site.py`, `conferir_pixel.js`): rastreio sem 4xx/5xx nem órfãs; Pixel e GA4 só com consentimento.
- **Títulos acima de 60** passam a ≤ 59: `/campanha-agasalho.html`, `/historia/`, `/gestao/`, `/pedido-de-documentos/`, `/reembolso/`,
  `/en/history/`, `/en/refunds/` e `titulo_seo` da notícia em inglês do curso de primeiros socorros (o H1 não mudou).
- **Descrições acima de 160** passam a ≤ 159: `/historia/`, `/gestao/`, `/privacidade/`, `/en/privacy/`, `/es/privacidad/`, `/es/cursos/`,
  `/es/index`, `/en/history/`, `/voluntariado/cadastro/`, `/projetocores/`. Textos novos medidos antes de aplicar; `og:title` acompanha o `<title>`.
- **Links sem texto** em `/en/news/`: o link só com imagem (já `aria-hidden`) agora leva o título da notícia no `alt` (`gerar_ingles.py`);
  o verificador usa o `alt` como âncora. 0 de 36 links sem texto.
- Fora do escopo: `/bio/` (`noindex`) e `/dia-das-criancas/` (encerrada); ferramentas internas da matrícula; subdomínios.
- `scripts/conferir_pixel.js` passou a ler o evento do Pixel em POST multipart (a home em português envia assim); antes dava falso "FALHA".
