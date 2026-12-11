# Cadastro de voluntários

Formulário de voluntariado no próprio site, em `/voluntariado/cadastro/`, no lugar do formulário externo
(Spotform) usado até 16/10/2026. A ficha vai para o banco da matrícula, a equipe recebe o aviso por
e-mail, a secretaria acompanha tudo no portal (ver "Portal da secretaria" no [README](../README.md)) e,
quando a pessoa é aceita, vira colaborador do ponto da sede com vínculo **voluntário**, onde o termo de
adesão é impresso e registrado. Uma cópia da ficha em PDF e uma linha de planilha vão para o Google Drive
da filial, se a ligação com o Drive estiver configurada ([docs/google-drive.md](google-drive.md)).

Código: `site/voluntariado/cadastro/index.html` e `cadastro.js` (página), `api/voluntarios.php`
(endpoint público), `api/lib/voluntarios.php` (validação, gravação, status, aceite, PDF, CSV, e-mails),
`api/lib/db.php` (tabelas), `api/lib/google_drive.php` e `api/lib/drive_espelho.php` (Drive),
`api/drive.php` (rotina do Drive, só por linha de comando), telas no portal (`api/painel.php`,
`?v=voluntario&id=N`). Tudo em `site/matricula-cursos-presenciais/api/`.

## O fluxo, de ponta a ponta

1. **Página** `/voluntariado/cadastro/`: formulário em português, com JavaScript (`cadastro.js`, envio em
   JSON) e sem JavaScript (envio `application/x-www-form-urlencoded`; a API responde com redirect 303
   para `/voluntariado/cadastro/?protocolo=VOL-...` ou `?erro=<campo>`). A pessoa aceita a Política de
   Privacidade e declara que as informações são verdadeiras. Os parâmetros de campanha (utm, fbclid,
   gclid) só vão junto com a permissão de estatística do aviso de cookies, como na matrícula e no chat,
   porque a política diz isso.
2. **API** `POST /matricula-cursos-presenciais/api/voluntarios.php`: `mcp_voluntario_validar` normaliza
   e valida (idade mínima 18, ficha completa desde 28/10/2026 — ver "Ficha completa" —, telefone, motivação de 20 a 1500
   caracteres, listas fechadas de escolaridade, frentes, dias, períodos e "como conheceu"), aplica os
   freios (abaixo) e grava com `mcp_voluntario_gravar`. Respostas: 201 `{ok, protocolo, nome, email,
   prazo, menor}`, 422 `{erro, campo}`, 409 e 429 `{erro}`.
3. **Banco**: a ficha fica em `mcp_voluntarios` (status `nova`), com `consentimento_em` e `veracidade_em`
   em UTC e `politica_versao` = campo `revisao` de `site/politicas.json` (hoje `2026-10-16`). O protocolo
   é `VOL-aammdd-NNNN` (data de Brasília do envio + id com 4 dígitos), como o `CV-...` do chat. Se o
   Drive estiver ligado, a gravação enfileira `ficha_voluntario` em `mcp_drive_fila`.
4. **E-mails** (`mcp_email_voluntario_ficha`, pela Resend): aviso à equipe, para `EMAIL_VOLUNTARIADO`
   (ou, vazio, `voluntariado@cruzvermelhariodejaneiro.org`, a coordenação), com responder-para o e-mail da pessoa e o botão "Abrir no portal"; e
   confirmação à pessoa, com o protocolo, os próximos passos (ficha de entrevista, CBFI, que acontece
   4 vezes por ano, e termo de adesão) e, para quem tem menos de 18 anos, o aviso de que um responsável
   assina o termo. O resultado de cada envio fica em `email_equipe` e `email_confirmacao`.
5. **Portal**: a seção Voluntariado lista as fichas por status, com busca e paginação, e a ficha
   (`?v=voluntario&id=N`) mostra tudo, as notas internas (`mcp_voluntarios_notas`), o histórico de status
   (`mcp_eventos`, tipo `voluntario_status`), o PDF da ficha e a exportação CSV (sem CPF). O menu
   mostra quantas fichas estão `nova`.
6. **Aceite** (`mcp_voluntario_aceitar`): precisa de um CPF válido (o da ficha ou digitado na hora).
   Cria o colaborador em `mcp_colaboradores` com vínculo `voluntario`, função "Voluntário(a)" e ativo,
   ou reaproveita o que já existir com aquele CPF, usando as funções de `lib/ponto.php`; grava
   `colaborador_id` e muda o status para `aceita`.
7. **Termo de adesão no ponto**: a partir daí vale a rotina do ponto da sede. Na ficha do colaborador
   (`?v=colaborador&id=N`), "Imprimir o termo para assinar" gera o PDF; assinado, a secretaria registra a
   data. Sem o termo, a declaração de horas não sai e o voluntário aparece com "Termo pendente" (ver
   "Vínculo e termo de adesão" no README).
8. **Drive** (`api/drive.php`, pelo cron, quando `config-google.php` existe): `mcp_drive_processar_fila`
   gera o PDF com `mcp_voluntario_pdf`, envia para `Voluntariado/Fichas` com o nome `VOL-...-Nome.pdf` e
   acrescenta uma linha na aba "Fichas" da planilha `GOOGLE_SHEET_FICHAS_ID` (protocolo, data, nome,
   idade, e-mail, telefone, cidade/bairro, escolaridade, profissão, saúde, frentes, dias, períodos,
   motivação, como conheceu, status); grava `drive_pdf_id` e `drive_planilha_em` na ficha. Uma vez por
   dia, a rotina também exporta CSVs sem CPF (`Secretaria/Exportações/AAAA/`) e faz a cópia de segurança
   do banco (`Backups/banco/AAAA-MM-DD/`). O PDF mostra só os 3 primeiros dígitos do CPF.

## Status: o que cada um significa para a secretaria

| Status | Significa | O que fazer |
|---|---|---|
| `nova` | Acabou de chegar; ninguém olhou. Conta no menu do portal. | Ler a ficha e passar para `em_analise` (ou direto para `entrevista`, `recusada` ou `arquivada`). |
| `em_analise` | Alguém da equipe está cuidando. | Anotar o que foi conversado nas notas; decidir o próximo passo. |
| `entrevista` | A pessoa foi chamada para a entrevista (e o CBFI). | Marcar a conversa por e-mail; depois dela, `aceita` ou `recusada`. |
| `aceita` | Aprovada. Virou colaborador do ponto com vínculo voluntário. | Imprimir e registrar o termo de adesão na ficha do colaborador; cadastrar os lembretes do ponto, se a pessoa quiser. |
| `recusada` | Não vai seguir. | Avisar a pessoa por e-mail (a equipe escreve; não há e-mail automático). A ficha é apagada 12 meses depois do envio. |
| `arquivada` | Encerrada sem decisão: não respondeu, desistiu ou era repetida. | Nada. A ficha é apagada 12 meses depois do envio. |

Cada mudança de status registra quem mudou, quando (`status_em`, `status_por`) e uma nota opcional, no
histórico da ficha. Enquanto uma ficha do mesmo e-mail estiver `nova` ou `em_analise` (nos últimos 30
dias), um novo envio dessa pessoa é recusado com 409; `recusada`, `arquivada`, `entrevista` e `aceita`
não barram um envio novo.

## Limites antiabuso

Mesmo modelo do chat (`api/contato.php`):

- **5 envios por IP por hora** e **2 por e-mail por dia**: 429, com mensagem para tentar mais tarde;
- **ficha repetida**: mesmo e-mail com ficha `nova` ou `em_analise` nos últimos 30 dias = 409, com a
  mensagem "já recebemos a sua ficha em dd/mm; a equipe entra em contato";
- **armadilha**: o campo `site`, invisível para pessoas, preenchido = 422 genérico, e o envio entra no
  registro de robôs barrados (guardado por 30 dias, como diz a política);
- **idade**: menos de 16 anos = 422 no campo `data_nascimento`, pedindo que escreva ao e-mail de contato;
  de 16 a 17, aceita, com o aviso do responsável na confirmação.

## LGPD operacional

**O que se guarda e por quanto tempo** (a Política de Privacidade, seção "Voluntariado", diz o mesmo
ao titular):

- `mcp_voluntarios`: a ficha inteira, inclusive CPF (quando informado), IP, página de origem e
  parâmetros de campanha, data e versão do consentimento e da declaração de veracidade;
  `mcp_voluntarios_notas`: as notas da equipe; `mcp_eventos`: as mudanças de status. **Ficha não
  aceita, recusada, arquivada ou sem resposta: 12 meses depois do envio.** **Ficha aceita: enquanto
  durar o voluntariado e por até 5 anos depois do fim**, o mesmo prazo do ponto;
- no Drive: o PDF da ficha (`Voluntariado/Fichas`) e a linha da planilha, pelo mesmo prazo da ficha; as
  exportações diárias (sem CPF) e as cópias de segurança do banco (completas), em
  `Secretaria/Exportações/` e `Backups/banco/`;
- o colaborador criado no aceite (`mcp_colaboradores`, termo de adesão, horas do ponto) segue a regra
  do ponto: 5 anos depois do fim do voluntariado, para comprovar as horas doadas e a natureza
  voluntária do serviço (base legal própria: execução do termo e exercício regular de direitos);
- os e-mails de confirmação e de aviso saem pela Resend, com o nome e o protocolo no texto.

A limpeza dos 12 meses não tem rotina automática nesta primeira versão: até ela existir, a secretaria
apaga as fichas vencidas pelo portal (ou por SQL, `criado_em < NOW() - INTERVAL 12 MONTH` e status
diferente de `aceita`), junto com o PDF e a linha da planilha. Também não há prazo definido para as
exportações e as cópias de segurança no Drive: cabe à filial decidir a rotação delas.

**Pedido de exclusão (ou revogação do consentimento)**, feito ao e-mail de contato com o assunto
"Privacidade", em até 15 dias:

1. confirmar que o pedido é da pessoa (responder ao mesmo e-mail da ficha basta; se vier de outro
   endereço, pedir uma informação da ficha, como o protocolo ou a data de nascimento);
2. localizar a ficha pelo e-mail ou protocolo no portal; anotar o `id`, o `drive_pdf_id` e o protocolo;
3. apagar a ficha e as notas: `DELETE FROM mcp_voluntarios_notas WHERE ficha_id = N;` e
   `DELETE FROM mcp_voluntarios WHERE id = N;`. Se ainda houver linha `pendente` em `mcp_drive_fila`
   com `tipo = 'ficha_voluntario'` e `referencia = N`, apagá-la também, para o PDF não ser gerado depois;
4. no Drive: apagar o PDF (`Voluntariado/Fichas/VOL-...-Nome.pdf`, id em `drive_pdf_id`) e a linha da
   aba "Fichas" da planilha com aquele protocolo; conferir se a ficha aparece em alguma exportação
   diária de `Secretaria/Exportações/` e apagar a linha lá também. As cópias de segurança do banco
   (`Backups/banco/`) feitas antes do pedido ainda têm a ficha: apagar as cópias que a contenham ou
   registrar a data em que serão descartadas;
5. se a ficha estava `aceita`, o colaborador do ponto **não** é apagado pelo pedido: o termo de adesão
   e as horas registradas seguem a regra do ponto (5 anos depois do fim). Se a pessoa está deixando o
   voluntariado, desativar o colaborador no portal; a exclusão vem com o prazo. Explicar isso na resposta;
6. responder à pessoa dizendo o que foi apagado e o que fica guardado, e por quê. Os e-mails de
   confirmação já enviados não são recolhidos; o registro do aviso à equipe pode ser apagado da caixa de
   e-mail do voluntariado.

**Pedido de acesso**: confirmar a identidade da mesma forma, abrir a ficha no portal e enviar o PDF da
ficha (`mcp_voluntario_pdf`, o mesmo que vai ao Drive; o CPF sai mascarado) por e-mail à pessoa, com a
indicação do status atual e das datas. Se houver notas internas, informar que existem; o conteúdo das
notas é da equipe, mas o que for dado pessoal da pessoa (por exemplo, o que ela disse na entrevista)
também deve ser entregue se ela pedir. Correções (telefone, e-mail, endereço) são feitas pelo portal.

**Pedido de portabilidade**: o PDF e o CSV da ficha atendem.

## Selfie obrigatória (27/10/2026)

Pedido do Matheus: a ficha leva uma selfie (nasceu opcional e, no mesmo dia, passou a ser **obrigatória**), **só para a
equipe reconhecer a pessoa na entrevista e no CBFI** (é a finalidade escrita na Política de Privacidade; não serve para divulgação).

- **Página**: cartão "Sua selfie" antes dos consentimentos, campo obrigatório (`cadastro.js` barra o envio sem ela), campo `selfie` (`accept` JPG/PNG; no iPhone a
  foto HEIC já chega convertida em JPG). Com JavaScript, `cadastro.js` mostra a prévia, deixa remover e reduz a foto no
  navegador (até 800 px, JPG 0,82) antes de mandá-la no JSON como data URL; o envio espera a redução terminar. Sem
  JavaScript, o formulário é `multipart/form-data` e a foto vai como arquivo.
- **API** (`api/voluntarios.php` e `mcp_voluntario_selfie_*` em `api/lib/voluntarios.php`): o JSON deste endpoint aceita
  até 768 KB (`MCP_VOL_CORPO_MAX`; os outros seguem com 64 KB); o arquivo, até 10 MB. A foto é conferida pelos primeiros
  bytes, virada conforme o EXIF, reduzida a 800 px e **regravada em JPG pelo GD, o que tira os metadados** (EXIF, com a
  localização do celular). Sem selfie, ou com o que não é foto, volta 422 no campo `selfie` (sem JavaScript, `?erro=selfie`). Se o PHP
  estiver sem GD, a ficha é gravada **sem** a selfie (nunca a foto crua) e o aviso à equipe diz isso. A resposta 201
  ganhou `selfie` (true/false).
- **Banco**: `mcp_voluntarios_selfies` (uma por ficha, `ficha_id`, base64 em `conteudo`, porque a cópia do banco no
  Drive é JSON; ela vai em lotes de 20). Não entra nas exportações CSV, no PDF, na planilha nem nos e-mails (o aviso à
  equipe só diz se veio).
- **Portal**: cartão "Selfie" na ficha; a imagem sai por `painel.php?v=voluntario&id=N&selfie=1`, só com a sessão e
  `Cache-Control: no-store`. "Apagar a selfie" (ação `voluntario_foto_del`: o portal corta o nome da ação em 20
  caracteres) apaga só a foto, a pedido da pessoa.
- **Prazo**: a selfie segue a ficha; o expurgo de 12 meses apaga as duas.
- **Testes**: `testar_voluntarios.php` (rotação, redução, EXIF/GPS removidos, PNG, recusas, e-mails),
  `testar_voluntarios_integracao.php` (JSON, multipart, 422, 413, expurgo) e `testar_voluntarios_portal_integracao.php`
  (imagem com e sem sessão, apagar).

## Contato e aprovação (texto da confirmação, 27/10/2026)

Pedido do Matheus: quem chama a pessoa é **a coordenadora do voluntariado, pelo WhatsApp, para explicar como será a
entrevista** (o e-mail não diz mais que a entrevista é na sede ou por vídeo). A tela de sucesso e o e-mail de
confirmação dizem com destaque que **o cadastro ainda não é a aprovação**: a pessoa passa pela coordenação e, se for
aprovada, recebe um **código de aprovação**. O código é dado pela coordenação; o site não gera nem confere esse código.
Os passos ficaram: contato da coordenação → entrevista e aprovação → CBFI (só para aprovados) → termo de adesão.

## Código de aprovação em QR code (27/10/2026)

Pedido do Matheus: o portal gera o código de aprovação que a confirmação do cadastro promete, em QR code, conferível na
página que o site já tem, **`/conferir/`** (endereço curto `cruzvermelhariodejaneiro.org/conferir`, que redireciona
para `/matricula-cursos-presenciais/conferir/` mantendo o `?c=`).

- **Quando nasce**: ao aceitar a ficha no portal (o aceite chama `mcp_voluntario_aprovacao_emitir`); ficha aceita antes
  disso ganha o código pelo botão "Gerar código de aprovação". Só ficha `aceita` recebe código.
- **O código**: 8 caracteres do mesmo alfabeto das declarações do ponto (`lib/declaracao.php`, sem 0/O nem 1/I);
  `mcp_codigo_novo` passou a evitar também os códigos de aprovação. Tabela `mcp_voluntarios_aprovacoes` (um por ficha,
  `codigo` único, quem emitiu e quando, cancelamento). Pedir de novo devolve o mesmo código válido; cancelar marca a data;
  gerar depois de cancelar troca o código (o antigo deixa de existir na conferência).
- **Portal** (`pv_cartao_aprovacao`, no topo da ficha aceita): o código, o QR code desenhado no navegador (qrcodejs do
  cdnjs, a mesma biblioteca do PIX e do cartaz do ponto), "Enviar pelo WhatsApp" (wa.me com a mensagem pronta para o
  telefone da ficha), "Baixar o QR code" (PNG com margem branca), "Copiar a mensagem" e "Cancelar o código". Ações
  `voluntario_cod_gerar` e `voluntario_cod_canc` (o portal corta o nome da ação em 20 caracteres).
- **Conferência** (`mcp_conferir` em `lib/presenca.php`, `api/conferir.php`): "Aprovação no voluntariado", "Aprovação
  válida" ou "cancelada pela coordenação em dd/mm/aaaa", nome, CPF mascarado (`***.982.247-**`), data da aprovação e as
  próximas etapas. Mesmo freio de consultas por IP das declarações.
- **Política de Privacidade** (PT/EN/ES, seção Voluntariado): diz que o aprovado recebe o código e o que quem o tiver vê.
- **Testes**: `testar_voluntarios_integracao.php` (antes do aceite, emissão, idempotência, conferência pela função e
  pela URL, cancelamento, novo código) e `testar_voluntarios_portal_integracao.php` (código no aceite, cartão com QR,
  WhatsApp e cancelamento, gerar de novo, ficha não aceita). O QR baixado do portal foi lido por um leitor independente
  (OpenCV) e abre `/conferir/?c=<código>` com a aprovação válida.

## Ficha completa (28/10/2026)

Pedido do Matheus: na análise das 71 primeiras fichas, faltavam CPF (12), bairro (5), profissão (15), experiência (24),
habilidades (27), "como conheceu" (3) e selfie (61, de antes de ela virar obrigatória). Desde então nenhuma ficha entra
incompleta: `mcp_voluntario_validar` (API) e `cadastro.js` (navegador) recusam, campo a campo, sem CPF válido, bairro,
estado, profissão (estudante, aposentado e desempregado valem), resposta sobre formação na saúde (e "qual", com "sim"),
experiência e habilidades (3 a 1000 caracteres; "nenhuma" conta como resposta), "como conheceu" e selfie. Sem JavaScript, o
erro volta em `?erro=<campo>` com a mensagem do campo. A política de privacidade (PT/EN/ES) não chama mais o CPF de opcional
(revisão 2026-10-28). As fichas antigas continuam como estão: o aceite ainda pede o CPF a quem não tem.

## Fichas na Redação / Palácio Virtual (27/10/2026)

Pedido do Matheus: todas as fichas do cadastro aparecem na Redação (Pessoas → Voluntários → Inscrições pendentes), e a
decisão passa a ser **lá**: aprovar na Redação aceita a ficha aqui e gera o código de aprovação; recusar lá recusa aqui.
O portal continua para consulta e para cancelar um código. Lado da Redação: `ARQUITETURA.md` §7.38 do repositório dela.

- **API** `api/redacao-voluntarios.php`, servidor a servidor, `Authorization: Bearer <REDACAO_TOKEN>` (32+ caracteres).
  Sem a chave configurada, 404; chave errada, 401 e freio `redacao_negado` (20 por hora por IP).
  - `GET ?desde=<id>&limite=<1..50>`: as fichas com `id` maior, em ordem, com os rótulos legíveis, o CPF, a selfie em
    base64 e o código de aprovação, se houver; `ultimo` e `mais` para a próxima página. A Redação só importa as fichas
    `nova`, `em_analise` e `entrevista`.
  - `POST {"acao":"aprovar","protocolo","quem","cpf"?}`: aceita a ficha (cria o colaborador do ponto) e emite o código
    (`mcp_redacao_aprovar`). Ficha sem CPF precisa do CPF da Redação; sem ele, 422. Repetir devolve o mesmo código.
  - `POST {"acao":"recusar","protocolo","quem"}`: recusa com a nota "Recusada na Redação."; ficha aceita não se recusa (422).
  - Quem decidiu fica em `status_por` como `Redação · <nome>`.
- **Aviso de ficha nova**: depois da resposta ao formulário (`register_shutdown_function` + `fastcgi_finish_request`,
  como a Meta), `mcp_redacao_avisar_ficha_nova` faz um POST com a mesma chave para `REDACAO_AVISO_URL` (padrão
  `https://palacio.cruzvermelhariodejaneiro.org/api/voluntariado/fichas-do-site`), 3 s no máximo; falha só vai ao log.
  A Redação também busca numa rotina diária e pelo botão "Buscar fichas do site".
- **Configuração**: `REDACAO_TOKEN` (e, só em testes, `REDACAO_AVISO_URL`) em `api/config-redacao.php`, fora do Git; o
  mesmo valor fica na Redação em Configurações → Integrações → "Site — fichas de voluntariado" (ou `SITE_VOLUNTARIOS_TOKEN`).
- **Política de Privacidade**: a seção Voluntariado diz que a ficha (com selfie e CPF) vai para o Palácio Virtual,
  hospedado na Vercel e no Supabase, e a transferência internacional correspondente.
- **Testes**: `testar_voluntarios_integracao.php` (401, lista com a selfie, paginação, aprovar sem e com CPF,
  idempotência, recusar, protocolo desconhecido e o aviso chegando a um receptor local com a chave).

## Link da coordenação (06/11/2026)

Pedido do Matheus: a coordenadora do voluntariado não usava nem o portal nem a Redação. Ela ganhou uma página só dela,
**sem senha e sem login**, feita para quem tem pouca familiaridade com computador e celular: letra grande, botões grandes,
uma decisão por tela e sempre uma confirmação antes de aprovar ou recusar. Código: `api/coordenacao.php`.

- **Link**: `https://cruzvermelhariodejaneiro.org/matricula-cursos-presenciais/api/coordenacao.php?k=<COORDENACAO_CHAVE>`.
  A chave (32+ caracteres) fica em `api/config-coordenacao.php`, fora do Git, com o nome opcional `COORDENACAO_NOME`
  (fica registrado em quem decidiu, como "<nome> · link da coordenação"). Sem a chave, 404; chave errada, 404 e o freio
  `coordenacao_negado` (20 por hora por IP). **Quem tem o link entra**: se ele vazar, troque a chave no arquivo e mande o
  link novo; o antigo para na hora.
- **Telas**: "Para decidir" (fichas `nova`, `em_analise` e `entrevista`, da mais antiga para a mais nova), "Aprovados" e
  "Recusados", em cartões com a foto; a ficha inteira (foto grande, quem é, contato, como quer ajudar, motivação,
  experiência, habilidades, anotações da equipe), com "Conversar no WhatsApp" e "Ligar".
- **Aprovar**: o mesmo que a aprovação da Redação (`mcp_voluntario_aceitar` + `mcp_voluntario_aprovacao_emitir`): cria o
  colaborador do ponto, a ficha fica `aceita` e sai o código de aprovação, com o botão "Mandar pelo WhatsApp" e a mensagem
  pronta. Ficha sem CPF pede o CPF na confirmação. Recarregar não troca o código.
- **Recusar**: `recusada`. A confirmação pede o motivo (Lotação máxima, Sem vaga na área escolhida, Não conseguimos
  falar com a pessoa, Outro motivo), que vai para a nota ("Recusada pelo link da coordenação. Motivo: …"). Cada motivo traz
  uma mensagem pronta e editável (trocar o motivo troca o texto, se ele não foi mudado à mão); "Avisar a pessoa por e-mail"
  vem marcado e manda a mensagem (anotada na ficha); a tela final oferece a mesma mensagem pelo WhatsApp. Desmarcado, a
  pessoa não é avisada. "Desfazer a
  recusa" volta a ficha para `em_analise`. Ficha aceita não se desfaz por aqui (só pelo portal).
- **Mandar e-mail**: na ficha, o bloco "Mandar e-mail" traz o texto pronto (convite para conversar; na ficha aprovada, o
  código com o link de conferência), que a coordenadora pode mudar. Sai pela Resend, do remetente geral, com
  responder-para a caixa do voluntariado (`EMAIL_VOLUNTARIADO`); cada envio fica nas anotações da ficha; até 40 por hora.
  Depois de aprovar, "Mandar por e-mail" envia o código com um toque.
- **Tutorial** (`?ajuda=1`, botão "Como usar" no topo de todas as telas): 8 passos (abrir, ver as fichas, abrir uma ficha,
  falar com a pessoa, ficha sem foto, aprovar, recusar, se errar), cada um com "Ouvir este passo". O áudio é o arquivo
  `/assets/coordenacao/passo-N.mp3` (gravado uma vez com a voz da ElevenLabs configurada na Redação); sem o arquivo, a
  voz do próprio aparelho (`speechSynthesis`, pt-BR) lê o texto de `co_passos()`. Os áudios ficam só no servidor (como o resto de
  `site/assets/`); para regravar depois de mudar um texto: `scripts/gerar_audios_coordenacao.sh` e publicar os `.mp3`.
- **Assistente de voz** (06/11/2026): na página "Como usar", e só nela (não mostra dado de ninguém), o widget da ElevenLabs
  (`@elevenlabs/convai-widget-embed@0.21.3`) com o agente `agent_7801m6qjd5j4ervve1ypbw9zvdfb` ("Assistente do voluntariado
  (coordenação)", na conta da ElevenLabs da Redação): voz Sarah (`eleven_flash_v2_5`), Claude Haiku 5.5, português, até
  10 min por conversa, só aceita o domínio do site. As instruções têm o tutorial; ela só explica o uso da página, não vê
  as fichas e não opina sobre aprovar. Mudou o tutorial? Atualize também as instruções do agente no painel da ElevenLabs.
- **Modelos de mensagem, e-mail em tela própria e anotações** (06/11/2026): "Conversar no WhatsApp" e "Mandar e-mail" abrem
  telas (`?passo=whatsapp`, `?passo=email`) com os mesmos modelos (`co_modelos()`: combinar uma conversa, marcar a entrevista
  na sede, pedir uma informação, pedir a foto, a pessoa não respondeu, ficha em análise, código de aprovação, escrever do
  meu jeito). O WhatsApp abre pelo `wa.me` com o texto escolhido. As anotações continuam gravadas, mas saíram da página
  dela (confundiam); a equipe as vê no portal.
- **Microfone da assistente**: o `.htaccess` de `matricula-cursos-presenciais/` proíbe o microfone (`microphone=()`), e a
  chamada dava "Permission denied". O `api/.htaccess` libera `microphone=(self)` só para `coordenacao.php`.
- **Fotos da lista**: a hospedagem atende ~20 pedidos ao PHP ao mesmo tempo e responde 503 ao resto (40 fotos de uma vez =
  20 erros). A lista agora busca as fotos 4 por vez, perto da tela, e tenta de novo a que falhar (até 5 vezes).
- **Logo** (06/11/2026): topo branco com o logo horizontal do site (`/assets/otim/logo-cvb-rj-480.png`) e faixa vermelha, na
  página da coordenação e na de envio de foto. O logo quadrado oficial vira `site/assets/coordenacao/logo-quadrado-{180,192,512}.png`
  (atalho na tela inicial do celular, ícone da aba e da assistente) e `previa.jpg` (1200×630, prévia do link no WhatsApp,
  pelas tags `og:`). As imagens ficam só no servidor, como o resto de `site/assets/`.
- **Pedir a foto** (06/11/2026): as 61 fichas de antes da noite de 27/10/2026 vieram sem foto, porque o formulário ainda
  não pedia (as "Fotos do crachá" da Redação são as selfies do site, já ligadas às fichas). Na ficha sem foto, "Pedir a
  foto pelo WhatsApp" e "Pedir a foto por e-mail" mandam, **só quando a coordenadora toca**, um link daquela ficha
  (`api/voluntario-foto.php?f=<id>&k=<HMAC do id com o segredo voluntario_foto>`, em `lib/voluntario_foto.php`). A pessoa
  tira a selfie ou escolhe uma foto; ela passa pelo mesmo tratamento do cadastro (gira, reduz a 800 px, regrava sem EXIF)
  e entra na ficha. O link vale enquanto a ficha não tem foto; depois diz "já recebemos". Até 10 envios por hora por IP.
- **Com a Redação**: a Redação importa as fichas pelo id e não relê a situação. Uma ficha decidida aqui pode continuar
  pendente lá; aprovar lá depois devolve o mesmo código, e recusar lá uma ficha aceita aqui dá erro.
- **Privacidade**: CPF só com os 3 primeiros dígitos, como no portal; a foto só com a chave e sem cache; `noindex`,
  `no-referrer` e `X-Frame-Options: DENY`.
- **Testes**: `scripts/testar_coordenacao_integracao.php` (mesmo modelo do teste de integração do cadastro).
- **Publicação**: `scripts/publicacao-coordenacao.txt`.

## Novidades da filial no cadastro e convite do site (02/12/2026)

> **Aceite único (06/12/2026).** A ficha passou a ter uma caixa só, obrigatória, que reúne a Política de Privacidade,
> a veracidade, o contato sobre o cadastro e as novidades por e-mail e WhatsApp; o convite em janela também tem uma
> só. O que esta seção descreve como caixa opcional da newsletter e "duas autorizações" vale para o que estava no ar
> até essa data. Detalhes em `docs/rastreamento.md`, "Aceite único".


Pedido do Matheus: "na parte do cadastro dos voluntários precisamos colocar algo pra mandar as newsletters para eles
também, adicione os leads dos próximos também, crie um pop-up para eles se cadastrarem". Decisões dele no mesmo dia:
**só os próximos** (quem já se cadastrou não autorizou receber a newsletter, e a ficha só serve ao voluntariado), o
pop-up **nos dois lugares** (no fim do cadastro e para os visitantes do site) e **o WhatsApp sempre junto** ("já partimos
do princípio que e-mail nesse nicho não é muito forte").

- **No formulário** (`scripts/gerar_voluntariado_cadastro.py`, `caixa_newsletter`): no cartão "Consentimentos", a caixa
  opcional e desmarcada "Quero receber as novidades da filial no WhatsApp e no e-mail", com o aceite do e-mail; marcada,
  aparece a autorização do WhatsApp "No WhatsApp do celular que você informou acima", obrigatória junto. O telefone da
  ficha precisa ser celular (a mesma regra da rota do Palácio); fixo, o `cadastro.js` pede para trocar o número ou
  desmarcar. Sem JavaScript as caixas não aparecem: o envio comum vai só para a API do site.
- **Depois da ficha aceita** (201): as caixas **não** vão para `api/voluntarios.php`. Marcadas, o `cadastro.js` manda o
  pedido ao Palácio (`POST /api/newsletter/inscrever`, pelo `window.cvrjNewsletter.inscrever` do `popup.js`) com o nome, o
  e-mail, o telefone como WhatsApp, os dois aceites e `origem = voluntariado`, e a tela de sucesso diz o resultado (se
  falhar, "Tentar de novo" abre o convite). Desmarcadas, 1,5 s depois do protocolo abre o **convite em janela** com o
  e-mail e o telefone da ficha já preenchidos ("Quero receber" ou "Agora não"). A ficha nunca espera nem depende disso.
- **Na lista**: a pessoa entra na hora, como em qualquer caixa do site, com os dois textos aceitos, a data, o IP e o
  navegador gravados no Palácio. Na tela da Newsletter, a origem aparece como "Voluntariado". A migração
  `cvrj_newsletter_origem_voluntariado_popup` (Palácio, aplicada em 02/12/2026) acrescentou essa origem e a `popup`; antes
  dela, toda origem desconhecida virava `home`. Se a pessoa já estava na lista pelo e-mail, o Palácio grava o WhatsApp
  nela, se ainda não houver número (mudança da rota no mesmo dia).
- **O convite para os visitantes**: o mesmo `site/newsletter/popup.js`, em toda página com o chat; detalhes em
  [docs/rastreamento.md](rastreamento.md) ("Convite da newsletter em janela").
- **Medição**: `material_pedido` (origem = `voluntariado`, tipo = `newsletter`) e `whatsapp_deixado`. **Sem** a conversão
  "Cadastro no site" do Google Ads: a ficha já conta como `sign_up`, e a mesma pessoa contaria duas vezes.
- **Política de Privacidade** (PT/EN/ES, seção Voluntariado, item "Novidades da filial, só se você quiser", e a linha
  "Newsletter"), revisão de 02/12/2026.
- **Conferido** num Chromium de 390 px, servidor local, com a API do site e a rota do Palácio simuladas (nada gravado):
  sem JavaScript, caixas escondidas; caixa nasce desmarcada; a do WhatsApp só aparece com a primeira marcada; sem ela, ou
  com telefone fixo, a ficha não sai e o erro diz por quê; com as duas, a ficha vai sem os campos novos e o pedido ao
  Palácio leva origem, aceites, e-mail e WhatsApp; desmarcadas, o convite abre com os dados da ficha, não envia sem as
  duas autorizações e "Agora não" fecha sem enviar; sem rolagem lateral nem erro de JavaScript (32 verificações).
  **Não testado**: um cadastro de verdade chegando à tela da Newsletter (só depois de publicar).

## Configuração (nomes, só no servidor)

- `EMAIL_VOLUNTARIADO` (opcional, em `config.php`): destino do aviso de ficha nova e das mensagens do chat com o
  assunto "Voluntariado". Vazio ou ausente = `voluntariado@cruzvermelhariodejaneiro.org`, a coordenação de voluntariado
  (até 25/10/2026 era `EMAIL_CONTATO`, e tudo de voluntariado chegava em contato@). O contato não recebe cópia. O responder-para é sempre o e-mail da pessoa que se cadastrou. Modelo em
  `config.example.php`.
- `GOOGLE_SA`, `GOOGLE_DRIVE_RAIZ_ID`, `GOOGLE_SHEET_FICHAS_ID` (e, só para testes locais,
  `GOOGLE_API_URL` e `GOOGLE_TOKEN_URL`) ficam em `api/config-google.php`, fora do Git, carregado por
  `lib/config.php` como os outros `config-*.php` (só as chaves `GOOGLE_*` valem). **Sem esse arquivo,
  nada do Drive acontece:** `mcp_drive_ligado()` devolve falso, a gravação da ficha não enfileira nada e
  a rotina `api/drive.php` sai sem fazer nada. Passo a passo da conta de serviço, das pastas e do cron em
  [docs/google-drive.md](google-drive.md).
- O `.htaccess` da API passa a negar também `drive.php` e os arquivos que começam com ponto
  (`.google-token.json`); os `config-*.php` já eram negados. Nenhum segredo entra no Git.

## Política de Privacidade

A seção "Voluntariado" de `/privacidade/` (âncora `#voluntariado`; em inglês `/en/privacy/#volunteering`,
em espanhol `/es/privacidad/#voluntariado`) descreve os dados, a finalidade, a base legal
(consentimento, art. 7º, I, e procedimentos preliminares ao termo de adesão, art. 7º, V), os operadores
(Hostinger, Google Workspace, Resend), a transferência internacional, os prazos e os direitos, e diz que
o Spotform deixou de ser usado. A API grava em `politica_versao` a data de revisão da própria Política de
Privacidade (`paginas.privacidade.revisao` em `site/politicas.json`; até 27/10/2026 gravava, por engano, a data geral
`revisao`, que ficou para trás quando a privacidade passou a ter a sua). Desde 27/10/2026 a política fala da selfie
opcional. Mudou o que o formulário coleta, muda o
texto, a data e, com `python3 scripts/gerar_politicas.py`, as 12 páginas; o gerador hoje troca também o
cabeçalho e o menu das páginas em inglês e espanhol (rótulos em português), então, para elas, só o
`<main>`, a descrição e o JSON-LD gerados devem ser aproveitados (foi assim em 16/10/2026).

## Publicação

Os arquivos, na ordem de envio, estão em `scripts/publicacao-voluntarios.txt`, com os comandos da cópia
do que está no ar, do envio, do cache e de como desfazer. Pontos de atenção:

- **a migração do banco é automática**: na primeira requisição depois de publicar `lib/db.php` (com
  `MCP_DB_VERSAO` nova), `mcp_migrar_tudo` cria as 4 tabelas novas, `mcp_voluntarios`,
  `mcp_voluntarios_notas`, `mcp_drive_fila` e `mcp_drive_arquivos`, e só acrescenta; nada é apagado.
  Publicar `db.php` antes de `voluntarios.php` e das telas do portal, e `lib.php` depois dos módulos
  novos que ele carrega (`lib/voluntarios.php`, `lib/google_drive.php`, `lib/drive_espelho.php`);
- **o cron do Drive só faz algo quando `config-google.php` existir no servidor**. Sem ele, criar o cron
  (`php .../api/drive.php`, a cada 15 minutos, como o `comparecimentos.php`) não faz mal: a rotina sai
  na primeira linha. Com ele, `php drive.php --testar` confere o token, lista a pasta raiz e grava
  `Site/teste-ligacao.txt`. Detalhes em [docs/google-drive.md](google-drive.md);
- a lista das páginas com o link do Spotform trocado e das páginas de políticas que mudaram sai de
  `git status --short site` na hora de publicar (marcadores na lista);
- depois: limpar o cache da Hostinger, conferir por HTTP a página do formulário, as três políticas e um
  `POST` de teste na API (com a armadilha preenchida, que não grava nada), e rodar `gerar_sitemaps.py`.

## Selfie em qualquer formato (11/12/2026)

A selfie foi o erro mais comum do cadastro de 11/11 a 10/12 (17 recusas, 12 pessoas; 57 das 63 pessoas que viram algum
erro concluíram depois). O `cadastro.js` já reduzia a foto para JPG de até 800 px no navegador, mas antes recusava HEIC
(as fotos do iPhone) e arquivos acima de 10 MB sem tentar abrir. Agora o campo aceita `image/*,.heic,.heif`, o
`cadastro.js` tenta abrir qualquer imagem (o Safari abre HEIC), recusa só o que não é imagem, o que passa de 40 MB e o
que o navegador não abre, com mensagem que sugere tirar a selfie pela câmera, e manda o motivo ao GA4 em
`selfie_recusada` (`tipo`, `tamanho`, `heic`, `abrir`), nunca a foto. Sem JavaScript, o servidor segue aceitando só JPG
e PNG (`mcp_voluntario_selfie_entrada`).
