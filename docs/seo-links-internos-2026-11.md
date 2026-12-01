# Links internos e fila de atualização (SEO, novembro e dezembro de 2026)

Feito em 30/11 e 01/12/2026, a pedido do responsável ("pode preparar a lista e o mapa de links vamos implementar tudo
para melhorar ainda mais nosso site"), depois da análise de um vídeo de dicas de SEO. Das dicas, quatro servem à filial
e são as que este trabalho aplica:

1. **Atualizar antes de escrever página nova**: as páginas que o Google já mostra nas posições 5 a 15 ganham título com
   a busca no começo, linha fina que responde e abertura que responde nas primeiras 100 palavras.
2. **Uma página principal por busca, e as outras apontando para ela** com as palavras da busca no texto do link, para
   duas páginas do site não disputarem a mesma busca.
3. **A resposta no começo**: já era o padrão das matérias; aqui chega às que tinham ficado para trás.
4. **Número no lugar de frase vaga**, só quando o número já está numa fonte oficial ou no material da filial.

Ficaram de fora: a página de comparação "X contra Y" (o equivalente daqui, "diferença entre", entrou onde a busca
existe) e a dica de perguntas longas (pouco efeito no Google).

Dados: Search Console de 31/10 a 27/11/2026 (`sc-domain:cruzvermelhariodejaneiro.org`), por página e por busca; a
amostra por busca esconde as buscas raras. Os 7 guias de curso e profissão de 27/11 ainda não têm dados.

Como foi feito: um planejador e um revisor cético por assunto (os planos revisados estão em
`docs/seo-atualizacoes/2026-12/plano/`); depois, um redator e um revisor cético por lote de matérias e por grupo de
páginas, que abriram cada fonte nova. O que cada agente fez e as dúvidas que levantou estão em
`docs/seo-atualizacoes/2026-12/relatorio-dos-agentes.json`.

## O que mudou, em cada lugar

| Onde | O quê | Como chega ao ar |
| --- | --- | --- |
| Palácio (`lib/site/links-de-assunto.ts`) | Regra de links automáticos no texto das matérias, com o mapa abaixo (79 páginas principais). Simulado nas 109 matérias publicadas: 127 links em 72 matérias, no máximo 4 por matéria | Merge do PR do Palácio e "Regerar as páginas das notícias" |
| Palácio (`lib/site/enderecos-que-mudaram.ts`) | O SAMU 192 do Ministério da Saúde e o "Saiba como agir" do MDR mudaram de endereço (o antigo dá 404 em 22 matérias): a troca é feita ao montar a página | O mesmo merge e a mesma regeração |
| Palácio (`lib/site/editorias.ts`) | Vazamento de gás, queimadura de água-viva e neutralidade saem do caderno "Rio de Janeiro" | O mesmo merge e a mesma regeração |
| Palácio (`app/actions/atualizar-pacote.ts`) | A importação "atualizar" acha também as matérias cujo pacote não guarda o endereço | O mesmo merge |
| Matérias (55 pacotes) | Título, linha fina, abertura, seções curtas com fonte, links feitos à mão e trocas de destino: [`fila-das-materias.md`](./seo-atualizacoes/2026-12/fila-das-materias.md) | Importar cada pacote em Publicações (modo "atualizar") |
| Site (este repositório) | 185 edições em `site/institucional.json`, traduções em inglês e espanhol, home, FAQ da home, matrícula, cadastro de voluntário, doação e 3 páginas feitas à mão (listas em `docs/seo-atualizacoes/2026-12/edicoes-do-site/`) e 4 fontes oficiais nas caixas de fontes | `scripts/publicacao-seo-links-e-atualizacoes.txt`, com o OK do responsável e a credencial temporária |

## Ordem sugerida

1. **Palácio**: abrir o PR do branch `claude/focused-dirac-y6zdfe`, conferir o preview da Vercel numa matéria (por
   exemplo `/noticias/curso-de-socorrista-o-que-e-e-o-que-um-curso-livre-ensina/`, que ganha 4 links) e fazer o merge.
   Depois, "Regerar as páginas das notícias": é a regeração que aplica os links e os endereços novos às matérias no ar.
2. **Matérias**: importar os pacotes, começando pela prioridade 1. As 9 marcadas com ⚑ na fila só podem ser importadas
   depois do merge do passo 1.
3. **Site**: publicar a lista `scripts/publicacao-seo-links-e-atualizacoes.txt` (o cabeçalho tem o roteiro e o que
   decidir antes) e rodar `scripts/gerar_sitemaps.py`.
4. **Acompanhar** no Search Console, 4 a 6 semanas depois de cada etapa: cliques sem a marca (buscas sem "cruz
   vermelha"), a posição das buscas de cada página principal da tabela abaixo, e se as páginas que perderam uma busca
   (a mochila em "kit 72 horas", a matrícula em "cruz vermelha cursos gratuitos", o cadastro em "como ser voluntário")
   deixaram de aparecer para ela.

## Decisões que ficam com o responsável

- **Títulos com "– Cruz Vermelha RJ"**: 39 das 40 páginas de `site/institucional.json` terminavam assim, o que a
  convenção de nome não aceita. Só perderam a assinatura os títulos que o plano já mudava (17); a troca nos outros
  espera a resposta. A matéria do hospital ("Hospital da Cruz Vermelha RJ: …") e a do Setembro Amarelo também.
- **Matrícula**: o topo novo troca a cópia literal da escola (decisão de 08/10/2026). Ver o cabeçalho da lista de
  publicação.
- **/cursos-gratuitos/**: o título volta a ter "curso gratuito", agora com "só para voluntários".
- **Ad Grants**: levar os anúncios de "kit 72 horas" da mochila para `/kit-de-emergencia/`.
- **Água-viva**: a matéria segue a IFRC e o guia `/queimaduras/` segue o Ministério da Saúde; até alinhar a matéria, o
  guia não liga para ela.
- **Links da escola no noticiário** que já existiam antes (por exemplo na matéria dos raios e na "Conhecimento também
  salva vidas"): nenhum pacote cria link novo de venda, mas os antigos ficaram como estavam.
- **Fontes que não abrem daqui** (Planalto, Coren-RJ, BVS, Carioca Digital, Alerta Rio, prefeitura.rio): abrir num
  navegador antes de importar as matérias que as citam; a fila diz quais.

## Revisão final (01/12/2026)

Três revisores independentes leram o resultado: o código do Palácio, as mudanças no site e a coerência entre pacotes e
páginas. O que provaram e foi corrigido:

- A regra de links deixava a prévia do editor do Palácio cerca de 100 ms mais lenta a cada tecla: agora lê cada trecho
  uma vez só (5 ms numa matéria de 20 mil caracteres). Também passou a tratar acento separado da letra, nome de curso
  em negrito, endereço solto no texto e formas equivalentes do endereço da página principal; a frase da Federação
  Internacional passou a ser o nome inteiro.
- O pacote do Setembro Amarelo desfazia a revisão de 25/09 (título com o nome completo e convite para o voluntariado,
  feitos direto na página): agora parte do que está no ar.
- Cinco matérias de curso diziam que o certificado é "emitido pela Cruz Vermelha Brasileira"; a matrícula e o guia
  dizem que é da escola. Os pacotes passaram a dizer "emitida pela escola, a O-CVB Filial Rio de Janeiro Ensino Ltda".
- A Campanha do Agasalho em inglês dizia que a doação é só por PIX (o português passou a dizer PIX ou cartão), e o DIH
  em espanhol usava a sigla em português (CICV em vez de CICR).

O que ficou para o responsável, porque o texto já estava assim antes e a mudança é de orientação de saúde, segurança
ou negócio:

- **Choque elétrico**: quem não sabe qual chave desligar é mandado ligar para o 192; o guia `/acidentes-em-casa/` manda
  não se aproximar e ligar 193.
- **DEA**: a matéria diz que a cartilha da Anvisa se dirige a profissionais e usuários treinados; o guia de RCP e a
  matéria do SBV dizem que qualquer pessoa pode usar. Vale uma resposta só.
- **Desmaio** aparece sem condição na lista do 192 da matéria do curso básico; a matéria do desmaio manda ligar se a
  pessoa não voltar a responder logo.
- **Convulsão** na matéria de primeiros socorros comuns: "mais de cinco minutos" e "febre alta"; o guia da febre diz
  "5 minutos ou mais" e não usa a febre como critério.
- **Links de venda antigos no noticiário**: a matéria de primeiros socorros comuns liga 4 vezes para a matrícula, e a
  "Conhecimento também salva vidas", 2 (achado C7). Nenhum pacote cria link novo de venda.
- **Turma fechada pelo WhatsApp** nas matérias da Lei Lucas e do SBV; os guias mandam para `/empresas-e-orgaos-publicos/`.
- **Título da matéria do curso de cuidador** começa por "curso de cuidador de idosos", a busca do guia novo
  `/curso-de-cuidador-de-idosos/`.
- **Traduções em inglês** de primeiros socorros e das Convenções de Genebra ganharam trechos que o original em
  português não tem (com fonte), mas o rodapé diz "Read the original".

## O que mudou nas páginas do site

### `/`

- site/index.html: description, og:description e twitter:description novas (154 caracteres): 'Cruz Vermelha Brasileira Rio de Janeiro: associação sem fins lucrativos que forma voluntários e faz campanhas. Sede na Praça da Cruz Vermelha, 10, Centro.' O título fica como está.
- site/index.html: texto do topo do plano, com o nome oficial na primeira frase e 'Não somos hospital nem pronto-socorro: em emergência, ligue 192 (SAMU) ou 193 (Corpo de Bombeiros)'. O 192 liga para gov.br/saude (SAMU 192) e o 193 para cbmerj.rj.gov.br.
- site/index.html, segundo <style>, só da home: links do topo e do cartão sublinhados, e @media (max-width: 1180px) que põe o cartão da sede abaixo dos botões entre 921 e 1180 px.
- site/index.html: no cartão 'Palácio da Cruz Vermelha', o horário das doações de roupas (segunda a sexta, das 10h às 17h) e o contato (link 'chat do site' para /#chat, contato@cruzvermelhariodejaneiro.org, resposta em até 3 dias úteis).
- site/index.html: o cartão 'Quero ser voluntário' passa a 'Cadastro aqui no site (uns dez minutos), entrevista e formação gratuita na sede. A partir de 18 anos.'
- site/faq-home.json, FAQ 'atende emergências?': entra 'Hoje não há hospital da Cruz Vermelha funcionando no Rio: o hospital funcionou no prédio da Praça da Cruz Vermelha até 1977. Veja a história do hospital da Cruz Vermelha no Rio.', com link para a matéria do hospital. Sai o endereço da primeira frase (119 palavras).
- site/faq-home.json, FAQ 'tem cursos gratuitos?': o link para /cursos-gratuitos/ passa à âncora 'Não há curso gratuito aberto ao público'. Sai 'Veja a formação de voluntários.'.
- Efeito colateral: o chat.js recebe as duas respostas novas, e o ?v= muda em todas as páginas que carregam o chat.

### `/acidentes-em-casa/`

- titulo_seo: 'Acidentes em casa: picadas, choque e onde há soro no Rio' (56)
- descricao_seo: a do plano (152)

### `/bazar/`


### `/brigada-de-incendio/`

- secoes.5: link de 'homologação no CBMERJ' para a matéria da homologação

### `/campanha-agasalho.html`

- Nada nesta lista: página feita à mão. O título novo e o 'por PIX ou cartão' estão na lista separada.

### `/canais-oficiais/`

- Nada: é página do Palácio, gravada por FTP, e o plano não pede mudança.

### `/checklist-dengue/`

- titulo_seo: 'Checklist de prevenção da dengue: 10 minutos por semana' (55)

### `/cuidador-de-idosos/`

- titulo_seo: 'Como cuidar de idoso em casa: guia do cuidador' (46 caracteres)
- secoes.3: link de 'fratura' para /noticias/suspeita-de-fratura-o-que-fazer/
- notas_internas: registro da mudança

### `/curso-de-baba/`

- secoes.7: link de 'Engasgo em bebê' para /noticias/o-que-fazer-quando-o-bebe-engasga/
- secoes.6: link de 'afogamento' para /noticias/afogamento-prevencao-e-o-que-fazer/

### `/curso-de-bombeiro-civil/`

- secoes.3: link de 'homologada pelo CBMERJ' para a matéria da homologação
- secoes.3: link de 'Curso de formação de bombeiro civil' para /noticias/curso-de-bombeiro-civil-o-que-faz-e-como-se-formar/

### `/curso-de-primeiros-socorros/`

- secoes.3: link de 'voluntariado da Cruz Vermelha' para /voluntariado/, dentro do <strong> que já existia

### `/cursos-gratuitos/`

- titulo_seo: 'Curso gratuito da Cruz Vermelha no Rio: só para voluntários' (59 caracteres; precisa do OK do responsável)
- descricao_seo (155 caracteres): 'Na Cruz Vermelha Brasileira Rio de Janeiro não há curso gratuito aberto ao público. A formação gratuita é só para voluntários: cadastro, entrevista e CBFI.'
- secoes.0: 'turmas poucas por ano' passa a 'Por isso tem seleção, e o CBFI abre só quatro vezes por ano.'
- secoes.0: link de 'curso de primeiros socorros' para /curso-de-primeiros-socorros/
- secoes.1: âncora 'veja como participar do CBFI', dentro do bloco data-cbfi; parada até haver turma nova
- perguntas.0: 'A Cruz Vermelha Brasileira Rio de Janeiro tem curso gratuito...'
- atualizado: 2026-12-01
- notas_internas: registro da mudança, com o aviso do bloco data-cbfi

### `/direito-internacional-humanitario/`

- titulo_seo: "DIH: o que é o Direito Internacional Humanitário" (48)
- descricao_seo (160): "DIH é a sigla de..."
- h1: "Direito Internacional Humanitário (DIH): o que é"
- lead novo, com a sigla no começo
- secoes.0: link em "armas e táticas proibidas"; h3 e parágrafo novos "E quando as regras são violadas?", com link em "crimes de guerra" e fonte do CICV (Perguntas frequentes)
- secoes.1: link em "quatro Convenções de Genebra" para a matéria
- atualizado 2026-12-01 e nota interna

### `/doe/`

- scripts/gerar_doe.py (@@LEAD@@): o texto do topo é o do plano: a partir de R$ 5; no cartão, dá para doar todo mês; para onde vai a doação; roupas de frio, cobertores e calçados entregues na sede, de segunda a sexta, das 10h às 17h, pela Campanha do Agasalho, com link vermelho e sublinhado para /campanha-agasalho.html.

### `/el-nino/`

- titulo_seo: 'El Niño 2026: como se preparar para o calor e a chuva' (53)
- secoes.2.html: 'Cadastre o seu CEP no 40199' ganha link para a matéria do SMS 40199, e 'Saiba como chega o alerta no celular' para a matéria do alerta

### `/emblema/`

- titulo_seo: "Símbolo da Cruz Vermelha: o que significa e quem pode usar" (58)
- descricao_seo (153): sinal de proteção, não logotipo nem sinal de hospital; o significado, os 3 emblemas e quem pode usar no Brasil
- h1: "O símbolo da Cruz Vermelha: significado, emblemas e uso"
- lead novo (abertura do plano, com "marca as equipes, os veículos e os prédios de saúde protegidos" no lugar de "quem é socorrido", mais a linha do bastão serpentário e do E003)
- secoes.0: link em "Henry Dunant" para a matéria; "dezenas de milhares" virou "cerca de 40 mil soldados mortos ou feridos", com link para o CICV (160 anos de humanidade)
- secoes.3: links em "crescente vermelho" e "cristal vermelho" para as matérias
- atualizado 2026-12-01 e nota interna

### `/empresas-e-orgaos-publicos/`

- secoes.1: link de 'atuar como bombeiro civil' para /curso-de-bombeiro-civil/

### `/en/international-humanitarian-law/`

- titulo_seo: "International Humanitarian Law (IHL): Rules and Principles" (58)
- descricao_seo nova (153)
- intertítulo: "The core principles of IHL: distinction, proportionality and precaution"
- seção nova "Treaties and customary IHL", com link "Customary international humanitarian law" para a página do CICV, que também entra nas Sources
- modificado 2026-12-01

### `/en/news/basic-first-aid-course-what-to-do-in-the-first-minutes/`

- titulo_seo: "First Aid Basics: What to Do in the First Minutes" (49)
- linha_fina (148): conferir a cena, ligar 192 ou 193, dar só o cuidado que sabe
- primeiro parágrafo trocado pela abertura em três passos (cena segura; 192 SAMU gratuito e 24 h, ou 193; viva-voz; cuidado dentro do que sabe)
- Sources: entram a diretriz da IFRC de 2020 e o CBMERJ

### `/en/news/geneva-conventions-what-they-are-and-what-they-protect/`

- titulo_seo: "Geneva Conventions in Simple Terms: the 4 Treaties Explained" (60)
- linha_fina nova (147): quatro Convenções, 12/8/1949, três Protocolos, artigo 3º comum
- link em "international humanitarian law (IHL)" para /en/international-humanitarian-law/
- pergunta frequente nova "Why was the Geneva Convention created?" (Convenção de 1864 e as ideias de Dunant, segundo o CICV), sem link novo
- Sources: entra CICV 160 anos de humanidade

### `/en/news/henry-dunant-who-was-the-founder-of-the-red-cross/`

- titulo_seo: "Henry Dunant (1828–1910): Life, Solferino and the Red Cross" (59)
- linha_fina nova (150), com as datas
- primeiro parágrafo trocado pela abertura com as datas (1828–1910, 24/6/1859, cerca de 40 mil, 1862, 17/2/1863, 1864, Nobel de 1901)
- "thousands of people were wounded" virou "some 40,000 soldiers lay dead or wounded"
- o link do CICV vai para a versão em inglês (sai "(in Portuguese)")
- links novos: "International Humanitarian Law" para /en/international-humanitarian-law/ e "founder, or father, of the Red Cross" para /en/who-founded-the-red-cross/

### `/en/news/icrc-what-is-the-international-committee-of-the-red-cross/`

- linha_fina (154): "ICRC stands for International Committee of the Red Cross, founded in Geneva in 1863..."
- link em "international humanitarian law" para /en/international-humanitarian-law/

### `/en/who-founded-the-red-cross/`

- link em "Henry Dunant" (dentro do negrito) para a notícia em inglês
- "tens of thousands of soldiers" virou "about 40,000 soldiers"
- pergunta frequente nova "Who owns the Red Cross?" (rede com o CICV, a IFRC e 191 Sociedades Nacionais; pelo princípio de independência, cada uma ajuda as autoridades do seu país no trabalho humanitário e sempre mantém a sua autonomia), já no FAQPage
- Sources: entram CICV 160 anos, Sobre o Movimento e Princípios Fundamentais
- modificado 2026-12-01

### `/equipe.html`

- Nada nesta lista: página feita à mão. O link 'forma os próprios voluntários' para /voluntariado/ está na lista separada.

### `/es/derecho-internacional-humanitario/`

- titulo_seo: "DIH: qué es el derecho internacional humanitario" (48)
- descricao_seo nova (153)
- "La respuesta corta": primeiro parágrafo com a sigla e a definição; o parágrafo antigo continua logo abaixo, agora começando por "El DIH no discute"
- intertítulo: "Los principios del DIH: distinción, proporcionalidad y precaución"
- modificado 2026-12-01

### `/escola-presencial/lei-lucas/`

- Nada: o plano só diz 'fora do mapa (C7)'.

### `/febre-em-crianca/`

- titulo_seo: 'Febre em criança: a partir de quantos graus e o que fazer' (57)
- descricao_seo: com '37,5 °C na axila' (155)
- lead: abertura que já responde (37,5 °C na axila, o que fazer em casa, para que serve o remédio, sinais para emergência ou 192)
- secoes.2.html: o intertítulo 'Remédio para febre' vira 'Febre de 38 graus: precisa dar remédio?', com a resposta da SBP, sem aspas
- atualizado: 2026-12-01

### `/guia-do-bombeiro-civil/`

- titulo_seo: 'Bombeiro civil no RJ: o passo a passo do curso ao trabalho' (58 caracteres, sem 'homologação')
- notas_internas: por que 'homologação' saiu do título

### `/guia-dos-cursos/`

- titulo_seo: 'Qual curso presencial é para você: guia dos cursos' (50 caracteres; não começa por 'curso(s) de primeiros socorros')
- notas_internas: registro da mudança

### `/historia/`

- Nada nesta lista: página feita à mão, fora dos arquivos permitidos. Os 4 links do plano estão na lista separada paginas-a-mao/home-matricula-e-outras.json.

### `/intoxicacao-alimentar/`

- secoes.0.html: 'desidratação' ganha link para a matéria da desidratação

### `/kit-de-emergencia/`

- titulo_seo: 'Kit de emergência 72 horas: lista em PDF para imprimir' (54)
- descricao_seo: 'Kit de emergência para 72 horas, como pede a Defesa Civil: a lista em PDF, 2 litros de água por pessoa por dia, primeiros socorros e quando usar a mochila.' (155)
- lead: 'o kit 72 horas que a Defesa Civil Nacional recomenda' e 'água (2 litros por pessoa, por dia)'
- secoes.3.html: a mochila deixa de ser chamada de 'kit 72 horas'; o kit 72 horas da Defesa Civil Nacional é 'o de casa, desta página'
- perguntas.2.resposta: a mesma troca
- secoes.0.html: o link 'plano familiar de emergência' vai para /plano-familiar-de-emergencia/
- atualizado: 2026-12-01

### `/kit-de-primeiros-socorros/`

- secoes.6.html: 'Sangramento forte' ganha link para /noticias/hemorragia-o-que-fazer/, e 'afogamento' para /noticias/afogamento-prevencao-e-o-que-fazer/

### `/lei-lucas-para-escolas/`

- titulo_seo: 'Lei Lucas nas escolas: o que a lei exige e kit grátis' (53 caracteres, sem 'Cruz Vermelha RJ')
- notas_internas: registro da mudança

### `/manual-de-identidade/`


### `/matricula-cursos-presenciais/`

- Pede o OK do responsável: H1, texto do topo e descrição (edições 11, 12, 13 e 22).
- scripts/gerar_matricula_presencial.py: H1 'Cursos presenciais no Centro do Rio' ('Centro do Rio' em vermelho).
- Texto do topo gerado dos dados: 'Primeiros Socorros Básico (8 horas), Suporte Básico de Vida (4 horas), Bombeiro Civil (80 horas), Cuidador de Idosos (160 horas) e outros: cursos pagos da Escola de Educação e Saúde, empresa ligada à Cruz Vermelha Brasileira Rio de Janeiro. Aulas na sede, na Praça da Cruz Vermelha, 10, Centro do Rio. Total à vista a partir de R$ 249, já com a inscrição de R$ 99. PIX ou cartão, à vista ou parcelado. Certificado da escola ao concluir os requisitos do curso.'
- Descrição (description e og:description, 159 caracteres): 'Cursos presenciais no Centro do Rio: primeiros socorros, bombeiro civil, cuidador de idosos e mais. Certificado da escola. A partir de R$ 249, com a inscrição.' O título fica como está.
- Destaque 'Formação presencial': 'Aulas práticas na sede, na Praça da Cruz Vermelha, 10, Centro do Rio.'
- FAQ do local, no HTML e no FAQPage: 'Cruz Vermelha Brasileira Rio de Janeiro'.
- 'Cruz Vermelha RJ' sai de SUSTENTA_TITULO (título da seção e nota do Investimento de cada curso, e também a nota ck-sustenta do checkout, que importa a constante), do item 05 do menu, da faixa curta (v-faixa-mini, com letter-spacing de .02em só até 380 px), do selo do rodapé (agora 'Cruz Vermelha Brasileira Rio de Janeiro', sem o 'Site da') e do título da coluna do rodapé.

### `/mochila-de-emergencia/`

- titulo_seo: 'Mochila de emergência: lista de itens para sair de casa' (55)
- descricao_seo: sem 'kit 72 horas', com 'PDF grátis' (152)
- lead: sai 'ou kit 72 horas'; entra a frase que manda para o kit 72 horas da Defesa Civil Nacional, no guia do kit de emergência (texto puro)
- secoes.3.html: o link para /kit-de-emergencia/ passa para 'kit para 72 horas da Defesa Civil Nacional'
- perguntas.0.resposta: sai 'ou kit 72 horas'
- secoes.4.html e secoes.7.html: 'plano familiar de emergência' e 'plano familiar' vão para /plano-familiar-de-emergencia/
- notas_internas: registra que 'kit 72 horas' ficou com o kit e que a mudança dos anúncios depende do responsável
- atualizado: 2026-12-01

### `/movimento-internacional/`

- secoes.0: links em "Comitê Internacional da Cruz Vermelha (CICV)" e em "Batalha de Solferino" para as matérias
- secoes.3: link em "crescente vermelho", na frase dos três emblemas
- nota interna; título, texto e data não mudam

### `/plano-de-contingencia/`

- secoes.1.html: 'mandar o CEP por SMS para o número 40199' ganha link para a matéria do SMS 40199, e 'alerta no celular' para a matéria do alerta

### `/plano-familiar-de-emergencia/`

- secoes.4.html: 'queda de luz' ganha link para /noticias/falta-de-luz-o-que-fazer/

### `/pressao-alta-e-pressao-baixa/`

- titulo_seo: 'Pressão alta ou baixa: o que fazer e quando ligar 192' (53)
- descricao_seo: com 'só a mínima alta' (148)
- lead: abertura que já responde (pressão muito alta sem sintomas, mínima de 9 ou mais, pressão baixa com tontura 'e, deitado, levante as pernas', sinais para ligar 192)
- secoes.0.html: o primeiro parágrafo fica curto, com as três fontes da abertura em link e links para #alta-na-hora e #baixa
- secoes.1.html: novo intertítulo 'A mínima, o número de baixo, está alta: o que fazer?', com a resposta da Diretriz 2025
- perguntas.6: 'Pressão alta: quando é emergência e quando ligar 192?'; a resposta ganha a frase do Ministério da Saúde sobre crises hipertensivas e dor no peito súbita
- secoes.7.html: 'Desidratação' ganha link para a matéria da desidratação
- atualizado: 2026-12-01

### `/principios-fundamentais/`

- titulo_seo: "Os 7 Princípios Fundamentais da Cruz Vermelha" (45)
- lead com os sete nomes e a 20ª Conferência Internacional da Cruz Vermelha, em Viena, 1965
- atualizado 2026-12-01 e nota interna

### `/profissao-cuidador-de-idosos/`


### `/quando-ligar-192/`

- secoes.0.html: 'choque elétrico' ganha link para a matéria do choque
- secoes.8.html: 'Afogamento' ganha link para a matéria do afogamento
- secoes.9.html: 'desmaios' ganha link para a matéria do desmaio

### `/queimaduras/`

- secoes.12.html: 'mangueira do gás dentro da validade' ganha link para /noticias/vazamento-de-gas-o-que-fazer/
- (cortado na revisão: o link da água-viva, até a matéria ser alinhada ao Ministério da Saúde)

### `/quem-somos/`

- titulo_seo: 'Quem somos | Cruz Vermelha Brasileira Rio de Janeiro' (52 caracteres)
- lead novo (66 palavras): CNPJ, sede no Palácio da Cruz Vermelha (Praça da Cruz Vermelha, 10, Centro), 'Não somos hospital e não atendemos emergências. Em emergência, ligue 192 (SAMU) ou 193 (Corpo de Bombeiros).'
- secoes.1, item 'Educação preventiva': '(192, do SAMU, ou 193, do Corpo de Bombeiros)', com link para a página do SAMU 192 no gov.br e para a Carta de Serviços do CBMERJ
- atualizado: 2026-12-01
- notas_internas: registro da mudança

### `/rcp-e-manobra-de-heimlich/`

- secoes.5.html: 'desfibrilador externo automático' ganha link para /noticias/o-que-e-dea-desfibrilador/
- secoes.4.html: 'afogamento' ganha link para a matéria do afogamento

### `/verao-seguro/`

- secoes.9.html: 'alagamento' ganha link para /noticias/o-que-fazer-em-alagamento/
- secoes.0.html: 'desidratação' ganha link para /noticias/desidratacao-sintomas-e-o-que-fazer/

### `/voluntariado/`

- titulo_seo: 'Como ser voluntário da Cruz Vermelha no Rio de Janeiro' (54 caracteres)
- descricao_seo (154 caracteres), sem 'o que diz a Lei 9.608/1998'
- lead novo (78 palavras): cadastro no formulário, dez minutos, WhatsApp para a ficha de entrevista, CBFI gratuito quatro vezes por ano, termo de adesão, não precisa ser da saúde, 18 anos ou mais e morar na cidade do Rio
- secoes.4: link de 'Lei nº 9.608, de 18 de fevereiro de 1998' para a matéria da lei do voluntariado
- secoes.2: link de 'termo de adesão ao serviço voluntário' para a matéria do termo de adesão
- secoes.2: âncora 'veja como participar do CBFI', dentro do bloco data-cbfi; parada até haver turma nova
- atualizado: 2026-12-01
- notas_internas: registro da mudança, com o aviso do bloco data-cbfi

### `/voluntariado/cadastro/`

- scripts/gerar_voluntariado_cadastro.py: title, og:title e twitter:title passam a 'Cadastro de voluntário da Cruz Vermelha no Rio' (46 caracteres).
- A pergunta 'Como você conheceu…', o texto do aceite e a linha do fim passam ao nome oficial, 'Cruz Vermelha Brasileira Rio de Janeiro'.

## O mapa de links (79 páginas principais)

A ordem é a de `LIGACOES_DE_ASSUNTO` em `lib/site/links-de-assunto.ts` do Palácio: as buscas com mais aparições primeiro (soma das aparições das buscas da página principal na amostra do Search Console). A coluna "links" é quantos links automáticos a regra cria hoje nas matérias publicadas.

| # | Página principal | Frases que viram link | Search Console da página (28 dias) | Links |
| --- | --- | --- | --- | --- |
| 1 | `/noticias/henry-dunant-quem-foi-o-fundador-da-cruz-vermelha/` | henry dunant | 1587 aparições, 8 cliques, posição 4,0 | 1 |
| 2 | `/noticias/homologacao-de-bombeiro-civil-no-cbmerj-como-funciona/` | homologação de bombeiro civil, homologada pelo cbmerj, homologação e habilitação | 2305 aparições, 45 cliques, posição 5,6 | 0 |
| 3 | `/noticias/sms-40199-como-receber-alertas-da-defesa-civil-no-rio/` | sms 40199, sms (40199) | 825 aparições, 2 cliques, posição 7,7 | 2 |
| 4 | `/curso-de-primeiros-socorros/` | cursos de primeiros socorros, curso de primeiros socorros | sem dados (guia novo ou sem aparições) | 5 |
| 5 | `/noticias/hospital-da-cruz-vermelha-no-rio-de-janeiro-a-historia/` | hospital da cruz vermelha no rio | 464 aparições, 11 cliques, posição 5,4 | 0 |
| 6 | `/noticias/curso-de-suporte-basico-de-vida-o-que-e-e-quem-deveria-fazer/` | curso de suporte básico de vida, suporte básico de vida, sbv | 2057 aparições, 11 cliques, posição 7,7 | 1 |
| 7 | `/noticias/batalha-de-solferino-a-origem-da-cruz-vermelha/` | batalha de solferino | 688 aparições, 12 cliques, posição 8,2 | 1 |
| 8 | `/noticias/curso-de-coleta-de-sangue-quem-pode-coletar-e-como-se-capacitar/` | curso de coleta de sangue, quem pode coletar sangue | 1428 aparições, 54 cliques, posição 5,3 | 0 |
| 9 | `/noticias/lei-do-voluntariado-o-que-diz-a-lei-9608/` | lei do voluntariado, lei nº 9.608/1998, lei 9.608/1998 | 1210 aparições, 9 cliques, posição 6,4 | 2 |
| 10 | `/curso-de-bombeiro-civil/` | curso de bombeiro civil, profissão de bombeiro civil | sem dados (guia novo ou sem aparições) | 5 |
| 11 | `/como-ser-socorrista/` | curso de socorrista, curso de aph, socorrista profissional | sem dados (guia novo ou sem aparições) | 1 |
| 12 | `/cursos-gratuitos/` | formações internas dos voluntários | 657 aparições, 28 cliques, posição 6,9 | 1 |
| 13 | `/voluntariado/` | voluntariado na cruz vermelha brasileira rio de janeiro, voluntariado da cruz vermelha brasileira rio de janeiro, ser voluntário da cruz vermelha | 603 aparições, 40 cliques, posição 8,9 | 0 |
| 14 | `/noticias/alerta-da-defesa-civil-no-celular-como-funciona-no-rio/` | alerta da defesa civil no celular, cell broadcast, defesa civil alerta | 699 aparições, 4 cliques, posição 8,3 | 1 |
| 15 | `/kit-de-emergencia/` | kit de emergência, kit 72 horas, kit com água potável | 1901 aparições, 75 cliques, posição 6,4 | 1 |
| 16 | `/noticias/o-que-fazer-quando-alguem-desmaia/` | o que fazer quando alguém desmaia, desmaios, desmaio inesperado | 2820 aparições, 9 cliques, posição 8,2 | 4 |
| 17 | `/lei-lucas-para-escolas/` | lei lucas | 251 aparições, 5 cliques, posição 6,0 | 8 |
| 18 | `/noticias/convencoes-de-genebra-o-que-sao-e-o-que-protegem/` | convenções de genebra | 333 aparições, 1 cliques, posição 10,4 | 3 |
| 19 | `/noticias/picada-de-escorpiao-o-que-fazer/` | picada de escorpião | 641 aparições, 3 cliques, posição 11,5 | 0 |
| 20 | `/noticias/bombeiro-civil-ou-brigadista-qual-a-diferenca/` | diferença entre bombeiro civil e brigadista, bombeiro civil e brigadista, bombeiro civil ou brigadista | 593 aparições, 2 cliques, posição 6,8 | 0 |
| 21 | `/direito-internacional-humanitario/` | direito internacional humanitário | 281 aparições, 0 cliques, posição 11,1 | 2 |
| 22 | `/noticias/curso-de-bombeiro-civil-o-que-faz-e-como-se-formar/` | curso de formação de bombeiro civil | 1789 aparições, 12 cliques, posição 8,1 | 0 |
| 23 | `/noticias/diferenca-entre-enchente-inundacao-e-alagamento/` | enchente, inundação e alagamento | 493 aparições, 0 cliques, posição 7,7 | 0 |
| 24 | `/noticias/choque-eletrico-o-que-fazer/` | choque elétrico, choques elétricos | 729 aparições, 0 cliques, posição 7,8 | 2 |
| 25 | `/noticias/curso-de-puncao-venosa-para-quem-e-e-o-que-aprofunda/` | curso de punção venosa | 225 aparições, 13 cliques, posição 8,7 | 0 |
| 26 | `/noticias/o-que-e-crime-de-guerra/` | crime de guerra, crimes de guerra | 188 aparições, 0 cliques, posição 7,2 | 1 |
| 27 | `/noticias/picada-de-cobra-o-que-fazer/` | picada de cobra, picadas de cobra, jararaca | 781 aparições, 1 cliques, posição 7,7 | 0 |
| 28 | `/emblema/` | emblema da cruz vermelha | 1824 aparições, 7 cliques, posição 6,8 | 0 |
| 29 | `/noticias/falta-de-luz-o-que-fazer/` | falta de luz, queda de energia, queda de luz | 1026 aparições, 0 cliques, posição 7,7 | 0 |
| 30 | `/mochila-de-emergencia/` | mochila de emergência | 600 aparições, 14 cliques, posição 8,1 | 0 |
| 31 | `/curso-de-cuidador-de-idosos/` | curso de cuidador de idosos | sem dados (guia novo ou sem aparições) | 8 |
| 32 | `/noticias/cicv-o-que-e-o-comite-internacional-da-cruz-vermelha/` | comitê internacional da cruz vermelha | 295 aparições, 1 cliques, posição 9,1 | 3 |
| 33 | `/noticias/o-que-e-dea-desfibrilador/` | desfibrilador externo automático, como usar o dea, desfibrilador automático | 222 aparições, 0 cliques, posição 7,5 | 5 |
| 34 | `/cbfi/` | cbfi | sem dados (guia novo ou sem aparições) | 3 |
| 35 | `/noticias/suspeita-de-fratura-o-que-fazer/` | suspeita de fratura, fratura | 1376 aparições, 4 cliques, posição 5,2 | 0 |
| 36 | `/noticias/estagios-operacionais-do-rio-o-que-significa-cada-nivel/` | estágios operacionais, estágio operacional | 312 aparições, 2 cliques, posição 5,2 | 0 |
| 37 | `/noticias/o-que-fazer-ao-presenciar-um-acidente/` | presenciar um acidente, acidentes com vítimas | 232 aparições, 1 cliques, posição 5,1 | 0 |
| 38 | `/pressao-alta-e-pressao-baixa/` | pressão alta, pressão baixa, queda da pressão arterial | 573 aparições, 0 cliques, posição 7,3 | 1 |
| 39 | `/noticias/voluntario-recebe-salario-o-que-diz-a-lei/` | voluntário recebe salário, voluntário não recebe salário, atividade não remunerada | 1176 aparições, 10 cliques, posição 4,1 | 6 |
| 40 | `/noticias/escola-de-enfermagem-da-cruz-vermelha-no-rio-a-historia/` | escola de enfermagem da cruz vermelha | sem dados (guia novo ou sem aparições) | 0 |
| 41 | `/noticias/termo-de-adesao-de-voluntario-o-que-e-e-o-que-deve-ter/` | termo de adesão ao serviço voluntário | 444 aparições, 10 cliques, posição 5,0 | 0 |
| 42 | `/noticias/omissao-de-socorro-o-que-diz-a-lei/` | omissão de socorro | 853 aparições, 6 cliques, posição 5,9 | 2 |
| 43 | `/guia-do-bombeiro-civil/` | bombeiro civil no rio de janeiro | sem dados (guia novo ou sem aparições) | 0 |
| 44 | `/historia/` | história da cruz vermelha brasileira, história da filial | 599 aparições, 15 cliques, posição 8,1 | 0 |
| 45 | `/noticias/como-se-proteger-de-raios-em-casa-e-na-rua/` | se proteger de raios, ventos fortes ou raios | 664 aparições, 7 cliques, posição 6,1 | 2 |
| 46 | `/noticias/curso-de-primeiros-socorros-lei-lucas-o-que-a-lei-exige-das-escolas/` | curso de primeiros socorros da lei lucas, curso de primeiros socorros lei lucas, curso de primeiros socorros – lei lucas, curso da lei lucas | 475 aparições, 7 cliques, posição 7,5 | 0 |
| 47 | `/checklist-dengue/` | prevenção da dengue, checklist contra a dengue | sem dados (guia novo ou sem aparições) | 1 |
| 48 | `/febre-em-crianca/` | febre em criança, convulsão febril, a febre pode causar convulsão, a febre pode provocar crises | 289 aparições, 0 cliques, posição 10,2 | 2 |
| 49 | `/noticias/cristal-vermelho-o-terceiro-emblema-do-movimento/` | cristal vermelho | sem dados (guia novo ou sem aparições) | 2 |
| 50 | `/noticias/quem-pode-ministrar-o-curso-de-primeiros-socorros-da-lei-lucas/` | quem pode ministrar o curso de primeiros socorros, quem pode ministrar o curso da lei lucas | 543 aparições, 23 cliques, posição 3,4 | 0 |
| 51 | `/noticias/sirene-da-defesa-civil-o-que-fazer-quando-toca/` | sirene da defesa civil, sirenes em comunidades, sirenes ligadas a pluviômetros, sirene de desocupação | sem dados (guia novo ou sem aparições) | 1 |
| 52 | `/noticias/picada-de-abelha-o-que-fazer/` | picada de abelha | sem dados (guia novo ou sem aparições) | 0 |
| 53 | `/noticias/o-que-fazer-em-alagamento/` | o que fazer em alagamento, áreas alagadas, ruas alagadas, rua alagada | 331 aparições, 2 cliques, posição 6,4 | 3 |
| 54 | `/noticias/cadeia-de-sobrevivencia-o-que-e/` | cadeia de sobrevivência | sem dados (guia novo ou sem aparições) | 0 |
| 55 | `/noticias/queimadura-de-agua-viva-o-que-fazer/` | queimadura de água-viva, água-viva | 264 aparições, 1 cliques, posição 7,7 | 0 |
| 56 | `/noticias/protocolos-adicionais-as-convencoes-de-genebra/` | protocolos adicionais às convenções de genebra, seus protocolos adicionais, protocolo adicional iii | sem dados (guia novo ou sem aparições) | 2 |
| 57 | `/noticias/vendaval-o-que-fazer/` | vendaval | sem dados (guia novo ou sem aparições) | 0 |
| 58 | `/noticias/engasgo-em-adulto-o-que-fazer/` | engasgo em adulto | sem dados (guia novo ou sem aparições) | 0 |
| 59 | `/noticias/desidratacao-sintomas-e-o-que-fazer/` | desidratação | sem dados (guia novo ou sem aparições) | 2 |
| 60 | `/noticias/sinais-de-infarto-o-que-nao-ignorar/` | sinais de infarto, suspeita de infarto | 304 aparições, 0 cliques, posição 5,6 | 0 |
| 61 | `/noticias/probabilidade-de-escorregamento-como-ler/` | probabilidades de ocorrência de escorregamentos | sem dados (guia novo ou sem aparições) | 1 |
| 62 | `/noticias/o-que-fazer-quando-o-bebe-engasga/` | engasgo em bebê, bebê engasga | sem dados (guia novo ou sem aparições) | 0 |
| 63 | `/noticias/insolacao-sintomas-e-o-que-fazer/` | insolação, golpe de calor | sem dados (guia novo ou sem aparições) | 1 |
| 64 | `/principios-fundamentais/` | princípios fundamentais | 566 aparições, 6 cliques, posição 6,2 | 14 |
| 65 | `/noticias/federacao-internacional-da-cruz-vermelha-o-que-e/` | federação internacional das sociedades da cruz vermelha | sem dados (guia novo ou sem aparições) | 4 |
| 66 | `/noticias/sinais-de-avc-como-reconhecer-e-quando-ligar-192/` | suspeita de avc, sinais de avc, acidente vascular cerebral | 299 aparições, 1 cliques, posição 5,8 | 4 |
| 67 | `/noticias/curso-de-primeiros-socorros-basico-para-o-dia-a-dia-em-casa/` | curso de primeiros socorros básico | 286 aparições, 9 cliques, posição 9,3 | 1 |
| 68 | `/brigada-de-incendio/` | brigada de incêndio, brigadas de incêndio, curso de brigadista | sem dados (guia novo ou sem aparições) | 4 |
| 69 | `/profissao-cuidador-de-idosos/` | profissão de cuidador de idosos | sem dados (guia novo ou sem aparições) | 0 |
| 70 | `/curso-de-baba/` | curso de babá | sem dados (guia novo ou sem aparições) | 0 |
| 71 | `/plano-familiar-de-emergencia/` | plano familiar de emergência | sem dados (guia novo ou sem aparições) | 1 |
| 72 | `/noticias/sinais-de-deslizamento-de-terra/` | sinais de deslizamento, deslizamento de terra, deslizamentos de terra | sem dados (guia novo ou sem aparições) | 2 |
| 73 | `/verao-seguro/` | verão seguro | sem dados (guia novo ou sem aparições) | 0 |
| 74 | `/queimaduras/` | queimaduras, queimadura | sem dados (guia novo ou sem aparições) | 5 |
| 75 | `/rcp-e-manobra-de-heimlich/` | reanimação cardiopulmonar, compressões no peito, manobras de desobstrução, manobra de heimlich, massagem cardíaca | sem dados (guia novo ou sem aparições) | 4 |
| 76 | `/quando-ligar-192/` | quando ligar para o 192, quando ligar 192, quando chamar o samu | sem dados (guia novo ou sem aparições) | 0 |
| 77 | `/intoxicacao-alimentar/` | intoxicação alimentar | sem dados (guia novo ou sem aparições) | 0 |
| 78 | `/noticias/afogamento-prevencao-e-o-que-fazer/` | afogamento, afogamentos | sem dados (guia novo ou sem aparições) | 0 |
| 79 | `/noticias/hemorragia-o-que-fazer/` | controle de hemorragias, sangramento grave, sangramento forte | sem dados (guia novo ou sem aparições) | 2 |

## Por que cada página principal

Texto dos planos revisados (um planejador e um revisor cético por assunto). Os números são do Search Console de 31/10 a 27/11/2026; a amostra por busca esconde as buscas raras, então soma menos que a página.

### `/noticias/henry-dunant-quem-foi-o-fundador-da-cruz-vermelha/`

- **Busca:** henry dunant. 1.587 aparições, 8 cliques, posição 4,0. "Henry dunant" tem 426 aparições na posição 1,6, "henri dunant" tem 321 na 3,2, "fundador da cruz vermelha" tem 38 na 6,4 e "quem fundou a cruz vermelha", 25 na 5,8. Só a matéria de Solferino liga para ela. /emblema/, /historia/, /movimento-internacional/ e a matéria do CICV citam Dunant sem link. "Fundador da cruz vermelha" fica fora do link automático porque pegaria "fundador da Cruz Vermelha Brasileira" na matéria de Oswaldo Cruz.
  - Concorrente `/historia/`: Ligar "Henri Dunant" para a principal.
  - Concorrente `/emblema/`: Ligar "Henry Dunant" para a principal.

### `/noticias/homologacao-de-bombeiro-civil-no-cbmerj-como-funciona/`

- **Busca:** homologação bombeiro civil. É a página que o Google já mostra: 2.305 aparições, 45 cliques, posição 5,6. Só 'homologação bombeiro civil' teve 477 aparições (posição 5,2, 12 cliques), e as 23 buscas de homologação, CBMERJ, consulta e credenciamento somam 1.019 aparições na amostra dela. O /guia-do-bombeiro-civil/ aparece para as mesmas buscas (24 aparições, posição 6,2, 0 clique). Hoje as frases só aparecem em matérias que já ligam para ela; servem às matérias novas.
  - Concorrente `/guia-do-bombeiro-civil/`: Fica com o passo a passo no Rio (do curso ao trabalho), com título sem 'homologação' (ver atualizar). Já liga para a matéria: manter.
  - Concorrente `/curso-de-bombeiro-civil/`: Ligar 'homologada pelo CBMERJ' para a matéria (ver links).

### `/noticias/sms-40199-como-receber-alertas-da-defesa-civil-no-rio/`

- **Busca:** sms 40199. 825 aparições, 2 cliques, posição 7,7. As buscas: 'ai40199' 263, '40199' 51, '40199 cep' 33, 'sms 40199' 25 (o único clique), 'cep 40199' 20, '40199 como cadastrar' 11. Há disputa: '40199 defesa civil' dá 70 aparições à matéria do alerta no celular (posição 8,1) e só 3 a esta; 'sms 40199 defesa civil' fica 6 a 5. 'sms 40199' aparece em 6 outras matérias (no vendaval, só nas fontes) e 'sms (40199)' em 4. Viram link só no alagamento e no vendaval, as únicas que ainda não ligam para ela. /el-nino/ e /plano-de-contingencia/ citam o 40199 sem link (ver links).
  - Concorrente `/noticias/alerta-da-defesa-civil-no-celular-como-funciona-no-rio/`: Tirar 'onde fica o SMS 40199' da linha fina. Manter a seção 'E o SMS 40199?' curta, com o link que já existe, e deixar o 40199 para a matéria do SMS.

### `/curso-de-primeiros-socorros/`

- **Busca:** curso de primeiros socorros. Guia novo de 27/11, feito para essa busca e com campanha no Ad Grants. Hoje a busca cai na matrícula (278 aparições, posição 6,1, 16 cliques), que não entra no mapa. As formas sem 'rj' e sem a marca ('curso de primeiros socorros', 'curso primeiros socorros', 'cursos de primeiros socorros' e variações) somam 451 aparições no site, posição 6,4, 30 cliques, quase todas na matrícula. O mapa usa só o plural: no singular, a frase quase sempre é o nome de um curso da escola ('Básico', 'Lei Lucas'). As duas frases genéricas no singular entram como link manual.
  - Concorrente `/matricula-cursos-presenciais/`: Fica com 'curso de primeiros socorros rj' e com quem quer se matricular; fora do mapa automático (C7). O guia já liga para ela. Risco: hoje é a matrícula que leva os cliques da busca sem 'rj'; acompanhar no Search Console se o guia toma o lugar dela.
  - Concorrente `/noticias/curso-de-primeiros-socorros-basico-para-o-dia-a-dia-em-casa/`: Aparece na posição 8,4 para a busca (23 aparições); ganha título novo, com 'básico' e sem o nome curto.
  - Concorrente `/guia-dos-cursos/`: Catálogo da escola. Já liga para o guia no bloco 'Mais guias gratuitos': nenhum link novo.
  - Concorrente `/cursos-gratuitos/`: Fica com 'curso primeiros socorros rj gratuito', em que é a primeira página do site (posição 8,4). O guia trata do curso gratuito fora da filial e já liga para ela.
- **Busca:** curso de primeiros socorros. Hoje quem aparece é a matrícula: 278 aparições na posição 6,1 e 16 cliques (5,8%). Atrás vêm a matéria do curso básico (23 na 8,4) e a home (11 na 6,0). O guia de 27/11 foi feito para essa busca e também para "curso de primeiros socorros gratuito" (notas internas do guia). Ele vale para qualquer cidade, recebe a campanha do Ad Grants e liga para a matrícula. Como as matérias não podem ligar para a matrícula (C7), o guia é a página principal do mapa, e a matrícula fica com a busca local e de compra. As buscas "gratuito" sem marca ("curso primeiros socorros rj gratuito": 9 aparições na 8,4, em /cursos-gratuitos/) também ficam com o guia, que diz onde há formação gratuita de verdade e liga para /cursos-gratuitos/. A frase "curso de primeiros socorros" aparece em 33 matérias publicadas, e nenhuma liga para o guia. Mas em quase todas a primeira ocorrência já é texto de outro link (para a matéria do curso básico ou para a escola). O módulo lib/site/links-de-assunto.ts pula esses casos, além de negrito, itálico, intertítulo, citação e imagem. Fora disso sobram 14 matérias. Em 10 delas a frase é o começo do nome de um curso ("o curso de Primeiros Socorros Básico da Escola", "… Lei Lucas"). O módulo precisa pular a ocorrência quando a palavra seguinte começa com maiúscula, senão o link sai partido no meio do nome. Ficam 4 ocorrências comuns (criança bateu a cabeça, desidratação, curso infantil, curso on-line). "cursos de primeiros socorros" soma mais 3 (matéria do curso básico, sinais de AVC, curso infantil). A 4ª está numa citação da Lei Lucas em itálico, que o módulo já pula.
  - Concorrente `/matricula-cursos-presenciais/`: Não pôr "curso de primeiros socorros" no título (fica "Cursos presenciais | ..."). A abertura nova cita "Primeiros socorros (8 horas)" e o Centro do Rio, para a página ficar com a busca local e de compra.
  - Concorrente `/noticias/curso-de-primeiros-socorros-basico-para-o-dia-a-dia-em-casa/`: Ligar para o guia com "cursos de primeiros socorros" ("Ao comparar cursos de primeiros socorros, confira:"; ver links). Manter o foco no curso básico para o dia a dia. A frase singular, nessa matéria, só aparece em link ou no nome do curso.
  - Concorrente `/guia-dos-cursos/`: Diferenciar: é o guia de qual curso da escola fazer, mas o título começa com a mesma busca do guia novo ("Guia dos cursos de primeiros socorros"). O título novo deve dizer o foco real (qual curso presencial é para você), sem começar por "curso(s) de primeiros socorros".
  - Concorrente `/cursos-gratuitos/`: Fica com a pergunta da marca ("cruz vermelha cursos gratuitos"). O guia já liga para ela com "Cursos gratuitos", e a pergunta da página continua com "aberto ao público".

### `/noticias/hospital-da-cruz-vermelha-no-rio-de-janeiro-a-historia/`

- **Busca:** hospital da cruz vermelha rj. São 414 aparições no grupo. A home aparece na posição 1 a 2 (188 aparições) e leva só 8 cliques, porque não responde: "hospital cruz vermelha rj" tem 66 aparições e 4 cliques; "hospital da cruz vermelha rj", 57 e 1. A matéria foi feita para a busca e abre com a resposta: hoje não há hospital da Cruz Vermelha funcionando no Rio; ele encerrou as atividades em 1977; em urgência, ligue 192 ou 193. Ela aparece na posição 2,8 a 4,4 (161 aparições, 5 cliques). A home continua primeira por ser a marca. Por isso ela responde no alto e manda para a matéria, e a matéria é a principal do mapa. /historia/ já liga para ela. A frase do mapa é "hospital da cruz vermelha no rio", e não a forma curta, que ligaria um hospital da Cruz Vermelha de outro lugar (Gaza, Curitiba) à história do Rio. Ela aparece em 3 matérias publicadas: as outras duas já ligam, e a terceira é a própria matéria.
  - Concorrente `/`: Manter o título. Responder no alto ("não somos hospital nem pronto-socorro: 192 ou 193"). Na FAQ "atende emergências?", citar o hospital que funcionou até 1977, com link para a matéria.
  - Concorrente `/historia/`: Manter: já liga para a matéria.
  - Concorrente `/quem-somos/`: A abertura nova diz que a filial não é hospital (hoje a página fica na posição 36,6).
- **Busca:** hospital da cruz vermelha rj. 464 aparições, 11 cliques, posição 5,4. É a primeira para todas essas buscas (posições 2,8 a 4,4). /historia/ aparece entre 11,5 e 12,2 e /quem-somos/ entre 36 e 38. /historia/ já liga para ela, e as outras duas matérias que dizem "hospital da Cruz Vermelha" (escola de enfermagem e gripe espanhola) também. A frase fica fora do link automático porque pode nomear hospitais da Cruz Vermelha de outras cidades.
  - Concorrente `/historia/`: Já liga para a principal; nada a fazer.

### `/noticias/curso-de-suporte-basico-de-vida-o-que-e-e-quem-deveria-fazer/`

- **Busca:** o que significa sbv. 2.057 aparições, 11 cliques (0,5%), posição 7,7. As 21 buscas de significado somam 484 aparições na posição 8,4 e 1 clique. É a única página em português do site para 'sbv' (a versão em inglês fica perto da posição 47; a página da escola, entre 47 e 50 para 'curso suporte básico de vida'). Onze matérias já ligam para ela, e o mapa acrescenta a da cadeia de sobrevivência.

### `/noticias/batalha-de-solferino-a-origem-da-cruz-vermelha/`

- **Busca:** batalha de solferino. 688 aparições, 12 cliques, posição 8,2. "Batalha de solferino" tem 159 aparições na posição 8,8, "solferino" tem 60 na 12,2 e "batalha de solferino 1859", 30 na 8,9. A matéria do Dunant aparece para "batalha de solferino" e não liga para esta; a do CICV também não. Só a matéria das Convenções liga para ela.
  - Concorrente `/noticias/henry-dunant-quem-foi-o-fundador-da-cruz-vermelha/`: Ligar "Batalha de Solferino" para a principal.

### `/noticias/curso-de-coleta-de-sangue-quem-pode-coletar-e-como-se-capacitar/`

- **Busca:** curso de coleta de sangue. 1.428 aparições, 54 cliques (3,8%), posição 5,3. As buscas de coleta somam 278 aparições na posição 7,2, com 16 cliques. Nenhuma outra página do site disputa as buscas de curso de coleta. A matéria já recebe links da punção venosa, do acesso venoso e do guia dos cursos.
  - Concorrente `/noticias/curso-de-puncao-venosa-para-quem-e-e-o-que-aprofunda/`: Aparece para buscas de coleta e punção (11 aparições, posição 19) e já liga para a coleta: manter.

### `/noticias/lei-do-voluntariado-o-que-diz-a-lei-9608/`

- **Busca:** lei do voluntariado. É a página que o Google já mostra: 1.210 aparições, 9 cliques, posição 6,4. "Lei do voluntariado" tem 96 aparições na posição 10,0, "lei nº 9.608/1998" tem 47 na 9,9 e "lei 9.608/1998", 22 na 9,7. A matéria do salário também aparece para "lei do voluntariado" (posição 29) e para "lei do trabalho voluntário" (23,5). /voluntariado/ tem uma seção sobre a lei e não liga para a matéria. Cinco matérias de voluntariado já ligam para ela. Sem link, sobra a de "depois dos 60", e na de benefícios a lei só aparece como link para o Planalto.
  - Concorrente `/noticias/voluntario-recebe-salario-o-que-diz-a-lei/`: Manter o foco em salário e ressarcimento. Ela já liga para a principal com "lei do voluntariado".
  - Concorrente `/voluntariado/`: Ligar "Lei nº 9.608, de 18 de fevereiro de 1998" para a principal e manter o foco em como ser voluntário. Tirar "o que diz a Lei 9.608/1998" da descrição (ver atualizar).

### `/curso-de-bombeiro-civil/`

- **Busca:** curso de bombeiro civil. Guia novo de 27/11, feito para essa busca e com campanha no Ad Grants. As buscas de curso de bombeiro civil somam 316 aparições no site (posição 9,4, 6 cliques); a forma exata, 76 (posição 12,2, os 3 cliques na home). A matéria antiga, de título quase igual ao do guia, fica perto da posição 20 nessas buscas, sem clique, e perto da 10 para 'bombeiro civil o que faz'. O guia passa a receber 7 links de matérias: 4 automáticos e 3 trocas de destino.
  - Concorrente `/noticias/curso-de-bombeiro-civil-o-que-faz-e-como-se-formar/`: Passa a mirar 'quanto tempo dura o curso de bombeiro civil no RJ' (título novo) e liga para o guia logo depois da abertura. Os 5 links 'Para saber tudo sobre a formação, leia...' que outras matérias dão a ela com o título antigo ('o que faz e como se formar') ficam como estão nesta rodada; acompanhar no Search Console.
  - Concorrente `/guia-do-bombeiro-civil/`: Fica com o caminho no Rio. Já liga para o guia no bloco 'Mais guias gratuitos': nenhum link novo.
  - Concorrente `/`: A home aparece na posição 1,1 para 'curso de bombeiro civil' (27 aparições, 3 cliques), provavelmente pelo resultado local. Não mexer.

### `/como-ser-socorrista/`

- **Busca:** curso de socorrista. Guia novo de 27/11, feito para essa busca. As buscas de curso de socorrista e de APH somam cerca de 280 aparições: 182 na matrícula (posição 9,1, 14 cliques), que fica fora do mapa; 55 na home; e 29 na matéria 'Curso de socorrista' (posição 32,8, 0 clique). A escola não tem curso de APH. O guia diz isso e mostra os quatro caminhos para trabalhar na área.
  - Concorrente `/noticias/curso-de-socorrista-o-que-e-e-o-que-um-curso-livre-ensina/`: Passa a mirar 'o que é socorrista' e 'socorrista leigo' (posição 2,8). O link automático em 'curso de APH', no 1º parágrafo, leva ao guia.
  - Concorrente `/matricula-cursos-presenciais/`: Fora do mapa (C7).

### `/cursos-gratuitos/`

- **Busca:** cruz vermelha cursos gratuitos. As buscas com 'gratuito' somam 220 aparições: 90 na matrícula (posição 4,7, 11 cliques), 78 nesta página (5,1, 4 cliques) e 36 na home. Para 'cruz vermelha rj cursos gratuitos', a matrícula aparece antes (posição 1,7 contra 5,7). A resposta correta está aqui, e esta é a página feita para a pergunta: não há curso gratuito aberto ao público, só a formação de voluntários. Fica sem frases no mapa: elas não aparecem no texto das matérias, e os links vêm dos guias.
  - Concorrente `/matricula-cursos-presenciais/`: Fica para quem quer o curso pago; fora do mapa (C7).
- **Busca:** cruz vermelha cursos gratuitos. É a página que responde de verdade: não há curso gratuito aberto ao público, e a formação gratuita é só para voluntários. Mas o título ("Formação de voluntários – Cruz Vermelha RJ") não tem a busca. Em "cruz vermelha rj cursos gratuitos" (96 aparições), a matrícula fica na 1,7 com 7 cliques, e esta página na 5,7 com 1. Em "cruz vermelha cursos gratuitos" (57), esta fica na 3,2 com 3 cliques, e a matrícula na 2,9 com 1. A matrícula não pode dar essa resposta, porque a trava de vocabulário dela proíbe "voluntariado". As buscas "gratuito" sem a marca ("curso primeiros socorros rj gratuito", "curso gratuito de primeiros socorros presencial") ficam com o guia /curso-de-primeiros-socorros/, para as duas páginas não disputarem. Nas matérias, a única frase que leva a este assunto é "formações internas dos voluntários" (1 matéria, sem link). "curso gratuito" não aparece em nenhuma.
  - Concorrente `/matricula-cursos-presenciais/`: Não disputar: sem "gratuito" no título, na descrição e na abertura.
  - Concorrente `/`: Na FAQ "tem cursos gratuitos?", o link para /cursos-gratuitos/ passa a ter a âncora "Não há curso gratuito aberto ao público" (hoje é "formação de voluntários").
  - Concorrente `/curso-de-primeiros-socorros/`: Fica com "curso de primeiros socorros gratuito" sem marca. A pergunta dele "A Cruz Vermelha tem curso de primeiros socorros gratuito?" continua mandando para /cursos-gratuitos/ ("Cursos gratuitos").

### `/voluntariado/`

- **Busca:** como ser voluntário na cruz vermelha. /voluntariado/ é a página feita para a busca, com o passo a passo, e é a que o Google mostra primeiro ("como ser voluntário na cruz vermelha": posição 3,5, contra 4,7 do cadastro). No total, 603 aparições na posição 8,9 e 40 cliques (6,6%), e 28 matérias já ligam para ela. Mas as buscas se espalham por quatro páginas. "voluntário cruz vermelha" (17 aparições): home na 2,3, cadastro na 3,8, /cursos-gratuitos/ na 3,0 e /voluntariado/ na 1,0. "cruz vermelha voluntariado" (12): home na 4,3, cadastro na 6,7 e /voluntariado/ na 4,5. O cadastro tem 337 aparições na 6,0 e recebe o botão "Seja voluntário" de 43 páginas. As três frases do mapa aparecem em matérias publicadas (18, 10 e 1). Hoje todas estão em matérias que já ligam, então servem para as próximas. "ser voluntário da cruz vermelha" só aparece dentro de pergunta em negrito, que o módulo pula. As buscas genéricas ("voluntariado rio de janeiro", "quero ser voluntário") ficam fora: são de quem procura qualquer ONG.
  - Concorrente `/voluntariado/cadastro/`: Diferenciar: título "Cadastro de voluntário da Cruz Vermelha no Rio" (cadastro e inscrição). A página continua ligando para /voluntariado/ com "Conheça o programa de voluntariado". O botão "Seja voluntário" continua levando ao cadastro, porque é a ação.
  - Concorrente `/`: Manter: já liga para /voluntariado/ ("página do voluntariado", "Como funciona o voluntariado").
  - Concorrente `/cursos-gratuitos/`: Manter o foco em "curso gratuito". Já liga para /voluntariado/.
- **Busca:** como ser voluntário da cruz vermelha. 603 aparições, 40 cliques, posição 8,9: é a página de melhor CTR do assunto (6,6%). Para "red cross volunteer", /voluntariado/cadastro/ (337 aparições, 19 cliques, posição 6,0) aparece na 1,9 e esta na 2,1. Para "voluntário cruz vermelha", /cursos-gratuitos/ aparece na 3,0. As matérias e o convite do fim da matéria já ligam para cá. As frases abaixo aparecem em 28 matérias, todas já com link, e servem para as próximas.
  - Concorrente `/voluntariado/cadastro/`: Fica como a página do formulário, sem repetir o texto explicativo da principal. Já liga para cá ("Conheça o programa de voluntariado"). O título ainda usa "Cruz Vermelha RJ": trocar por "Cadastro de voluntário da Cruz Vermelha no Rio" na constante TITULO de scripts/gerar_voluntariado_cadastro.py e gerar de novo.
  - Concorrente `/cursos-gratuitos/`: Fica com "cursos gratuitos" e "formação de voluntários"; já liga para cá.

### `/noticias/alerta-da-defesa-civil-no-celular-como-funciona-no-rio/`

- **Busca:** alerta da defesa civil no celular. 699 aparições, 4 cliques, posição 8,3. 'alerta defesa civil rj hoje celular' teve 128 aparições (posição 9,5), e 'alerta da defesa civil pelo celular', 18. Há também 'recebi um alerta…', 'é verdade o alerta…' e 'eu não recebi'. Quem busca acabou de receber o alerta, ou não recebeu. 'alerta da defesa civil no celular' aparece em 6 outras matérias, todas já com link. 'cell broadcast' vira link no deslizamento. 'defesa civil alerta' é o nome oficial do serviço e aparece no /el-nino/ e no guia do plano familiar (que já liga para ela). O link do alagamento ('aviso por celular') é feito à mão: a frase é genérica demais para a regra automática.
  - Concorrente `/noticias/sms-40199-como-receber-alertas-da-defesa-civil-no-rio/`: Já liga para o alerta com 'alerta da Defesa Civil no celular' e explica que são canais diferentes: manter.

### `/kit-de-emergencia/`

- **Busca:** kit de emergência 72 horas. É a página do assunto com mais aparições e com quase todos os cliques: 1.901 aparições, 75 cliques (3,9%), posição 6,4. O Google já a mostra primeiro para 'lista kit emergencia 72 horas' (posição 3,7) e para as buscas com 'defesa civil' e 'cruz vermelha' (20 das 99 buscas da amostra têm 'defesa civil'). Mas 'kit 72 horas' (64 aparições, posição 9,6), 'kit 72 horas defesa civil' (8 contra 3), 'kit emergencia 72 horas' (6 contra 1) e 'o que ter no kit 72 horas' (5 contra 1) caem na mochila, porque o título dela diz 'kit 72h'. As duas páginas dizem que o kit para 72 horas da Defesa Civil Nacional é o de casa, por isso a principal é esta. Nas 6 matérias que têm a caixa do kit, o convite do fim não aparece (conviteDaMateria em lib/site/convites-da-materia.ts) e o link da caixa para o guia fica escondido (hidden) até o pedido. Sobra o link no texto. Das frases abaixo, só 'kit com água potável' aparece hoje numa matéria (o alagamento). 'kit de emergência' e 'kit 72 horas' aparecem só em páginas do site e valem para as próximas matérias.
  - Concorrente `/mochila-de-emergencia/`: Tirar 'kit 72h' do título e 'kit 72 horas' da descrição, do lead e da pergunta frequente 'O que é a mochila de emergência?'. No trecho 'Mochila ou kit de casa?', fazer de 'kit para 72 horas da Defesa Civil Nacional' o link para /kit-de-emergencia/. Na campanha do Ad Grants, levar os termos 'kit 72 horas' para /kit-de-emergencia/: as notas_internas da mochila dizem que hoje vão para ela. A decisão é do responsável.
  - Concorrente `/kit-de-primeiros-socorros/`: Recebe na página do kit 73 aparições de 'lista kit primeiros socorros completo pdf' (posição 7,8). É a principal dessa busca, que é de outro assunto. O kit de emergência já liga para ela no texto: manter.

### `/noticias/o-que-fazer-quando-alguem-desmaia/`

- **Busca:** o que fazer quando alguém desmaia. É a única página que o Google mostra para essas buscas: 2.820 aparições, 9 cliques, posição 8,2. Na amostra: 'o que fazer quando alguém desmaia' 26 aparições (posição 9,7), 'o que fazer quando uma pessoa desmaia' 21 (9,5), 'o que fazer quando alguém desmaia primeiros socorros' 19 (7,7), 'desmaio primeiros socorros' 14 (11,2), 'o que fazer em caso de desmaio' 9 (28,1), 'desmaio o que fazer' 8 (40,1). Recebe 11 links, 6 deles de matérias. 'desmaios' aparece sem link em 4 matérias (curso básico, curso de socorrista, SBV, desidratação) e 'desmaio inesperado' em 1 (curso básico). 'desmaio' sozinho fica de fora: aparece como 'sensação de desmaio', sinal de infarto e de dengue, e na reação alérgica grave.
  - Concorrente `/pressao-alta-e-pressao-baixa/`: Não disputa: fica com a pressão baixa (tontura) e mantém o link que já tem para a matéria.
  - Concorrente `/quando-ligar-192/`: Não disputa: passa a ligar para a matéria em 'desmaios' (ver links).

### `/lei-lucas-para-escolas/`

- **Busca:** lei lucas. As buscas com 'Lei Lucas' tiveram 153 aparições e 0 clique, divididas entre quatro páginas: 'Quem pode ministrar...' 66 (posição 2,7), 'Lei Lucas: o que é...' 40 (29,2), este guia 30 (8,0) e o kit escolar 14 (6,0). A página que o Google mostra primeiro responde a outra pergunta e não leva clique. O guia foi feito para 'o que a lei pede e como se adequar' e é a página do site que aparece para 'lei lucas na(s) escola(s)' (13 aparições, posição 8,2). O mapa liga 'Lei Lucas' para ele em 9 matérias; em 3 delas a caixa do guia já liga para ele.
  - Concorrente `/noticias/quem-pode-ministrar-o-curso-de-primeiros-socorros-da-lei-lucas/`: Fica com 'quem pode ministrar'. Já tem a caixa do guia; a regra automática ainda acrescenta o link 'Lei Lucas' no texto, dentro do nome do curso da escola.
  - Concorrente `/noticias/curso-de-primeiros-socorros-lei-lucas-o-que-a-lei-exige-das-escolas/`: Ganha título novo, voltado ao curso; a abertura liga 'Lei Lucas' para o guia.
  - Concorrente `/noticias/kit-de-primeiros-socorros-escolar-lei-lucas/`: Fica com 'kit de primeiros socorros para escola' (21 aparições, posição 7,7).

### `/noticias/convencoes-de-genebra-o-que-sao-e-o-que-protegem/`

- **Busca:** convenção de genebra. 333 aparições, 1 clique, posição 10,4. "Convenção de genebra" (no singular) tem 30 aparições na posição 13,6, "acordo de genebra" tem 18 na 9,9 e "convenções de genebra", 15 na 14,8. A matéria dos protocolos adicionais aparece para "convenção de genebra" (10 aparições na 11,0). O H1 de /direito-internacional-humanitario/ também usa "Convenções de Genebra", e o título da matéria dos prisioneiros começa por "Convenção de Genebra". O singular fica fora do link automático porque também nomeia outros tratados, como a convenção de 1951 sobre refugiados. Entra só o plural, que aparece sem link no CICV, em "Cruz Vermelha é ONG?" e na farmácia.
  - Concorrente `/noticias/protocolos-adicionais-as-convencoes-de-genebra/`: Fica com "protocolos adicionais"; já liga para a principal.
  - Concorrente `/noticias/prisioneiros-de-guerra-o-que-garante-a-convencao-de-genebra/`: Inverter o título para começar por "Prisioneiros de guerra", porque o título novo da principal também vai começar por "Convenção de Genebra" (ver atualizar).
  - Concorrente `/direito-internacional-humanitario/`: Trocar o H1 por "Direito Internacional Humanitário (DIH): o que é" e ligar "quatro Convenções de Genebra" para a principal.

### `/noticias/picada-de-escorpiao-o-que-fazer/`

- **Busca:** picada de escorpião. 641 aparições, 3 cliques, posição 11,5 (segunda página). 'picada de escorpião' tem 39 aparições na posição 13,9, e 'picada de escorpião o que fazer' 25 na 10,3. 'mordida de escorpião o que fazer' tem 15 na 14,7, e 'mordida de escorpiao oque tomar no sus' 10 na 9,4. Já é a mais ligada do grupo: 7 links, 4 de matérias (curso básico, abelha, cobra e pilar de primeiros socorros). O que falta é uma abertura que responda (ver atualizar) e tirar a disputa com o guia /acidentes-em-casa/. O termo já aparece só em matérias que ligam para ela.
  - Concorrente `/acidentes-em-casa/`: Mesmo caso da cobra: trocar o título do guia e manter o link para a matéria.

### `/noticias/bombeiro-civil-ou-brigadista-qual-a-diferenca/`

- **Busca:** brigadista e bombeiro civil é a mesma coisa. 593 aparições, 2 cliques (0,3%), posição 6,8. As 27 buscas com 'brigadista' somam 166 aparições na posição 8,0 e caem todas nesta página; nenhuma outra página do site aparece para elas. Os guias novos de brigada e de bombeiro civil têm uma seção sobre a diferença e podem passar a disputar a busca. As frases do mapa hoje só aparecem dentro de links que já vão para ela.
  - Concorrente `/brigada-de-incendio/`: A seção 'Brigadista e bombeiro civil: a diferença' fica curta e já liga para a matéria. O guia fica com 'brigada de incêndio' e 'curso de brigadista'.
  - Concorrente `/curso-de-bombeiro-civil/`: A seção sobre a diferença fica como está; ela não repete a matéria.

### `/direito-internacional-humanitario/`

- **Busca:** o que é dih. 281 aparições, 0 clique, posição 11,1. A família "o que é / significado de dih" soma cerca de 28 aparições, nas posições 6 a 10. "Dih" tem 13 na 7,4 e "direito internacional humanitário", 15 na 23,8. Nove matérias já ligam para cá; duas (cristal e Henry Dunant) usam o nome sem link.

### `/noticias/curso-de-bombeiro-civil-o-que-faz-e-como-se-formar/`

- **Busca:** quanto tempo dura o curso de bombeiro civil. É a busca em que a matéria já está na primeira página: cerca de 30 buscas sobre duração e 'como é o curso', perto de 150 aparições, posição 6,4, 2 cliques (a página toda tem 1.789 aparições, posição 8,1). A resposta é a carga horária do Rio (80 horas-aula, NT 2-11); o guia nacional explica que cada estado tem a sua. A frase do mapa hoje só aparece em matérias que já ligam para ela; depois da troca de destino na matéria 'credenciado: como escolher', a regra automática cria lá o link sozinha.
  - Concorrente `/curso-de-bombeiro-civil/`: Na seção 'Como é o curso... cada estado', ligar o exemplo do Rio ('Curso de formação de bombeiro civil') para a matéria (ver links).

### `/noticias/diferenca-entre-enchente-inundacao-e-alagamento/`

- **Busca:** diferença entre enchente, inundação e alagamento. 493 aparições, 0 cliques, posição 7,7. A amostra tem 40 jeitos de fazer a mesma pergunta, com 148 aparições e nenhum clique: 'diferença de enchente alagamento e inundação' 23, 'diferença entre inundação alagamento e enchente' 16, 'diferença entre cheias e inundações' 14, 'diferença entre cheia e inundação' 9. Nenhuma outra página disputa a busca: o alagamento fica com 'o que fazer'. A frase abaixo não aparece em outras matérias; o kit e a mochila já ligam para esta matéria com 'diferença entre enchente, inundação e alagamento'.
  - Concorrente `/noticias/o-que-fazer-em-alagamento/`: Fica com 'o que fazer em alagamento' e não repete a diferença. A matéria da diferença já liga para ela: manter.

### `/noticias/choque-eletrico-o-que-fazer/`

- **Busca:** choque elétrico o que fazer. 729 aparições, nenhum clique, posição 7,8. A busca mais vista é 'o que fazer depois de tomar um choque leve' (38 aparições, posição 9,2). 'eletrocutado' aparece na posição 1 (27 aparições) sem clique. Recebe 4 links. 'choque elétrico' aparece em 2 matérias que não ligam para ela (curso básico e 'o que fazer ao presenciar um acidente'). 'choque' sozinho fica de fora: aparece como 'sinais de choque' na reação alérgica grave e na hemorragia, e como o choque do DEA.
  - Concorrente `/acidentes-em-casa/`: A seção 'Choque elétrico' fica como resumo e já liga para a matéria. Com o título novo (ver atualizar), o guia deixa de mirar a mesma busca.
  - Concorrente `/queimaduras/`: A seção 'Queimadura por eletricidade' fica e mantém o link que já tem para a matéria.

### `/noticias/curso-de-puncao-venosa-para-quem-e-e-o-que-aprofunda/`

- **Busca:** curso de punção venosa. 225 aparições, 13 cliques (5,8%), posição 8,7. As buscas de punção e acesso venoso somam 89 aparições: 47 nesta matéria (posição 16), 14 no subdomínio puncaovenosav1 (posição 6) e 6 na matéria do acesso venoso (posição 5,8). As matérias vizinhas já ligam para ela.
  - Concorrente `/noticias/curso-de-acesso-venoso-para-quem-e/`: Fica com 'curso de acesso venoso' (posição 5,8) e já liga para a punção.
  - Concorrente `https://puncaovenosav1.cruzvermelhariodejaneiro.org/`: Subdomínio fora destes repositórios; aparece na posição 6 para buscas de punção venosa. Não mexer daqui.

### `/noticias/o-que-e-crime-de-guerra/`

- **Busca:** o que é crime de guerra. 188 aparições, 0 clique, posição 7,2. "Crime de guerra o que é" tem 24 aparições na posição 6,5, "o que é crime de guerra" tem 18 na 8,6 e "crime de guerra", 10 na 12,3. Só "Quem fiscaliza" liga para ela. A matéria do crescente fala em crime de guerra e não liga para cá.

### `/noticias/picada-de-cobra-o-que-fazer/`

- **Busca:** picada de cobra o que fazer. 781 aparições, 1 clique, posição 7,7. Na amostra: 'pode fazer torniquete em picada de cobra' 16 (8,3); 'picada de jararaca' 15, 'picada de cobra jararaca' 6 e 'picada jararaca' 4, todas na posição 1 e sem clique; 'picada de cobra o que fazer' 12 (10,1). O guia /acidentes-em-casa/ não aparece no Search Console no período. Só 2 páginas ligam para a matéria. Nenhuma outra matéria fala de cobra hoje; 'picadas de cobra' e 'jararaca' aparecem no guia /acidentes-em-casa/, que já liga para ela. 'cobra' sozinha fica de fora porque aparece como verbo ('a lei cobra', 'não cobra nada').
  - Concorrente `/acidentes-em-casa/`: Disputa a busca com o título 'Picada de cobra ou escorpião: o que fazer'. Trocar o título pelo tema do H1 (acidentes em casa) e pelo que só ele tem (hospitais com soro no Rio), e manter os links que já tem para as duas matérias.

### `/emblema/`

- **Busca:** símbolo da cruz vermelha. 1.824 aparições, 7 cliques, posição 6,8. As buscas são por "símbolo": "cruz vermelha simbolo" tem 29 aparições na posição 9,4, "simbolo cruz vermelha" tem 28 na 9,2 e "simbolo da cruz vermelha", 20 na 9,8. Também aparecem "logo cruz vermelha" (8 na 7,9) e "placa cruz vermelha significado" (5 na 7,8, mais 2 de "placa com cruz vermelha significado" na 8,0). O título diz "Emblemas… símbolos e uso". As três matérias que trazem "emblema da cruz vermelha" (farmácia, crescente e cristal) já ligam para cá.
  - Concorrente `/manual-de-identidade/`: Fica com "manual de identidade" e o PDF; não disputar "logo".
  - Concorrente `/noticias/farmacia-pode-usar-a-cruz-vermelha/`: Fica com o uso por farmácias e comércio; já liga para a principal.

### `/noticias/falta-de-luz-o-que-fazer/`

- **Busca:** acabou a luz o que fazer. São 1.026 aparições, 0 cliques e posição 7,7: é a página do assunto com mais aparições e nenhum clique. Nas 49 buscas da amostra, 36 aparições dizem 'acabou/acaba a luz' e 30 dizem 'falta/faltou'; por isso a busca principal aqui é a do título ('Acabou a luz?'). 13 aparições querem saber como fazer a luz voltar e 8, para quem ligar ou como avisar. Só 4 páginas ligam para ela: o kit, a mochila, o índice e o vazamento de gás. 'falta de luz' e 'queda de energia' aparecem em 1 matéria (vazamento de gás), que já liga para ela. 'queda de luz' aparece no guia do plano familiar, sem link (ver links).

### `/mochila-de-emergencia/`

- **Busca:** mochila de emergência. 600 aparições, 14 cliques (2,3%), posição 8,1. As buscas próprias dela: 'itens para mochila de emergência' 20 aparições, 'lista mochila de emergência' 6, 'o que ter na mochila de emergência' 5, 'lista de itens para mochila de emergência' 5. A mochila fica com 'mochila' e 'kit de sobrevivência' no sentido de sair de casa às pressas ('kit sobrevivencia rio de janeiro', 2 aparições, 1 clique, posição 4) e deixa 'kit 72 horas' para o kit. 'mochila de emergência' não aparece em nenhuma matéria hoje (a sirene e o deslizamento têm a caixa da mochila, não a palavra no texto); aparece nas páginas do site e vale para as próximas matérias.
  - Concorrente `/kit-de-emergencia/`: No trecho 'Kit de casa ou mochila de emergência?' e na pergunta frequente, deixar de dizer que a mochila é o 'kit 72 horas'. Manter os links 'mochila de emergência' que já existem.

### `/curso-de-cuidador-de-idosos/`

- **Busca:** curso de cuidador de idosos. Guia novo de 27/11, feito para essa busca. Hoje o site quase não aparece: as buscas de curso de cuidador somam 122 aparições, 92 delas na página da escola (posição 46,8) e 23 na matrícula (posição 6,3). A matéria 'Curso de cuidador de idosos da Cruz Vermelha no RJ' não teve nenhuma aparição na amostra, embora 7 matérias liguem para ela. O mapa liga o guia em 8 matérias.
  - Concorrente `/noticias/curso-de-cuidador-de-idosos-o-que-faz-e-como-se-capacitar/`: Fica como a matéria do curso da escola (160 horas) e recebe, no 1º parágrafo, o link para o guia. O título dela começa pela mesma busca, mas ela não teve aparição na amostra: não mexer agora e acompanhar no Search Console. Os links que outras matérias dão a ela com o título ficam como estão.
  - Concorrente `/cuidador-de-idosos/`: Fica com o cuidado em casa. Já liga para o guia no bloco 'Mais guias gratuitos': nenhum link novo.

### `/noticias/cicv-o-que-e-o-comite-internacional-da-cruz-vermelha/`

- **Busca:** cicv. 295 aparições, 1 clique, posição 9,1. "Cicv" tem 29 aparições na posição 9,2, "cicv brasil" tem 5 na 9,2 e "comitê internacional da cruz vermelha", 5 na 10,8. /movimento-internacional/ explica o CICV e não liga para a matéria. Três matérias usam o nome por extenso sem link (Primeira Guerra, lei do voluntariado e Oswaldo Cruz). Atenção: no banco, esta matéria está com slug vazio; a regra automática precisa reconhecê-la pela URL publicada, senão liga a matéria a ela mesma.
  - Concorrente `/movimento-internacional/`: Ligar "Comitê Internacional da Cruz Vermelha (CICV)" para a principal.

### `/noticias/o-que-e-dea-desfibrilador/`

- **Busca:** o que é dea. 222 aparições, 0 clique, posição 7,5. As buscas de significado somam perto de 70 aparições na posição 8,6. Nenhuma outra página do site aparece para elas. O mapa liga 'desfibrilador externo automático' para a matéria em 5 matérias.
  - Concorrente `/noticias/desfibrilador-obrigatorio-no-rj-o-que-diz-a-lei/`: Trata da lei estadual e já liga para a matéria: manter.
- **Busca:** dea o que é. 222 aparições, nenhum clique, posição 7,5. A amostra tem 44 buscas (97 aparições), quase todas perguntando o que é ou o que significa a sigla, com mediana na posição 9 ('dea' sozinho: 13 aparições, posição 11,5). 'desfibrilador externo automático' aparece sem link em 5 matérias (cursos e sinais de infarto) e 'desfibrilador automático' no pilar.
  - Concorrente `/rcp-e-manobra-de-heimlich/`: Fica com 'como usar o DEA' dentro do passo a passo da RCP e liga para a matéria em 'desfibrilador externo automático'.
  - Concorrente `/noticias/desfibrilador-obrigatorio-no-rj-o-que-diz-a-lei/`: Fica com 'desfibrilador obrigatório no RJ'; não disputa e já liga para a matéria.

### `/cbfi/`

- **Busca:** cbfi cruz vermelha. A página feita para o CBFI (no ar desde o fim de outubro, no sitemap, indexável) não aparece no Search Console, e três outras dividem a busca. /cursos-gratuitos/: 13 aparições na 3,8, com 2 cliques, mais 4 de "cbfi" na 5,0. Home: 12 na 5,5. /voluntariado/: 10 na 10,2. A home, /voluntariado/, /cursos-gratuitos/ e o cadastro já ligam para /cbfi/ ("Saiba mais sobre o CBFI", "veja como participar"). Faltam as matérias. "CBFI" aparece em 5 publicadas, e nenhuma liga para /cbfi/. Em 3 (lei do voluntariado, termo de adesão, trabalho voluntário no Brasil) está no texto. Nas outras 2, só no crédito da foto ("curso do CBFI, 10/10/2026"), que é bloco de imagem e o módulo não toca. A sigla não tem outro sentido nas matérias.
  - Concorrente `/cursos-gratuitos/`: Manter o link para /cbfi/ e não repetir aqui o detalhe da turma.
  - Concorrente `/voluntariado/`: Manter "Saiba mais sobre o CBFI". O aviso da turma continua vindo do mesmo bloco automático.
- **Busca:** cbfi cruz vermelha. Página feita para a busca (atualizada em 09/11/2026), mas sem nenhuma aparição no período. Hoje o Google mostra /cursos-gratuitos/ ("cbfi cruz vermelha": 13 aparições, 2 cliques, posição 3,8; "cbfi": 4 aparições na 5,0) e /voluntariado/ (10 aparições na 10,2). Nenhuma matéria liga para /cbfi/, e três delas citam o CBFI sem link (lei, termo de adesão e trabalho voluntário no Brasil).
  - Concorrente `/cursos-gratuitos/`: Manter o link para /cbfi/ com "CBFI" no texto da âncora.
  - Concorrente `/voluntariado/`: Trocar a âncora "veja como participar" por "veja como participar do CBFI".

### `/noticias/suspeita-de-fratura-o-que-fazer/`

- **Busca:** suspeita de fratura. 1.376 aparições, 4 cliques, posição 5,2. Na amostra: 'qual é a posição correta para colocar uma vítima com suspeita de fratura em um membro superior' 27 aparições (posição ~6), 'o que fazer quando suspeitar de uma fratura' 23 (~5), 'suspeita de fratura' 9 (7,9). Só 2 páginas ligam para ela (o kit de primeiros socorros e a lista de notícias). Nenhuma outra matéria usa a palavra fratura hoje: o termo serve para as próximas, e o link imediato vem do guia do cuidador de idosos.

### `/noticias/estagios-operacionais-do-rio-o-que-significa-cada-nivel/`

- **Busca:** estágio de alerta rj. 312 aparições, 2 cliques, posição 5,2. As buscas: 'estágio de alerta rj' 14 (posição 4,5), 'estagio de alerta rio de janeiro' 12 (posição 4,2), 'estagio 4 rio de janeiro' 6 (posição 5,3), 'estagio 5 rio de janeiro' 2. Quem busca quer saber o que quer dizer o estágio de agora, pelo número. A matéria só liga número e nome no caso do estágio 2 (Mobilização). 'estágios operacionais' (2 matérias) e 'estágio operacional' (1) já ligam para ela.
  - Concorrente `/noticias/probabilidade-de-escorregamento-como-ler/`: É outra escala (4 níveis de chance de deslizamento) e já liga para os estágios: manter.
  - Concorrente `/verao-seguro/`: Explica que nível de calor não é estágio operacional e já liga para esta matéria: manter.

### `/noticias/o-que-fazer-ao-presenciar-um-acidente/`

- **Busca:** se você presenciar um acidente qual atitude correta. 232 aparições, 1 clique, posição 5,1. Na amostra, 30 aparições são a pergunta de prova 'se você presenciar um acidente qual (a) atitude correta', na posição 2,4. Já recebe links de 3 matérias. Termo novo: 'acidentes com vítimas' (curso básico).

### `/pressao-alta-e-pressao-baixa/`

- **Busca:** o que fazer quando a pressão baixa está alta. 573 aparições, nenhum clique, posição 7,3. Na amostra: 'o que fazer quando a pressão baixa está alta' 14 (8,3), 'pressão alta: quando é o caso de emergência e onde ir no rj?' 11 (3,1), 'tensão baixa alta o que fazer' 3 (6,3). Nenhuma matéria fala de pressão alta ou baixa hoje; só aparece 'queda da pressão arterial', na matéria do desmaio. 'pressão alta' e 'pressão baixa' aparecem em guias (dengue, cuidador de idosos). 'queda de pressão' fica de fora porque aparece na reação alérgica grave (picada de abelha), que é outro socorro.

### `/noticias/voluntario-recebe-salario-o-que-diz-a-lei/`

- **Busca:** voluntário recebe salário. 1.176 aparições, 10 cliques, posição 4,1. "Quanto ganha um voluntário da cruz vermelha" tem 11 aparições aqui, na posição 2,2, e 9 na matéria de benefícios, na 6,4: são duas páginas na mesma busca, e esta é a que o Google mostra primeiro. Nenhuma matéria liga para ela hoje. "Atividade não remunerada" aparece, sem link, em seis matérias de voluntariado, sempre na definição da lei.
  - Concorrente `/noticias/beneficios-do-voluntariado/`: Ligar "atividade não remunerada" para a principal e não pôr "quanto ganha" nem "salário" no título nem na linha fina dela.

### `/noticias/escola-de-enfermagem-da-cruz-vermelha-no-rio-a-historia/`

- **Busca:** escola de enfermagem da cruz vermelha. É a página que conta a história da escola: 22 aparições na amostra, das quais 5 de "cruz vermelha enfermagem", na posição 14,4, com 1 clique. A filial não oferece curso de enfermagem, e a matéria conta a história. A do hospital e a da Primeira Guerra citam a escola sem link, e /historia/ também. "Escola de enfermagem" sozinha fica fora da regra, porque casaria com qualquer escola de enfermagem, como a Anna Nery, da UFRJ, ou uma escola citada numa matéria de profissão. A frase longa aparece em três matérias, todas já com link.
  - Concorrente `/historia/`: Ligar "Escola de Enfermagem" para a principal.

### `/noticias/termo-de-adesao-de-voluntario-o-que-e-e-o-que-deve-ter/`

- **Busca:** termo de adesão voluntário. 444 aparições, 10 cliques, posição 5,0. "Adesão voluntária" tem 12 aparições na posição 4,4 e "termo de voluntariado", 7 na 24,9. Só a matéria do salário liga para ela. Quatro matérias citam o termo de adesão sem link (lei, idade mínima, horas complementares e depois dos 60), e a matéria da lei ainda diz que o assunto "terá um artigo próprio". "Termo de adesão" sozinho fica fora do link automático, porque também nomeia adesões de municípios ou de entidades a programas públicos. Os quatro links de hoje são manuais (ver links).
  - Concorrente `/noticias/lei-do-voluntariado-o-que-diz-a-lei-9608/`: Trocar a frase "terão um artigo próprio neste site" por um link para a principal. É o único link da lei para o termo (ver atualizar).
  - Concorrente `/voluntariado/`: Ligar "termo de adesão ao serviço voluntário" para a principal.

### `/noticias/omissao-de-socorro-o-que-diz-a-lei/`

- **Busca:** omissão de socorro. 853 aparições, 6 cliques, posição 5,9. Na amostra: 'lei de omissão de socorro' 9 (9,4), 'o que diz o artigo 135 do código penal brasileiro' 7 (9,9), 'omissao de socorro' 7 (17,1). Só a lista de notícias liga para ela. 'omissão de socorro' aparece em 3 matérias que citam o art. 135 sem ligar para ela (pilar de primeiros socorros, curso básico, curso de socorrista).

### `/guia-do-bombeiro-civil/`

- **Busca:** bombeiro civil rj. É o passo a passo do Rio: requisitos, empresa credenciada, homologação, documentos e atualização. 'Bombeiro civil rj' teve 10 aparições nas páginas do domínio, na posição 41 (7 na matéria do curso, 3 neste guia), e 6 na página da escola (posição 73,5); a busca é pequena e nenhuma página ganhou espaço. Com o guia nacional no ar, este fica com o 'no RJ'. A frase do mapa hoje só aparece em negrito.
  - Concorrente `/curso-de-bombeiro-civil/`: Nacional; já liga para cá com 'guia do bombeiro civil no Rio de Janeiro'.

### `/historia/`

- **Busca:** história da cruz vermelha. /historia/ tem 599 aparições na 8,1 e 15 cliques, quase tudo em buscas de marca em que a home é a principal ("cruz vermelha" na 19,3, "cruz vermelha brasileira" na 16,4). Para "cruz vermelha historia", fica na 28,2 (5 aparições), à frente da matéria de Solferino (42). As matérias de história já ligam para ela (5 com cada frase abaixo, sem nenhuma ocorrência solta). As frases entram no mapa para as próximas.
  - Concorrente `/noticias/batalha-de-solferino-a-origem-da-cruz-vermelha/`: Diferenciar: conta a origem internacional (1859), que é outro assunto. Manter.

### `/noticias/como-se-proteger-de-raios-em-casa-e-na-rua/`

- **Busca:** como se proteger de raios. 664 aparições, 7 cliques (1,1%), posição 6,1. A amostra é pequena: 'como se proteger de raios em casa' 10 (posição 9,4) e 'como se proteger de raios dentro de casa' 4 (posição 5,8). Só 3 páginas ligam para ela. 'se proteger de raios' (vendaval) já é link. 'ventos fortes ou raios' aparece no alerta no celular e na sirene, sem link, e vira link nas duas. 'raios' sozinho fica de fora: o guia do verão fala de raios de sol.

### `/noticias/curso-de-primeiros-socorros-lei-lucas-o-que-a-lei-exige-das-escolas/`

- **Busca:** curso de primeiros socorros lei lucas. O endereço já é 'curso-de-primeiros-socorros-lei-lucas', e 8 matérias ligam para ela, quase sempre com 'curso de primeiros socorros Lei Lucas'. A página tem 475 aparições, 7 cliques, posição 7,5, mas fica na 29,2 para 'lei lucas' e na 25,8 para 'curso de primeiros socorros lei lucas'. Com o título novo, ela deixa a busca geral para o guia e fica com a busca do curso. No mapa, vem depois de 'quem pode ministrar' e antes de /curso-de-primeiros-socorros/ e de 'lei lucas', para 'curso de Primeiros Socorros – Lei Lucas' não virar link para a página errada.
  - Concorrente `/noticias/quem-pode-ministrar-o-curso-de-primeiros-socorros-da-lei-lucas/`: Aparece na posição 3 para 'curso lei lucas' (2 aparições); fica com 'quem pode ministrar'.
  - Concorrente `/escola-presencial/lei-lucas/`: Página do curso na escola; fora do mapa (C7).

### `/checklist-dengue/`

- **Busca:** checklist dengue. 13 aparições na amostra: 'checklist prevenção dengue' 7 (posição 10,9) e 'checklist dengue' 6 (posição 10,5). A matéria da prevenção da dengue tem 3 aparições, nas posições 21 a 100, e fica com as buscas dela ('como eliminar focos de dengue'). 'prevenção da dengue' aparece em 2 matérias: na da dengue vira link para o guia; na da leptospirose já é link para a matéria, e o destino deve ser trocado à mão. 'checklist contra a dengue' aparece nas páginas do site (bloco dos guias).
  - Concorrente `/noticias/prevencao-da-dengue-no-verao-como-eliminar-focos-em-casa/`: Fica como matéria de apoio (verão e focos em casa). A primeira menção de 'prevenção da dengue' liga para o guia. Não mudar o título agora: são só 3 aparições.

### `/febre-em-crianca/`

- **Busca:** febre em criança. 289 aparições, nenhum clique, posição 10,2. Na amostra: 'febre 38 graus criança precisa dar remédio' 4 (8,2), 'febre em crianca' 4 (20,8), 'febre em criança' 3 (24,3). Nenhuma matéria liga para o guia no texto. 'febre' sozinha fica de fora porque aparece na dengue e na leptospirose. As frases da convulsão febril aparecem no pilar de primeiros socorros e no checklist da Lei Lucas.

### `/noticias/cristal-vermelho-o-terceiro-emblema-do-movimento/`

- **Busca:** cristal vermelho. Página feita para a busca. "Cristal vermelho cruz vermelha" tem 7 aparições na matéria do crescente (posição 3,6) e 3 nesta (posição 3,3): a matéria do crescente fala do cristal e não liga para cá. A dos protocolos adicionais também usa "cristal vermelho" sem link.
  - Concorrente `/noticias/crescente-vermelho-o-que-e-e-por-que-existe/`: Ligar "cristal vermelho" para a principal.

### `/noticias/quem-pode-ministrar-o-curso-de-primeiros-socorros-da-lei-lucas/`

- **Busca:** quem pode ministrar curso de primeiros socorros lei lucas. 543 aparições, 23 cliques (4,2%), posição 3,4. 'Quem pode dar curso de primeiros socorros' teve 9 aparições, posição 7,2. Três matérias da Lei Lucas já ligam para ela. No mapa, vem antes da matéria do curso da Lei Lucas: assim, em 'quem pode ministrar o curso de primeiros socorros da Lei Lucas', o link vai para cá, e não para a outra matéria. As duas frases aparecem hoje em links e negritos de matérias da Lei Lucas.

### `/noticias/sirene-da-defesa-civil-o-que-fazer-quando-toca/`

- **Busca:** sirene da defesa civil. A amostra tem 10 aparições, nas posições 7 a 9 ('sirene de alerta defesa civil' 4, 'sirene defesa civil' 4). A página não entra na lista dos totais de 28 dias. 7 páginas ligam para ela. 'sirene da defesa civil' aparece em 2 matérias, as duas já com link. 'sirene de desocupação' aparece no plano familiar no Rio sem link, mas essa matéria já liga para a sirene. 'sirenes em comunidades' (SMS 40199) e 'sirenes ligadas a pluviômetros' (deslizamento) viram link.

### `/noticias/picada-de-abelha-o-que-fazer/`

- **Busca:** picada de abelha o que fazer. Fora da lista de totais (abaixo de 188 aparições). A amostra tem 25 aparições, quase todas abaixo da posição 10 ('picada de abelha' na 15,0). É a única página do site sobre o tema. A matéria da reação alérgica grave já cita 'picada de abelha' com link; o termo fica no mapa para as próximas.

### `/noticias/o-que-fazer-em-alagamento/`

- **Busca:** o que fazer em alagamento. 331 aparições, 2 cliques, posição 6,4. 'o que fazer em caso de alagamento' teve 8 aparições na posição 4,6. 'o que fazer em alagamento' aparece em 1 matéria (a diferença), que já liga. 'áreas alagadas' aparece em 3 matérias sem link (estágios, leptospirose e sirene) e vira link nas três. 'rua alagada' e 'ruas alagadas' aparecem na diferença, que já liga, e no /el-nino/.
  - Concorrente `/noticias/diferenca-entre-enchente-inundacao-e-alagamento/`: Fica com a definição e já liga para esta: manter.

### `/noticias/cadeia-de-sobrevivencia-o-que-e/`

- **Busca:** cadeia de sobrevivência. Fora da lista de totais; amostra de 17 aparições: 'cadeia de sobrevivência' 5 (10,4), 'elos da cadeia de sobrevivência' 3 (6,7). A matéria do curso de SBV explica a cadeia numa seção própria e não liga para a matéria.
  - Concorrente `/noticias/curso-de-suporte-basico-de-vida-o-que-e-e-quem-deveria-fazer/`: Mantém a seção 'A cadeia de sobrevivência' curta e liga para a matéria em 'cadeia de sobrevivência' (ver links).

### `/noticias/queimadura-de-agua-viva-o-que-fazer/`

- **Busca:** queimadura de água-viva. 264 aparições, 1 clique, posição 7,7, e o verão está chegando. 'queimadura de agua viva' tem 9 aparições na posição 10,0. Só a lista de notícias liga para a matéria. O guia /queimaduras/ tem uma seção sobre o mesmo assunto, mas não aparece no Search Console, então a matéria fica como principal. Nenhuma outra matéria cita água-viva hoje. 'caravela' sozinha fica de fora: também é o barco.
  - Concorrente `/queimaduras/`: A seção 'Queimadura de água-viva e de caravela' fica como resumo e liga para a matéria. Antes, alinhar a matéria ao Ministério da Saúde (ver atualizar): hoje as duas páginas dão orientações diferentes para a mesma queimadura.

### `/noticias/protocolos-adicionais-as-convencoes-de-genebra/`

- **Busca:** protocolos adicionais às convenções de genebra. 28 aparições na amostra; "protocolo adicional i às convenções de genebra" tem 3, na posição 8,7, com 1 clique. A matéria do crescente cita os Protocolos Adicionais sem link, e a do cristal cita o Protocolo Adicional III cinco vezes sem link. "Protocolos adicionais" sozinho fica fora da regra, porque também aparece em texto de saúde ou de Defesa Civil ("protocolos adicionais de segurança"). Entram três formas que só servem ao tratado. Nunca usar "protocolo de Genebra": é o de 1925, sobre gases, que a matéria de armas cita.

### `/noticias/vendaval-o-que-fazer/`

- **Busca:** vendaval o que fazer. 4 aparições ('vendaval', 3, na posição 15,7). 3 páginas ligam para ela. 'vendaval' aparece em 1 outra matéria (falta de luz), que já liga. 'ventania' fica de fora: na matéria do afogamento a palavra fala do mar.

### `/noticias/engasgo-em-adulto-o-que-fazer/`

- **Busca:** engasgo adulto. Amostra pequena: 5 aparições, nas posições 5 a 52. É a única matéria sobre engasgo em adulto; o guia de RCP fica com a manobra. 'engasgo em adulto' aparece na matéria do bebê (já com link) e em 5 guias. 'engasgo' sozinho fica de fora porque não diz se é adulto ou bebê.
  - Concorrente `/rcp-e-manobra-de-heimlich/`: Fica com a manobra; já liga para a matéria.

### `/noticias/desidratacao-sintomas-e-o-que-fazer/`

- **Busca:** desidratação o que fazer. Amostra de 11 aparições, nas posições 8 a 18. 'desidratação' aparece em 2 matérias sem link (onda de calor e curso de cuidador) e em 4 guias (Verão seguro, Intoxicação alimentar, Pressão, Febre).
  - Concorrente `/verao-seguro/`: A seção 'Desidratação, exaustão pelo calor e insolação' fica como resumo do verão e passa a ligar para a matéria (ver links).

### `/noticias/sinais-de-infarto-o-que-nao-ignorar/`

- **Busca:** sinais de infarto. 304 aparições, nenhum clique, posição 5,6; a amostra tem 13 buscas de 1 a 2 aparições, várias já na posição 1 ou 2. 5 matérias já ligam para ela; não há termo novo no texto de outras matérias.
  - Concorrente `/quando-ligar-192/`: Fica com 'quando ligar 192'; já liga para a matéria.

### `/noticias/probabilidade-de-escorregamento-como-ler/`

- **Busca:** probabilidade de escorregamento. 2 aparições ('escorregamento', posição 9,5). Só o índice liga para ela. A editoria sai 'Rio de Janeiro' porque o padrão de Emergências e clima em lib/site/editorias.ts não reconhece 'escorregamento'. Por isso o fim da matéria convida ao voluntariado e não ao kit. Acrescentar 'escorregament' ao padrão resolve (só esta matéria tem a palavra no título ou no endereço). 'probabilidades de ocorrência de escorregamentos' (deslizamento) vira link. 'probabilidade de escorregamento' só aparece na própria matéria e num texto de link de fonte.

### `/noticias/o-que-fazer-quando-o-bebe-engasga/`

- **Busca:** bebê engasgado. Fora da lista de totais. A amostra tem 28 aparições: 'sinais de engasgo em bebe' 7 (12,1), 'como saber se o bebe ta engasgado' 5 (9,0), 'bebe engasgado' 4 (13,5). É a matéria que o Google mostra. 'bebê engasga' aparece em 5 matérias, todas já com link para ela; 'engasgo em bebê' aparece nos guias /curso-de-baba/ e /kit-de-emergencia/. O link novo vem do /curso-de-baba/. O guia de RCP fica com o passo a passo da manobra e já liga para ela.
  - Concorrente `/rcp-e-manobra-de-heimlich/`: Fica com 'manobra de Heimlich' e o passo a passo; mantém o link para a matéria.
  - Concorrente `/quando-ligar-192/`: Fica com 'quando ligar 192'; mantém o link para a matéria.

### `/noticias/insolacao-sintomas-e-o-que-fazer/`

- **Busca:** insolação sintomas. Amostra de 4 aparições, nas posições 9 a 61: ainda fora da primeira página. A matéria da onda de calor promete 'um texto próprio' sobre insolação e golpe de calor e não liga para ele.
  - Concorrente `/verao-seguro/`: Fica com o verão em geral; já liga para a matéria.

### `/principios-fundamentais/`

- **Busca:** princípios fundamentais da cruz vermelha. 566 aparições, 6 cliques, posição 6,2. Quase todas as buscas são raras e não aparecem na amostra. Dez matérias já ligam para cá, e outras 14 usam "Princípios Fundamentais" sem link (duas delas com status parcial).

### `/noticias/federacao-internacional-da-cruz-vermelha-o-que-e/`

- **Busca:** federação internacional da cruz vermelha. Página feita para a busca, sem aparições. Seis matérias citam a Federação sem link: Chocó, CICV, neutralidade e três de primeiros socorros que citam a diretriz da IFRC. A forma curta "Federação Internacional" fica fora da regra automática porque também nomeia outras federações (de diabetes, de futebol). Entra só o nome completo, que aparece em cinco dessas matérias. A neutralidade usa a forma curta: link manual.

### `/noticias/sinais-de-avc-como-reconhecer-e-quando-ligar-192/`

- **Busca:** sinais de avc. 299 aparições, 1 clique, posição 5,8; a amostra mostra só 7 buscas de 1 aparição cada. 'suspeita de AVC' aparece em 4 matérias que não ligam para ela (cadeia de sobrevivência, caderneta da pessoa idosa, Alzheimer, omissão de socorro). 'AVC' sozinho fica de fora porque aparece como 'sequelas de AVC' (engasgo em adulto).
  - Concorrente `/quando-ligar-192/`: Fica com 'quando ligar 192' e o teste SAMU; já liga para a matéria.

### `/noticias/curso-de-primeiros-socorros-basico-para-o-dia-a-dia-em-casa/`

- **Busca:** curso de primeiros socorros básico. 27 matérias já ligam para ela, quase sempre com 'curso de primeiros socorros básico', que é o nome do curso da escola. No Search Console não há nenhuma busca com 'básico': a página tem 286 aparições, 9 cliques, posição 9,3, quase todas em buscas com a marca, que são da matrícula (posição 2,9 no conjunto e 1,3 em 'curso primeiros socorros cruz vermelha rj'), onde a matéria fica na 9,1 sem clique. O papel dela no mapa é receber o nome do curso, para ele não virar link para o guia nem para a escola. Por isso vem antes do guia de primeiros socorros.
  - Concorrente `/matricula-cursos-presenciais/`: Fica com as buscas de curso com a marca; fora do mapa automático (C7).

### `/brigada-de-incendio/`

- **Busca:** brigada de incêndio. Guia novo de 27/11, ainda sem dados. No período, 'brigadista' (24 aparições, posição 10,8) e 'brigadista significado' (19, posição 9,7) caíram na matéria da diferença, que segue como principal para 'é a mesma coisa'. O guia fica com 'brigada de incêndio' e 'curso de brigadista'. O mapa liga 4 matérias para ele.
  - Concorrente `/noticias/bombeiro-civil-ou-brigadista-qual-a-diferenca/`: Mantém o foco na diferença; o link automático em 'brigada de incêndio' (na definição da NT 2-11) leva ao guia.

### `/profissao-cuidador-de-idosos/`

- **Busca:** quanto ganha um cuidador de idosos. Guia novo de 27/11, ainda sem dados. É a única página do site sobre salário, direitos e regulamentação da função. A frase do mapa hoje só aparece em negrito (pergunta frequente da matéria do curso). 'Profissão de cuidador', sozinha, fica fora do mapa porque também serve ao cuidador infantil e ao de pessoa com deficiência; na matéria do curso, o link para o guia entra à mão, na frase sobre o veto de 2019.
  - Concorrente `/noticias/curso-de-cuidador-de-idosos-o-que-faz-e-como-se-capacitar/`: Mantém as seções 'O que o cuidador faz e o que não faz' e 'A profissão é regulamentada?'; o link manual em 'profissão de cuidador' leva ao guia.

### `/curso-de-baba/`

- **Busca:** curso de babá. Guia novo de 27/11, ainda sem dados (as buscas com 'babá' tiveram 3 aparições no período). 'Curso de babá' ainda não aparece nas matérias: entra no mapa para as próximas. 'Babás', sozinha, fica fora, porque 'babá eletrônica' é aparelho. Na matéria de primeiros socorros infantil, o link em 'babás' entra à mão.
  - Concorrente `/noticias/curso-de-primeiros-socorros-infantil/`: Fica com 'primeiros socorros infantil' e recebe, à mão, o link 'babás' para o guia.

### `/plano-familiar-de-emergencia/`

- **Busca:** plano familiar de emergência. Não houve aparições nos 28 dias (o guia está no ar desde 11/11). A matéria /noticias/plano-familiar-de-emergencia-no-rio/ teve 2, de buscas sem relação com o tema. O guia foi feito para esta busca: 3.366 palavras, ficha em PDF e pedido de e-mail, e 32 páginas ligam para ele pelo bloco dos guias; as notas do próprio guia já pedem um link da matéria para ele. Mas todo link no texto vai para a matéria. 'plano familiar de emergência' aparece em 10 matérias; em 9 delas já é link para a matéria (alagamento, deslizamento, vendaval, sirene, SMS 40199, estágios, falta de luz, vazamento de gás e enchente). O kit e a mochila também apontam para a matéria. A regra automática não mexe em texto que já é link, então esses 9 links e os 3 dos guias precisam ter o destino trocado à mão; a troca não aumenta o número de links de nenhuma página. O próprio guia liga para a matéria com a âncora 'plano familiar de emergência no Rio'; com o título novo da matéria, a âncora passa a ser 'o que combinar com a família no Rio antes da chuva forte'. Título do guia sem 'Cruz Vermelha RJ': 'Plano familiar de emergência: como fazer e ficha em PDF' (55).
  - Concorrente `/noticias/plano-familiar-de-emergencia-no-rio/`: Diferenciar o foco: título 'Chuva forte no Rio: o que combinar com a família', com o recorte da cidade (alertas, sirenes, pontos de apoio e telefones). A primeira frase passa a ligar para o guia.
  - Concorrente `/kit-de-emergencia/`: Trocar o destino do link 'plano familiar de emergência' da matéria para /plano-familiar-de-emergencia/.
  - Concorrente `/mochila-de-emergencia/`: Trocar o destino dos links 'plano familiar de emergência' e 'plano familiar' da matéria para /plano-familiar-de-emergencia/.

### `/noticias/sinais-de-deslizamento-de-terra/`

- **Busca:** sinais de deslizamento de terra. Não há aparições na amostra e a página não entra nos totais. Mesmo assim, é a página do tema, e as orientações do Alerta Rio copiadas na sirene e no alerta no celular mandam 'ficar atento a sinais de deslizamento' sem link. 6 páginas ligam para ela. 'sinais de deslizamento' aparece em 3 matérias e vira link em 2 (alerta no celular e sirene); a terceira (probabilidade de escorregamento) já liga.
  - Concorrente `/noticias/probabilidade-de-escorregamento-como-ler/`: Explica o aviso de chance de deslizamento do Alerta Rio e complementa esta matéria. Ganha link de volta do deslizamento (ver links).

### `/verao-seguro/`

- **Busca:** verão seguro no rio. Não houve aparições nos 28 dias (o guia está no ar desde 11/11). Foi feito para calor e praia no verão do Rio. 32 páginas ligam para ele, quase todas pelo bloco dos guias. 'verão seguro' não aparece em matérias hoje, só nas páginas do site. Título sem 'Cruz Vermelha RJ': 'Verão seguro no Rio: calor, praia e sol' (39).
  - Concorrente `/noticias/onda-de-calor-o-que-fazer-para-se-proteger/`: Fica com 'onda de calor: o que fazer' e não tem link para o guia. Acrescentar uma frase sobre os níveis de calor da Prefeitura (Calor 1 a 5), com fonte em https://cor.rio/niveis-de-calor/ (responde e traz os 5 níveis), e link para /verao-seguro/#niveis-de-calor (a seção existe).

### `/queimaduras/`

- **Busca:** queimadura o que fazer. Guia de 12/11, ainda sem dado no Search Console. É a página principal para queimadura em geral; as matérias da água-viva e do choque ficam com os casos específicos. 'queimaduras' aparece em 8 matérias e 'queimadura' em 4 que não ligam para o guia (cursos, choque elétrico, pilar de primeiros socorros). A regra deve preferir a frase mais longa: em 'queimadura de água-viva', o link é para a matéria da água-viva.
  - Concorrente `/noticias/primeiros-socorros-o-que-fazer-nas-emergencias-mais-comuns/`: A seção 'Queimadura' fica como resumo e passa a ligar para o guia em 'queimadura por calor' (ver links).

### `/rcp-e-manobra-de-heimlich/`

- **Busca:** manobra de heimlich. Guia de 12/11, ainda sem dado no Search Console. É a única página com o passo a passo; as matérias explicam o que é (DEA, cadeia de sobrevivência) e mandam para cá. Nenhuma matéria liga para ele hoje. 'reanimação cardiopulmonar' aparece em 9 matérias (quase todas de curso), 'compressões no peito' em 2 (cadeia de sobrevivência e pilar) e 'manobras de desobstrução' em 1 (engasgo em adulto). 'manobra de heimlich' e 'massagem cardíaca' aparecem só em guias.
  - Concorrente `/noticias/o-que-e-dea-desfibrilador/`: Não disputa: fica com 'o que é o DEA', e o guia passa a ligar para ela na seção do DEA (ver links).

### `/quando-ligar-192/`

- **Busca:** quando ligar 192. Guia de 11/11, ainda sem dado no Search Console; já recebe 33 links (blocos dos guias e 5 matérias). 'quando ligar para o 192' aparece em 11 matérias que não ligam para ele, mas só 1 ocorrência serve (checklist da Lei Lucas): em 4 é a descrição da fonte do Ministério da Saúde na lista 'Fontes e referências' (raios, leptospirose, onda de calor, dengue), em 5 é intertítulo ou pergunta em negrito e em 1 já está dentro de um link (pilar). A regra tem de pular esses casos. 'quando chamar o samu' só aparece como pergunta em negrito (Alzheimer).

### `/intoxicacao-alimentar/`

- **Busca:** intoxicação alimentar o que fazer. Guia de 12/11, ainda sem dado no Search Console. É a única página do site sobre o tema; o termo não aparece em nenhuma matéria hoje, só nos blocos dos guias. 'intoxicação' sozinha fica de fora porque também é intoxicação por remédio ou por veneno (centro toxicológico).

### `/noticias/afogamento-prevencao-e-o-que-fazer/`

- **Busca:** afogamento o que fazer. Sem dado no período. Entra no mapa por causa do verão. 'afogamento' aparece em 2 matérias sem link (omissão de socorro e pilar) e 'afogamentos' em 1 (curso básico). Também aparece em 4 guias que não ligam para ela (Quando ligar 192, RCP, kit, curso de babá).

### `/noticias/hemorragia-o-que-fazer/`

- **Busca:** hemorragia o que fazer. Matéria nova (30/11), ainda sem dado; hoje só a lista de notícias liga para ela. É a página principal para sangramento grave e passa a receber links da fratura e do kit (ver links). 'controle de hemorragias' aparece em 6 matérias (listas de conteúdo dos cursos, raios, sangramento nasal) e 'sangramento grave' no pilar. 'hemorragia' sozinha fica de fora: pode ser hemorragia nasal (que tem matéria própria) ou cerebral (AVC).
  - Concorrente `/noticias/primeiros-socorros-o-que-fazer-nas-emergencias-mais-comuns/`: A seção 'Sangramento forte' fica como resumo; o mapa automático liga em 'sangramento grave'.

### Páginas principais sem frase no mapa

Ficam fora da regra automática: a matrícula e a escola (achado C7) e as páginas cujas frases ligariam no lugar errado ou não aparecem no texto das matérias. Continuam sendo a página principal da busca, e os links vêm dos guias e dos pacotes.

- `/matricula-cursos-presenciais/` (curso de primeiros socorros rj): O Google já mostra a matrícula: 'curso de primeiros socorros rj' teve 229 aparições, posição 3,3, 22 cliques; com a marca, as buscas de curso de primeiros socorros dão 140 aparições na posição 2,9 e 54 cliques. É a resposta para quem quer se matricular no Rio. Fica sem frases porque, pelo achado C7 do Ad Grants, o noticiário não liga para a matrícula. Os guias e as páginas do site já ligam para ela.
- `/matricula-cursos-presenciais/` (cruz vermelha cursos): É a página que o Google já mostra primeiro e a que mais converte. "cruz vermelha cursos": 252 aparições na posição 3,2, com 64 cliques (25%). "cruz vermelha rj cursos": 68 na 1,5, com 32. "cursos cruz vermelha rj": 39 na 1,5, com 24. "curso de primeiros socorros rj": 229 na 3,3, com 22. "valor do curso de primeiros socorros" (4 na 7,2) é busca de preço, e só esta página tem o preço. A home aparece nas mesmas buscas, mais abaixo: "cruz vermelha cursos" com 99 aparições na 6,1 e 1 clique; "cursos cruz vermelha rj" com 38 na 5,2 e nenhum. /cursos-gratuitos/ também aparece ("cruz vermelha cursos": 50 na 7,1, sem clique). Nenhuma frase entra no mapa automático: pelo achado C7 do Ad Grants, as matérias não ligam para a matrícula, e o próprio lib/site/links-de-assunto.ts proíbe. Ela recebe os links dos guias (/guia-dos-cursos/, /curso-de-primeiros-socorros/ e os outros de curso e profissão).
- `/cuidador-de-idosos/` (como cuidar de idoso em casa): Na amostra, o guia teve 21 aparições em 11 buscas, quase todas de cuidado com idoso (posições de 4 a 39); as matérias de cuidado quase não aparecem para elas. Com os dois guias novos, este fica com o cuidado em casa. A frase não aparece no texto das matérias, e as matérias de cuidado já trazem a caixa do guia.
- `/noticias/vazamento-de-gas-o-que-fazer/` (cheiro de gás o que fazer): 411 aparições, 0 cliques, posição 7,1. Das 37 aparições da amostra, 22 falam em sentir cheiro de gás ('sentir cheiro de gas do nada' 19, posição 10,4); as buscas com 'vazamento de gás' sozinho ficam nas posições 46 a 63. Por isso a busca principal é a do cheiro, que vai para o começo do título. Quem respirou o gás ('o que fazer quando inalar gas de cozinha', posição 25,3) não tem resposta clara. Só o índice /noticias/ liga para ela: é a página do assunto com menos links. Nenhuma frase serve à regra automática hoje: 'vazamento de gás' e 'cheiro de gás' só aparecem na própria matéria. O link novo vem de /queimaduras/, à mão (ver links). A editoria sai 'Rio de Janeiro', porque o padrão de Emergências e clima não reconhece 'vazamento de gás'.
- `/el-nino/` (el niño como se preparar): 11 aparições na amostra, 0 cliques: 'el nino 2026 como se preparar' 4 (posição 11,2) e 'como se preparar para o el nino' 3 (posição 7,3). O guia é de 24/11/2026, e 28 páginas ligam para ele pelo bloco dos guias. 'el niño' não aparece em nenhuma matéria hoje e não entra na regra automática: nas páginas, 'Força-Tarefa Humanitária – Ações El Niño' é o nome da ação da filial (/quem-somos/, /cursos-gratuitos/, /voluntariado/) e não deve virar link para o guia, e a regra não distingue um caso do outro.
- `/doe/` (doação cruz vermelha): /doe/ é a primeira nessas buscas (posição 1,6 a 2,6) e tem 243 aparições na 7,0, com 11 cliques. Atrás aparecem a home (4,6 e 3,5) e a Campanha do Agasalho (8,8 a 10). Toda matéria já tem o botão "Doe para a filial" na coluna "Como ajudar", e todo guia tem "Doe agora". Dentro do texto, só 2 matérias ligam para /doe/. A do Setembro Amarelo liga "como doar" para /doacao.html (301): corrigir à mão (ver links). Nenhuma frase entra no mapa automático. "doação em dinheiro" e "doação por pix" aparecem em 1 matéria cada (já com link), mas são genéricas: num aviso de golpe ("golpistas pedem doação por PIX") ou num apelo de outra entidade, virariam link para a doação da filial. "página de doação" só aparece numa matéria parcial, já dentro de link. "como doar" pegaria "como doar sangue". O texto certo para um link novo é "doar para a Cruz Vermelha Brasileira Rio de Janeiro", que ainda não aparece em matéria.
- `/campanha-agasalho.html` (cruz vermelha doação de roupas): Hoje o Google mostra /doe/ primeiro ("cruz vermelha doação de roupas": 5 aparições na 1,8, sem clique) e a campanha depois (7 na 3,7). Mas /doe/ é só para dinheiro e fala de roupas apenas na FAQ do fim. A Campanha do Agasalho é a página que responde, e é para ela que a FAQ de /doe/ e a da home mandam quem quer doar roupas. Ela também aparece em "campanha do agasalho" (5 na 5,2). /doe/ pega "doação de roupas rio de janeiro" (9 na 12,1), sem clique. "campanha do agasalho" não aparece em nenhuma matéria, por isso não há frase para o mapa. "onde doar roupas usadas" fica fora: a campanha recebe só roupa de frio, cobertor e calçado. Roupa usada em geral é do bazar, cuja página ainda tem local, horário e lista a confirmar.
- `/` (cruz vermelha rj): A home é a primeira e leva o clique. "cruz vermelha rj": 530 aparições na 1,1, com 85 cliques (16%). "cruz vermelha rio de janeiro": 142 na 1,8, com 14. "cruz vermelha centro": 103 na 1,1, com 4 (3,9%). A matrícula aparece em segundo nessas buscas (317, 106 e 84 aparições, na 8,8 a 9,6, com 5 cliques), e /quem-somos/ em terceiro (41 e 18 na 12). Não há frase no mapa: a home já recebe link do logotipo e do menu em todas as páginas, e ligar o nome da filial em cada matéria só faria ruído.
- `/noticias/idade-minima-para-ser-voluntario/` (idade mínima para ser voluntário): 319 aparições, 9 cliques, posição 3,5: a página já vai bem. Nenhuma outra matéria fala de idade mínima para ser voluntário. "Idade mínima" sozinha não serve para link automático, porque aparece em outras 11 matérias de curso e de profissão ("idade mínima de 18 anos" do bombeiro civil, do brigadista e do cuidador). Os links para esta página ficam manuais.
- `/noticias/voluntariado-conta-como-horas-complementares/` (voluntariado conta como horas complementares): Página feita para a busca. Na amostra do Search Console são 10 aparições, das quais 4 de "trabalho voluntário com certificado de horas", na posição 5,5. Nenhuma outra matéria usa "horas complementares", "atividades complementares" ou "certificado de horas", então não há frase para o link automático.
- `/noticias/voluntariado-depois-dos-60/` (voluntariado para idosos depois dos 60): Página feita para a busca. Só 2 aparições na amostra ("voluntariado idosos", posição 11). Nenhuma outra matéria usa "depois dos 60" ou "voluntariado para idosos".
- `/en/news/henry-dunant-who-was-the-founder-of-the-red-cross/` (henry dunant (inglês)): 7.755 aparições, 17 cliques, posição 5,1. "Henry dunant" tem 3.064 aparições na posição 2,3 (9 cliques), "henri dunant" tem 297 na 1,3, "jean henry dunant" tem 294 na 1,8 e "henry dunant red cross", 171 na 4,4. Os cliques da amostra vêm todos de buscas pelo nome: é a página da pessoa. As páginas em inglês não passam pela regra do Palácio, então os links são manuais, em traducoes/en.
- `/en/who-founded-the-red-cross/` (who founded the red cross): É o guia feito para a busca, publicado em 06/11/2026: 732 aparições, 3 cliques, posição 11,6. Hoje o Google mostra a notícia do Dunant para essas buscas, nas posições 8,8 a 10,5, todas com 0 clique: "founder of red cross" 593, "red cross founder" 366, "father of red cross" 146, "founder of the red cross" 99, "who is the founder of red cross" 71, "who founded red cross" 66. O guia fica entre 20 e 35. São duas páginas na mesma busca, e nenhuma ganha clique. Como a notícia não perde nada com isso (0 clique), o plano concentra a busca no guia, que responde melhor: os cinco fundadores, as datas e a cronologia. Só 4 páginas ligam para o guia, contra 14 páginas em inglês (13 notícias e o índice) que ligam para a notícia.
- `/noticias/crescente-vermelho-o-que-e-e-por-que-existe/` (crescente vermelho): 595 aparições, 6 cliques, posição 6,1. "Crescente vermelho" tem 247 aparições na posição 6,7. /movimento-internacional/ também aparece para "crescente vermelho" (7 aparições na 35,7) e não liga para a matéria. Não há frase para o link automático: as 48 matérias que trazem "crescente vermelho" o trazem dentro do nome "Movimento Internacional da Cruz Vermelha e do Crescente Vermelho", e o link cairia no lugar errado. Os links ficam manuais (/movimento-internacional/, /emblema/ e a matéria dos protocolos adicionais).
- `/noticias/ana-nery-quem-foi/` (ana nery): 152 aparições na amostra: "ana nery" tem 84 na posição 9,0 e "a primeira enfermeira do brasil", 28 na 9,0. Nenhuma outra matéria cita Ana Nery. /historia/ cita sete vezes "Ana Nery" e duas "Anna Nery", sem link.
- `/en/international-humanitarian-law/` (international humanitarian law): 526 aparições, 0 clique, posição 40,0. Entre as posições 6 e 15 só aparecem "customary international humanitarian law" (12 na 7,6), "ihl principles" (5 na 6,6), "customary ihl rules" (11 na 12,2) e "international humanitarian law principles" (10 na 15,0). Em site/en, só o guia em espanhol liga para cá com <a>; nenhuma notícia em inglês liga. As páginas em inglês ficam fora da regra do Palácio.
- `/es/derecho-internacional-humanitario/` (dih significado (espanhol)): 463 aparições, 0 clique, posição 22,5. Entre as posições 9 e 15 estão "dih significado" (23 na 9,3), "dih traduccion" (5 na 9,4) e "que significa dih" (15 na 14,9). "Principios del dih" tem 25 aparições, mas na posição 54,6. Só a versão em inglês liga para cá com <a>; a portuguesa só declara o hreflang.
- `/en/news/geneva-conventions-what-they-are-and-what-they-protect/` (geneva conventions): 1.173 aparições, 0 clique, posição 30,1. As buscas mais perto da primeira página: "why was the geneva convention created" (13 na 11,5), "how many geneva conventions are there" (28 na 16,4), "what are the 4 geneva conventions" (18 na 17,2) e "geneva convention laws" (50 na 19,6).
- `/en/news/icrc-what-is-the-international-committee-of-the-red-cross/` (what is the icrc): 717 aparições, 2 cliques, posição 14,9. "What is the icrc" tem 67 aparições na posição 9,4, "what is icrc" tem 19 na 8,9 e "icrc in full", 18 na 9,7. As três formas de "icrc e ifrc: diferença" somam 12, entre 9,5 e 11.
- `/noticias/armas-proibidas-em-guerra-o-que-diz-o-dih/` (armas proibidas em guerra): 383 aparições, 2 cliques, posição 5,9. "Armas proibidas em guerra" tem 72 aparições na posição 5,1, "armas proibidas na guerra" tem 31 na 4,9 e "armas de guerra proibidas", 19 na 7,8. Só a matéria do crime de guerra liga para ela, e nenhuma outra cita "armas proibidas". O guia de DIH diz "armas e táticas proibidas" sem link: esse link vai à mão.
- `/en/news/basic-first-aid-course-what-to-do-in-the-first-minutes/` (how to start first aid (inglês)): 6.281 aparições, 0 clique, posição 8,4. Dessas, 5.634 vêm de "first aid classes near me" (posição 8,1): gente de fora do Rio procurando aula perto de casa, que esta página não atende e que não é alvo. A busca que ela pode atender é a informativa: "how to start first aid" (281 aparições na 10,3). Há outras três notícias em inglês sobre cursos de primeiros socorros (first-aid-course-learn-the-essentials-in-a-few-lessons, BLS e Lei Lucas), mas só esta aparece com volume. As outras ficam com o foco em curso.

## Como mexer no mapa depois

Página principal nova ou frase nova: acrescente em `LIGACOES_DE_ASSUNTO` (Palácio, `lib/site/links-de-assunto.ts`),
rode `npx tsx scripts/conferir-links-de-assunto.ts` e regere as páginas das notícias. Frase solta de uma palavra só
entra depois de conferida no texto das matérias (lista `PALAVRAS_SOLTAS` do conferidor). Nunca ponha a matrícula ou a
escola como página principal (achado C7 do Ad Grants).
