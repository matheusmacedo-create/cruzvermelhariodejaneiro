# Fila de atualização das matérias (pacotes de 01/12/2026)

Um pacote por matéria, no modo "atualizar" do Palácio Virtual, em `pacotes/<endereço>.json`. Cada um foi escrito a partir do plano revisado e conferido por um revisor cético, que abriu as fontes novas. Todos passam pela validação do próprio Palácio (`validarAtualizacao`) e pelo conferidor da rodada: o endereço não muda, a editoria não muda, sem "Cruz Vermelha RJ" novo e sem link novo para a matrícula ou a escola.

**Como importar:** Publicações → Importar pacote → escolha o arquivo `.json` da matéria → confira o resumo do que muda → confirme. A matéria publicada é republicada no mesmo endereço. Sem fotos novas: as fotos atuais ficam.

**Antes de importar:** 9 destes pacotes são de matérias cujo pacote no Palácio não guarda o endereço (marcadas com ⚑ abaixo). A importação só acha essas matérias depois que o PR do Palácio com a mudança em `app/actions/atualizar-pacote.ts` estiver na `main`. Importe as outras quando quiser; essas, depois do merge.

**Na mesma hora:** a das Convenções de Genebra e a dos prisioneiros de guerra (os títulos trocam de lugar a palavra "Convenção de Genebra").

Prioridade: 1 = fazer já, 2 = depois, 3 = se sobrar tempo, — = só links ou números (sem mudança de título ou abertura).

## `/noticias/o-que-fazer-quando-alguem-desmaia/`

Prioridade 1 · 2820 aparições, 9 cliques, posição 8,2 · pacote: `pacotes/o-que-fazer-quando-alguem-desmaia.json` · revisão: corrigido

- **Título:** O que fazer quando alguém desmaia: a primeira medida → **O que fazer quando alguém desmaia: primeiros socorros**
- **Linha fina nova:** Quando alguém desmaia, deite ou sente a pessoa onde ela não possa cair e levante as pernas dela. Se ela não voltar a responder logo, ligue 192.
- Título novo: 'O que fazer quando alguém desmaia: primeiros socorros' (53 caracteres). A editoria continua 'Primeiros socorros'.
- Linha fina nova, igual à do plano (143 caracteres).
- Abertura nova, como no plano: deitar ou sentar a pessoa, levantar as pernas se ela respira normalmente e não se machucou, ligar 192, olhar a respiração por até 10 segundos e começar as compressões no peito se ela não respirar normalmente. O Palácio vai ligar 'compressões no peito' sozinho a /rcp-e-manobra-de-heimlich/.
- Em 'Antes do desmaio': as manobras de contrapressão da IFRC e as pernas levantadas de 30 a 60 graus.
- Seção nova 'E se a pessoa não acordar?', antes de 'Quando ligar para o 192'.
- Pergunta frequente nova: 'Como ajudar uma pessoa desmaiada a acordar?', com link do NHS.
- Nas fontes, a linha da IFRC foi completada e entrou a linha do NHS.
- **Para o responsável decidir ou conferir:**
  - O link da Biblioteca Virtual em Saúde (https://bvsms.saude.gov.br/sindrome-vasovagal/) responde 403 (acesso recusado) daqui também. Precisa ser aberto no navegador antes de publicar. Ele já estava na matéria e não mudou.
  - O redator não fez o segundo item de número do plano: trocar 'verifique a respiração dela' por 'olhe por até 10 segundos...' em 'Quando ligar para o 192'. O motivo dele é que os 10 segundos já aparecem na abertura e na seção nova logo acima. Aceitei, mas quem decide é o responsável.
  - O NHS (Reino Unido, em inglês) é fonte nova. O plano não o previa, mas ele foi preciso para sustentar 'levantar as pernas de quem já desmaiou'. Há uma diferença pequena entre as fontes: o NHS fala em ouvir a respiração por 'pelo menos' 10 segundos, e a IFRC em 'até' 10. A matéria usa só os 10 segundos da IFRC.

## ⚑ `/noticias/homologacao-de-bombeiro-civil-no-cbmerj-como-funciona/`

Prioridade 1 · 2305 aparições, 45 cliques, posição 5,6 · pacote: `pacotes/homologacao-de-bombeiro-civil-no-cbmerj-como-funciona.json` · revisão: corrigido

- **Título:** Homologação de bombeiro civil no CBMERJ: como funciona → **Homologação de bombeiro civil no CBMERJ: como consultar**
- **Linha fina nova:** Onde consultar se a turma do bombeiro civil foi homologada pelo CBMERJ, quem pede a homologação, o que ela comprova e por quanto tempo vale.
- Título: 'Homologação de bombeiro civil no CBMERJ: como consultar' (55 caracteres). A editoria continua Cursos e formação.
- Linha fina nova, a do plano (140 caracteres): onde consultar, quem pede, o que a homologação comprova e por quanto tempo vale.
- Abertura nova: onde consultar (link para a Relação de cadastrados da DGST), o que é a homologação, quem pede (a empresa formadora) e que ela dá 2 anos de habilitação. Nesta revisão, a 1ª frase foi dividida em duas.
- As duas últimas frases do antigo 1º parágrafo ficaram num parágrafo logo abaixo. O link 'curso de bombeiro civil' agora vai para /curso-de-bombeiro-civil/; a matéria do curso continua ligada em 'Onde aprender na prática'.
- Seção nova 'Como consultar a homologação': o passo a passo na Relação de cadastrados; se o nome não aparecer, perguntar à formadora (NT 1-01, item 6.1.17.1); a relação das empresas cadastradas, com as formadoras no item 05.
- Pergunta frequente: 'valida periodicamente' virou o número, atualização de no mínimo 24 horas-aula feita em até 2 anos.
- Pergunta frequente nova: 'O CBMERJ emite carteira de bombeiro civil?' A resposta é não (NT 1-01, item 6.1.17.4).
- Fontes: entraram a NT 1-01 e as duas páginas da DGST.
- **Para o responsável decidir ou conferir:**
  - A página da DGST também busca o aluno por nome e por CPF. Isso não entrou, porque não está no plano e essas páginas não foram abertas. Pode servir numa próxima atualização.
  - O parágrafo que ficou logo abaixo da abertura começa com 'Quem pretende atuar no estado precisa entender essa sequência...'. Com a abertura nova, 'essa sequência' se refere a curso, homologação pela empresa e habilitação por 2 anos. Ainda faz sentido, mas vale ler o trecho em voz alta.

## `/noticias/curso-de-suporte-basico-de-vida-o-que-e-e-quem-deveria-fazer/`

Prioridade 1 · 2057 aparições, 11 cliques, posição 7,7 · pacote: `pacotes/curso-de-suporte-basico-de-vida-o-que-e-e-quem-deveria-fazer.json` · revisão: corrigido

- Título e linha fina continuam os mesmos, como o plano pede.
- Abertura nova: 'SBV significa Suporte Básico de Vida', com o 192 e o 193 e a equipe das ambulâncias de suporte básico e de suporte avançado do SAMU 192. O link vai para o Ministério da Saúde.
- Frase vaga trocada pelo número: o curso tem 4 horas, metade das 8 horas do Primeiros Socorros Básico. Os dois números já estavam na matéria.
- Link manual 'cadeia de sobrevivência', em negrito, para /noticias/cadeia-de-sobrevivencia-o-que-e/.
- Link da cartilha da Anvisa no trecho 'analisa sozinho o ritmo do coração'.
- Pergunta frequente nova, a primeira da lista: 'O que significa SBV na enfermagem?', com link para o Ministério da Saúde.
- Fontes: o SAMU que dava 404 trocado por gov.br/saude/pt-br/composicao/saes/samu-192. Entraram a cartilha da Anvisa e a página do CBMERJ (193), esta última acrescentada nesta revisão.
- **Para o responsável decidir ou conferir:**
  - Na seção 'Leigo pode usar o DEA?', a frase 'Pode, e o equipamento foi pensado para isso' já estava no texto e o pacote não a mudou. A cartilha da Anvisa diz que foi feita para 'profissionais de saúde, socorristas e demais usuários treinados'. A frase lembra a que o revisor do plano tirou da matéria do DEA. O link novo da Anvisa fica só no trecho que a cartilha confirma, mas vale você decidir se ela fica.
  - O 1º parágrafo ficou longo: cerca de 110 palavras em 4 frases (a abertura do plano mais a troca do número, como o plano pede). Se quiser facilitar a leitura no celular, a frase do curso de 4 horas pode virar um parágrafo à parte.
  - A busca 'SBV na educação física' continua sem resposta: o plano não traz texto nem fonte para ela.

## `/noticias/curso-de-bombeiro-civil-o-que-faz-e-como-se-formar/`

Prioridade 1 · 1789 aparições, 12 cliques, posição 8,1 · pacote: `pacotes/curso-de-bombeiro-civil-o-que-faz-e-como-se-formar.json` · revisão: corrigido

- **Título:** Bombeiro civil: o que faz e como é o curso de 80h no RJ → **Quanto tempo dura o curso de bombeiro civil no RJ**
- **Linha fina nova:** No Rio, o curso de formação de bombeiro civil tem no mínimo 80 horas-aula, em até 4 meses. Veja as quatro provas, a homologação e a atualização a cada 2 anos.
- Título: 'Quanto tempo dura o curso de bombeiro civil no RJ' (49 caracteres). Era 'Bombeiro civil: o que faz e como é o curso de 80h no RJ'. A editoria continua Cursos e formação.
- Linha fina (158 caracteres): 80 horas-aula em até 4 meses, quatro provas, homologação e atualização a cada 2 anos.
- Abertura nova, em frases curtas: 80 horas-aula, no máximo 4 meses, até 8 horas-aula por dia, NT 2-11 com link (item 5.6.1), quatro provas (5.6.7), homologação e atualização de no mínimo 24 horas-aula (5.6.2 e 5.6.3).
- A frase 'Quem pensa em fazer um curso de bombeiro civil precisa conhecer essas regras antes de escolher onde estudar.' ficou num parágrafo só dela, logo depois da abertura. É ali que a regra automática liga para /curso-de-bombeiro-civil/.
- Na lista das três funções, o 'treinamento mais curto' do brigadista virou 'no Rio, faz um curso de no mínimo 16 horas-aula (o do bombeiro civil tem no mínimo 80)'.
- Nova pergunta frequente, a primeira da lista: 'Quanto tempo dura o curso de bombeiro civil?'. Traz as regras da NT 2-11 e o aviso de que valem no estado do Rio.
- Na seção de fontes, a descrição da NT 2-11 passou a citar a duração da formação (5.6.1), o curso do brigadista (5.6.4) e as provas (5.6.7).
- **Para o responsável decidir ou conferir:**
  - Na pergunta frequente nova, o plano pedia 'cada estado define a sua carga horária'. Sem fonte para isso, ficou 'Em outro estado, confira a norma do Corpo de Bombeiros local'. Confirme se essa orientação genérica pode ficar.
  - A abertura do plano diz 'a cada 2 anos'. A norma diz 'em prazo máximo de 2 anos' desde a formação ou a última atualização, e o corpo da matéria já diz 'a cada, no máximo, 2 anos'. É uma simplificação aceitável, mas o responsável pode querer 'em até 2 anos'.
  - Saiu da abertura a descrição da profissão (onde o bombeiro civil atua, profissão regulamentada por lei federal). Ela continua nas seções 'Bombeiro civil, bombeiro militar e brigadista', 'O que a Lei nº 11.901/2009 estabelece' e 'Onde o bombeiro civil trabalha'.
  - Abrir no navegador o link do Planalto antes de publicar.

## `/noticias/suspeita-de-fratura-o-que-fazer/`

Prioridade 1 · 1376 aparições, 4 cliques, posição 5,2 · pacote: `pacotes/suspeita-de-fratura-o-que-fazer.json` · revisão: aprovado

- **Título:** Fratura: o que fazer na suspeita até o socorro chegar → **Suspeita de fratura: o que fazer até o socorro chegar**
- **Linha fina nova:** Suspeita de fratura: deixe o braço ou a perna parados, apoiados na posição em que estão, e ponha gelo envolto em pano. Veja quando ligar 192 ou 193.
- Título novo (53 caracteres), começando pela busca 'suspeita de fratura'.
- Linha fina nova (148 caracteres): braço ou perna parados e apoiados, gelo envolto em pano, quando ligar 192 ou 193.
- Abertura nova: deixar parado na posição encontrada e apoiar onde dói menos. Se for o braço, a pessoa pode segurá-lo. Gelo envolto em pano por até 20 minutos. Não pôr o osso no lugar. Com dor forte, deformidade, osso à mostra ou sangramento, 192 ou 193.
- Seção nova 'Braço ou perna: em que posição deixar' (IFRC): posição encontrada ou a que dói menos, membro elevado contra o inchaço, gelo sempre envolto em pano, por até 20 minutos, parando se doer demais.
- Fratura exposta: a prioridade é conter o sangramento e manter o membro parado. Link manual de 'sangramento' para /noticias/hemorragia-o-que-fazer/.
- Pergunta frequente nova: 'Qual a posição correta para quem tem suspeita de fratura no braço?'.
- Na pergunta 'Posso dar algo para a dor?': gelo ou algo frio, envolto em pano, por até 20 minutos, também ajuda.
- **Para o responsável decidir ou conferir:**
  - O título muda para 'Suspeita de fratura: o que fazer até o socorro chegar' (53 caracteres), como o plano pede. A editoria continua 'Primeiros socorros'. O endereço (slug) não muda.

## `/noticias/lei-do-voluntariado-o-que-diz-a-lei-9608/`

Prioridade 1 · 1210 aparições, 9 cliques, posição 6,4 · pacote: `pacotes/lei-do-voluntariado-o-que-diz-a-lei-9608.json` · revisão: corrigido

- **Linha fina nova:** A Lei 9.608/1998, com a redação de 2016, em linguagem simples: o que é serviço voluntário, por que não há salário, o termo de adesão e o ressarcimento.
- Linha fina nova (151 caracteres): a Lei 9.608/1998 com a redação de 2016, em linguagem simples, o serviço voluntário, por que não há salário, o termo de adesão e o ressarcimento.
- A frase 'A redação atual vem da Lei nº 13.297, de 2016' saiu da seção da definição e virou uma seção curta, 'A lei mudou?'. Ela traz três pontos. Em 2016, 'assistência social, inclusive mutualidade' passou a 'assistência à pessoa'. Em 2003 entrou o art. 3º-A, com auxílio de até R$ 150, por até seis meses, para voluntários de 16 a 24 anos de famílias com renda de até meio salário mínimo por pessoa. Esse artigo foi revogado por uma MP de 2007 e pela Lei 11.692/2008. Hoje a lei prevê só o ressarcimento do art. 3º. A seção tem link para o texto compilado no Planalto.
- Saiu a promessa vencida de que o termo 'terá um artigo próprio neste site'. No lugar, há um link com a âncora 'termo de adesão ao serviço voluntário' para /noticias/termo-de-adesao-de-voluntario-o-que-e-e-o-que-deve-ter/. É o único link desta matéria para o termo.
- Pergunta frequente nova: 'A lei do voluntariado foi atualizada?'.
- Na seção de fontes, a descrição da Lei 9.608 ganhou o art. 3º-A e a revogação.
- Os links para a matéria do salário e para o CBFI não foram feitos à mão. A regra automática do Palácio cria os dois.
- **Para o responsável decidir ou conferir:**
  - Na lista da seção 'A lei mudou?', 2016 vem antes de 2003. A ordem não é cronológica, mas foi mantida: a mudança de 2016 é a que vale hoje. O responsável pode inverter se preferir.
  - O link do Planalto é intermitente para robôs (quatro respostas vazias antes de abrir). Ele já estava na matéria e não foi trocado.

## `/noticias/falta-de-luz-o-que-fazer/`

Prioridade 1 · 1026 aparições, 0 cliques, posição 7,7 · pacote: `pacotes/falta-de-luz-o-que-fazer.json` · revisão: aprovado

- **Título:** Acabou a luz? O que fazer até a energia voltar → **Acabou a luz? O que fazer e para quem ligar até ela voltar**
- **Linha fina nova:** Só na sua casa? Veja o disjuntor. No bairro todo? Ligue para a distribuidora pelo número da conta de luz e anote o protocolo. À noite, use lanterna.
- Título: 'Acabou a luz? O que fazer e para quem ligar até ela voltar' (58 caracteres). Linha fina nova, com 148 (texto do plano). A editoria não muda.
- Abertura nova do plano: vizinhos e disjuntor, distribuidora pelo número da conta de luz com protocolo, lanterna e não vela, aparelhos fora da tomada, geladeira fechada, 193 e 192.
- O link do SAMU, que dava 404, foi trocado por gov.br/saude/pt-br/composicao/saes/samu-192, no texto e nas fontes.
- Duas perguntas frequentes novas: 'Para quem ligar quando acaba a luz?' e 'Acabou a luz de noite: o que fazer?' (com o material de alagamentos do MDR).
- O PDF 'Como agir? Alagamentos' do MDR entrou nas fontes.
- O link 'plano familiar de emergência' passou a apontar para o guia /plano-familiar-de-emergencia/. Nenhuma distribuidora foi citada por nome nem por telefone.

## `/noticias/omissao-de-socorro-o-que-diz-a-lei/`

Prioridade 1 · 853 aparições, 6 cliques, posição 5,9 · pacote: `pacotes/omissao-de-socorro-o-que-diz-a-lei.json` · revisão: aprovado

- **Título:** Omissão de socorro: o que diz a lei a quem presencia → **Omissão de socorro: o que diz o art. 135 do Código Penal**
- **Linha fina nova:** Omissão de socorro é crime (art. 135 do Código Penal): o que a lei pede a quem presencia uma emergência, a pena e por que ligar 192 ou 193 já é ajudar.
- Título novo: 'Omissão de socorro: o que diz o art. 135 do Código Penal' (56 caracteres). A editoria continua 'Rio de Janeiro'.
- Linha fina nova, igual à do plano (151 caracteres).
- Abertura trocada pela do plano, depois da foto, que ficou onde estava. Com isso saiu da abertura o link para o curso pago (achado C7). O curso continua em 'Onde aprender na prática'.
- O endereço morto do SAMU foi trocado pelo atual no texto e nas fontes.
- Link manual em 'afogamento', na frase 'Para incêndio, resgate e afogamento, o telefone é o 193.', para a matéria de afogamento. O link de AVC o Palácio cria sozinho.
- **Para o responsável decidir ou conferir:**
  - O texto do art. 135 e da pena precisa ser conferido no site do Planalto, no navegador, porque o site não respondeu daqui.

## `/noticias/sms-40199-como-receber-alertas-da-defesa-civil-no-rio/`

Prioridade 1 · 825 aparições, 2 cliques, posição 7,7 · pacote: `pacotes/sms-40199-como-receber-alertas-da-defesa-civil-no-rio.json` · revisão: aprovado

- **Título:** SMS 40199: como receber alertas da Defesa Civil no Rio → **SMS 40199 da Defesa Civil: como cadastrar o seu CEP**
- **Linha fina nova:** Envie o seu CEP por SMS para 40199 e receba grátis os alertas da Defesa Civil. Veja como consultar, cancelar, cadastrar mais de um CEP e usar o WhatsApp.
- Título: 'SMS 40199: como receber alertas da Defesa Civil no Rio' virou 'SMS 40199 da Defesa Civil: como cadastrar o seu CEP' (51 caracteres). A editoria continua Emergências e clima.
- Linha fina nova, a do plano (153 caracteres).
- Primeiro parágrafo trocado pela abertura do plano, letra por letra, com link para a página 'Alertas de Desastres' do MDR. A frase que compara com o alerta no celular, e o link dela, continuam logo depois, num parágrafo curto.
- Passo 2 do cadastro: pede só os números do CEP. Diz que a Prefeitura aceita com hífen, mas a Defesa Civil do Estado pede só números, sem espaços e sem símbolos.
- 'A página não detalha outros comandos' e a dúvida sobre cobrança da operadora viraram: envie AJUDA para receber a lista de comandos, e o serviço é totalmente gratuito, segundo o MDR.
- Telegram: o texto agora diz para procurar o contato 'Defesa Civil Alertas', mandar um 'olá' e seguir os passos, segundo o MDR.
- Seção 'De qual órgão é cada canal' reescrita, como o plano pede. O 40199 faz parte do sistema federal de alertas: por ele, estados, DF e municípios mandam os avisos, e qualquer pessoa no país pode se cadastrar (MDR). Saíram 'valem para o município' e 'consulte a Defesa Civil local'. O link da Defesa Civil do Estado agora vai direto para 'Receba alertas SMS'.
- O link 'plano familiar de emergência' agora vai para o guia /plano-familiar-de-emergencia/.
- Perguntas frequentes: a do cadastro pede só números; a de mais de um CEP diz 'quantos quiser', segundo o MDR; e entrou a pergunta 'O 40199 é confiável?'.
- Duas fontes novas na lista: 'Alertas de Desastres', do MDR, e 'Receba alertas SMS', da Defesa Civil do Estado.
- 'sirenes em comunidades' fica como está; a regra automática liga a frase à matéria da sirene. midias: [].
- **Para o responsável decidir ou conferir:**
  - A grafia 'ai40199', a busca mais vista, não entrou. Antes, alguém da equipe precisa conferir num celular cadastrado como o remetente aparece na tela.
  - 'O serviço é federal' e 'sistema federal de alertas': a página do MDR não usa a palavra 'federal'. Ela descreve o serviço do próprio ministério, pela IDAP, por onde estados, DF e municípios mandam os alertas. O revisor do plano aceitou essa leitura. O responsável decide se mantém.
  - A página do Carioca Digital bloqueia o curl. Vale abrir no navegador e conferir se ela ainda aceita o CEP com hífen, como diz o passo 2.
  - A página da Defesa Civil do Estado indica outro Telegram (link do CEMADEN-RJ) e, no WhatsApp, pede nome, telefone, e-mail, instituição e município. O texto da matéria segue o caminho do MDR e da Prefeitura e não fala disso. O responsável decide se vale citar.

## `/noticias/choque-eletrico-o-que-fazer/`

Prioridade 1 · 729 aparições, 0 cliques, posição 7,8 · pacote: `pacotes/choque-eletrico-o-que-fazer.json` · revisão: corrigido

- **Título:** Choque elétrico: o que fazer, mesmo quando parece leve → **Choque elétrico: o que fazer depois, mesmo quando é leve**
- **Linha fina nova:** Levou ou viu alguém levar um choque, mesmo leve? Desligue a energia antes de tocar na pessoa e ligue 192: o SAMU atende choque elétrico. Veja o que fazer.
- Título novo: 'Choque elétrico: o que fazer depois, mesmo quando é leve' (56 caracteres). A editoria continua 'Primeiros socorros'.
- Linha fina nova, igual à do plano (154 caracteres).
- Abertura trocada pela do plano, com link do Ministério da Saúde para a página do SAMU.
- Seção nova 'Levei um choque leve: e agora?': o que fazem os Bombeiros de MT (com link), ligar 192 e contar o que aconteceu, e avisar se ficou queimadura.
- Fonte dos Bombeiros de MS e de MT na frase do disjuntor ou da chave geral.
- O endereço morto do SAMU foi trocado pelo atual no texto. Nas fontes, as duas linhas do SAMU viraram uma só.
- Duas fontes novas na lista: os Bombeiros de MS e os de MT.
- **Para o responsável decidir ou conferir:**
  - O primeiro parágrafo cita 'a IFRC' só pela sigla e sem link, como está no plano. O nome completo e o link vêm na seção seguinte. O responsável decide se vale pôr o link já na abertura.

## ⚑ `/noticias/alerta-da-defesa-civil-no-celular-como-funciona-no-rio/`

Prioridade 1 · 699 aparições, 4 cliques, posição 8,3 · pacote: `pacotes/alerta-da-defesa-civil-no-celular-como-funciona-no-rio.json` · revisão: corrigido

- **Título:** Alerta da Defesa Civil no celular: como funciona no Rio → **Alerta da Defesa Civil no celular: o que fazer ao receber**
- **Linha fina nova:** Tocou alerta da Defesa Civil no celular? Leia até o fim e siga a orientação. Veja como funciona, por que o seu pode não tocar e como evitar golpe.
- Título: 'Alerta da Defesa Civil no celular: o que fazer ao receber' (57 caracteres). O endereço não muda: mestre.slug informa o slug publicado.
- Linha fina nova, com 146 caracteres e sem o SMS 40199 (texto do plano).
- Primeiro parágrafo trocado pela abertura do plano: o que fazer ao receber, sem cadastro e sem cobrança, celulares de 2020 em diante com 4G ou 5G, aviso de golpe, Alerta Rio.
- Na primeira frase de 'O que é o Defesa Civil Alerta' voltou a explicação de que a tecnologia se chama *cell broadcast*, que estava no parágrafo retirado.
- 'Durante a implantação' virou: 'O serviço começou em 10 de agosto de 2024, em 11 municípios-piloto, e vem sendo ampliado... segundo o MDR. Nessa fase, também podem ser enviados alertas de demonstração.' Tem link para Alertas de desastres do MDR.
- Duas perguntas frequentes novas no começo da lista: 'Recebi um alerta... É verdade?' (destaque na tela, sirene e vibração nos avisos de risco à vida, sem cobrança) e 'Onde vejo se há alerta valendo hoje?' (Alerta Rio, e a pesquisa do Google segundo o MDR).
- A página Alertas de desastres do MDR entrou nas fontes.
- Os links de 'sinais de deslizamento' e 'ventos fortes ou raios' ficam com a regra automática (o conferidor confirmou).
- **Para o responsável decidir ou conferir:**
  - Antes de confirmar a importação, veja se a tela de conferência mostra o endereço antigo (/noticias/alerta-da-defesa-civil-no-celular-como-funciona-no-rio/). Se aparecer 'Nenhum pacote em Publicações tem o endereço...', nada foi alterado. Nesse caso, gravar o slug no mestre é escrita no banco do Palácio e pede autorização do responsável.
  - A frase 'Acompanhe os avisos da cidade no Alerta Rio', na pergunta 'Onde vejo se há alerta valendo hoje?', vem do plano. O site do Alerta Rio bloqueia a leitura automática, e eu não confirmei no ar o que a página mostra hoje.

## `/noticias/picada-de-escorpiao-o-que-fazer/`

Prioridade 1 · 641 aparições, 3 cliques, posição 11,5 · pacote: `pacotes/picada-de-escorpiao-o-que-fazer.json` · revisão: corrigido

- **Linha fina nova:** Picada de escorpião: lave com água e sabão e leve a pessoa ao hospital sem demora, ainda mais se for criança. O soro é de graça no SUS. Veja os sinais.
- Linha fina nova (151 caracteres): lavar com água e sabão, levar ao hospital sem demora, ainda mais se for criança, e o soro é de graça no SUS.
- Abertura nova com o primeiro gesto (acalmar, afastar do animal, lavar com água e sabão, levar ao hospital de referência), com link para a FAQ do Ministério da Saúde. Também diz que criança vai na hora, 192 ou 193 em emergência, nada de remédio por conta própria e que o soro é de graça no SUS.
- Saiu 'Este texto não indica remédio nem nada para passar ou fazer no local da picada'. No lugar entrou a orientação de lavar com água e sabão (Ministério da Saúde), sem passar mais nada e sem dar remédio.
- Sintomas gerais 'em até duas a três horas', em vez de 'poucas horas', com link da página de escorpiões do Ministério.
- Centro de intoxicações do estado: Centro de Controle de Intoxicações de Niterói, 0800 722 6001. Link para a página oficial dos CIATox, e o telefone também na pergunta 'Para quem ligar'.
- A pergunta do soro virou 'Mordida de escorpião: o que tomar? O soro é gratuito?'. Resposta: não tomar remédio por conta própria. O tratamento é feito só no SUS, de graça, e nem todo hospital tem soro. Tem link para /acidentes-em-casa/#onde-levar.
- Duas fontes novas no fim: a FAQ de escorpiões e a página dos CIATox.
- **Para o responsável decidir ou conferir:**
  - O parágrafo 'Lave o local com água e sabão, como orienta o Ministério da Saúde...' repete quase igual a primeira frase da abertura nova. Os dois textos vêm do plano. Se o responsável preferir, dá para tirar o link repetido para a FAQ nesse segundo parágrafo.
  - Na abertura, 192/193 e 'crianças correm mais risco' têm fonte na página de escorpiões, que está linkada mais abaixo e nas fontes. O link da abertura vai só para a FAQ.

## `/noticias/armas-proibidas-em-guerra-o-que-diz-o-dih/`

Prioridade 1 · 383 aparições, 2 cliques, posição 5,9 · pacote: `pacotes/armas-proibidas-em-guerra-o-que-diz-o-dih.json` · revisão: corrigido

- **Título:** Armas proibidas em guerra: o que diz o DIH → **Armas proibidas em guerra: quais são, segundo o DIH**
- **Linha fina nova:** Armas químicas e biológicas, minas antipessoal e balas que se expandem estão proibidas em guerra. Veja os tratados de cada proibição e o que diz o CICV.
- Título: 'Armas proibidas em guerra: quais são, segundo o DIH' (51 caracteres). A editoria continua História e Movimento.
- Linha fina (152 caracteres) que já nomeia as armas proibidas: químicas e biológicas, minas antipessoal e balas que se expandem.
- A abertura do plano entra no lugar do primeiro parágrafo: a lista das armas proibidas vem na primeira frase, e o link para a página do CICV continua.
- Em 'Por que o DIH regula as armas?', saiu a frase que repetia a abertura. A outra frase ficou como era.
- Pergunta frequente nova, a primeira da lista: 'Quais armas são proibidas em guerra?'. A resposta, em frases curtas, dá o tratado de cada proibição e diz que a Convenção de 1980 restringe diversos tipos de munição, tudo segundo o CICV.
- Nada novo sobre munições cluster.

## `/noticias/convencoes-de-genebra-o-que-sao-e-o-que-protegem/`

Prioridade 1 · 333 aparições, 1 cliques, posição 10,4 · pacote: `pacotes/convencoes-de-genebra-o-que-sao-e-o-que-protegem.json` · revisão: corrigido

- **Título:** Convenções de Genebra: o que são e o que protegem → **Convenção de Genebra: o que é e o que protege**
- **Linha fina nova:** São quatro Convenções de Genebra, de 12 de agosto de 1949: protegem feridos, náufragos, prisioneiros de guerra e civis. O Brasil as adotou em 1957.
- Título: 'Convenção de Genebra: o que é e o que protege' (45 caracteres), no singular, como as pessoas buscam. A editoria continua História e Movimento.
- Linha fina (147 caracteres): são quatro Convenções, de 12 de agosto de 1949, quem elas protegem e que o Brasil as adotou em 1957.
- A abertura do plano entra no lugar do primeiro parágrafo. Ela explica o que 'Convenção de Genebra' costuma querer dizer e quem as Convenções protegem. Traz os 196 Estados, com link para as perguntas frequentes do CICV, e o Decreto nº 42.121, de 1957.
- A pergunta frequente que já existia passa a ser 'Quantas Convenções de Genebra existem?': quatro, de 1949, complementadas por três Protocolos Adicionais (dois de 1977 e um de 2005).
- A página de perguntas frequentes do CICV entra na seção de fontes.
- **Para o responsável decidir ou conferir:**
  - O título da matéria dos prisioneiros (prisioneiros-de-guerra-o-que-garante-a-convencao-de-genebra) precisa ser invertido no mesmo dia em que este pacote for publicado, para os dois títulos não começarem com 'Convenção de Genebra'. Aquele pacote não está neste lote.
  - Uma fonte antiga da matéria (o blog Cross-Files) estava anotada como 'sem número de Estados'. Talvez alguém tenha evitado de propósito dar um número. O número 196 agora vem de página oficial do CICV, que eu abri. Confirme que aceita citar o número.

## `/noticias/queimadura-de-agua-viva-o-que-fazer/`

Prioridade 1 · 264 aparições, 1 cliques, posição 7,7 · pacote: `pacotes/queimadura-de-agua-viva-o-que-fazer.json` · revisão: corrigido

- **Linha fina nova:** Queimadura de água-viva ou caravela: compressa gelada de água do mar, vinagre sem esfregar e nunca água doce. Veja quando ligar 192 ou 193.
- Linha fina nova (139 caracteres): compressa gelada de água do mar, vinagre sem esfregar, nunca água doce, e quando ligar 192 ou 193.
- Abertura nova na ordem do Ministério da Saúde, com link: compressa gelada de água do mar ou bolsa fria, nunca água doce, tirar os tentáculos com pinça ou luva, vinagre sem esfregar, atendimento médico. Com falta de ar ou alergia grave, 192 ou 193.
- Seção nova 'O que fazer, segundo o Ministério da Saúde': dor de 30 minutos a 24 horas, primeiros cuidados em lista, nada de água doce, e caso grave pede urgência.
- Na parte da IFRC, um parágrafo explica a diferença: a IFRC começa pelo calor, o Ministério pelo gelo e pelo vinagre, e nos dois nada de água doce fria e nada de esfregar. O texto segue o Ministério.
- Perguntas frequentes ajustadas: 'Água-viva e caravela...' passa a dizer que, segundo o Ministério da Saúde, a orientação é a mesma. 'Quando a picada exige atendimento médico?' abre com a orientação do Ministério.
- Fonte nova no fim: a página do Ministério sobre acidentes por águas-vivas e caravelas.
- **Para o responsável decidir ou conferir:**
  - O diagnóstico do plano diz que a matéria aparece no caderno 'Rio de Janeiro' porque a regra de editoria (lib/site/editorias.ts) não conhece 'queimadura' nem 'água-viva'. O pacote não mexe nisso, porque é mudança de código. O responsável decide se ajusta a regra.
  - Link do guia /queimaduras/ para esta matéria: o plano pede, mas é mudança no repositório do site, fora deste pacote.

## `/noticias/henry-dunant-quem-foi-o-fundador-da-cruz-vermelha/`

Prioridade 2 · 1587 aparições, 8 cliques, posição 4,0 · pacote: `pacotes/henry-dunant-quem-foi-o-fundador-da-cruz-vermelha.json` · revisão: corrigido

- **Linha fina nova:** Henry (ou Henri) Dunant, empresário suíço, fundou a Cruz Vermelha em 1863 com outros quatro cidadãos de Genebra. Recebeu o primeiro Nobel da Paz, em 1901.
- Linha fina nova (154 caracteres): Henry (ou Henri) Dunant, a fundação em 1863 com outros quatro cidadãos de Genebra e o primeiro Nobel da Paz, em 1901.
- Abertura nova. Ela responde 'quem foi' nas primeiras 100 palavras: a grafia Henri, o nascimento em Genebra em 1828, Solferino em 24/6/1859 com cerca de 40 mil soldados mortos ou feridos, a fundação do CICV em 1863 com outros quatro cidadãos, a primeira Convenção em 1864 e o Nobel de 1901.
- Na seção sobre 1859, 'havia milhares de pessoas feridas' virou 'cerca de 40 mil soldados mortos ou feridos ficaram abandonados no campo'. A fonte é a página dos 160 anos do CICV, que a frase já citava.
- Link manual novo em 'primeira Convenção de Genebra', na frase de 1864, para /noticias/convencoes-de-genebra-o-que-sao-e-o-que-protegem/.
- Os links para Solferino e para o DIH não foram feitos à mão. A regra automática do Palácio cria os dois.
- **Para o responsável decidir ou conferir:**
  - A grafia 'Henri' não aparece em nenhuma das três fontes. É uma variante do nome, não um fato, e foi o plano que a pediu (321 aparições no Google). Ela entra uma vez na linha fina e uma vez na abertura.
  - A linha fina diz 'fundou a Cruz Vermelha em 1863'. O que foi fundado em 1863 foi o Comitê Internacional, e o corpo diz isso com exatidão. A simplificação vem do plano e combina com o título.

## ⚑ `/noticias/curso-de-coleta-de-sangue-quem-pode-coletar-e-como-se-capacitar/`

Prioridade 2 · 1428 aparições, 54 cliques, posição 5,3 · pacote: `pacotes/curso-de-coleta-de-sangue-quem-pode-coletar-e-como-se-capacitar.json` · revisão: aprovado

- **Título:** Curso de coleta de sangue: quem pode coletar e a formação → **Curso de coleta de sangue no RJ: quem pode coletar**
- **Linha fina nova:** Curso de coleta de sangue não autoriza ninguém a coletar: depende da profissão e do serviço. O que diz o parecer do Coren-RJ e o que um curso livre acrescenta.
- Título: 'Curso de coleta de sangue no RJ: quem pode coletar' (50 caracteres). Era 'Curso de coleta de sangue: quem pode coletar e a formação'.
- Linha fina (159 caracteres): 'Curso de coleta de sangue não autoriza ninguém a coletar: depende da profissão e do serviço. O que diz o parecer do Coren-RJ e o que um curso livre acrescenta.'
- Abertura nova. Diz que o curso, sozinho, não autoriza ninguém a coletar, resume o parecer do Coren-RJ (o link continua) e diz que a Escola não tem curso com esse nome, com link para /guia-dos-cursos/. Cita a Punção Venosa como tema vizinho, e o link da escola continua com o mesmo texto.
- A seção 'O que um curso livre não faz' subiu inteira para logo depois da abertura, sem mudar o texto.
- Na seção de fontes, entrou o Guia dos cursos da Cruz Vermelha Brasileira Rio de Janeiro.
- **Para o responsável decidir ou conferir:**
  - Abrir no navegador o link do parecer do Coren-RJ antes de publicar.
  - O plano pedia para subir 'o resumo' da seção 'O que um curso livre não faz'. O redator subiu a seção inteira, sem mudar o texto. Confirme se é essa a leitura.
  - /guia-dos-cursos/ agora aparece duas vezes: no link da abertura e na seção de fontes. Não é página de matrícula nem da escola, então não esbarra no achado C7. Se o responsável preferir um link só, basta tirar um dos dois.

## `/noticias/picada-de-cobra-o-que-fazer/`

Prioridade 2 · 781 aparições, 1 cliques, posição 7,7 · pacote: `pacotes/picada-de-cobra-o-que-fazer.json` · revisão: aprovado

- **Linha fina nova:** Picada de cobra, como a de jararaca: ligue 192 ou 193 e deixe a pessoa deitada e parada. Torniquete, corte e sucção podem piorar. Veja o que fazer.
- O título ficou igual, porque o plano não pede título novo.
- Linha fina nova, igual à do plano, com a palavra 'jararaca' (147 caracteres). 'Deitada e parada' já estava no corpo da matéria.
- Número com fonte: o CIATox do Rio é o Centro de Controle de Intoxicações de Niterói, no 0800 722 6001, com link para a lista do Ministério da Saúde.
- Parágrafo novo em 'Lavar o local e buscar atendimento': nem todo hospital tem soro, o Ministério da Saúde recomenda saber qual fica mais perto de casa, e um link para /acidentes-em-casa/#onde-levar.
- Pergunta frequente 'Posso fazer torniquete em picada de cobra?': entrou o que diz o Ministério da Saúde, com link, sobre a jararaca e a amputação.
- Duas fontes novas na lista: as perguntas frequentes sobre acidentes com cobra e a lista dos CIATox, ambas do Ministério da Saúde.

## `/noticias/batalha-de-solferino-a-origem-da-cruz-vermelha/`

Prioridade 2 · 688 aparições, 12 cliques, posição 8,2 · pacote: `pacotes/batalha-de-solferino-a-origem-da-cruz-vermelha.json` · revisão: corrigido

- **Título:** Batalha de Solferino: a origem da Cruz Vermelha → **Batalha de Solferino (1859): a origem da Cruz Vermelha**
- **Linha fina nova:** Em 24 de junho de 1859, na Itália, cerca de 40 mil soldados mortos ou feridos ficaram sem socorro. O que Henry Dunant viu ali deu origem à Cruz Vermelha.
- Título: 'Batalha de Solferino (1859): a origem da Cruz Vermelha' (54 caracteres).
- Linha fina (153 caracteres): 24 de junho de 1859, na Itália, cerca de 40 mil soldados mortos ou feridos ficaram sem socorro.
- A abertura do plano entra no lugar do primeiro parágrafo. Ela traz a data, os exércitos francês e austríaco e o número de cerca de 40 mil mortos ou feridos, com o link para o CICV em 'Comitê Internacional da Cruz Vermelha (CICV)'. Sai 'milhares de pessoas feridas'. A última frase da abertura continua a mesma.
- Link manual do plano, na abertura: 'primeira Convenção de Genebra' vai para /noticias/convencoes-de-genebra-o-que-sao-e-o-que-protegem/.
- Na seção 'O que foi a Batalha de Solferino', saiu a repetição da abertura (data, exércitos, 40 mil). Ficaram as duas frases originais: os serviços de saúde não davam conta, e foi a falta de socorro que fez de Solferino um marco.
- **Para o responsável decidir ou conferir:**
  - O dado dos veterinários (os exércitos da época tinham mais veterinários do que cirurgiões) está na página do CICV. Se quiser esse dado na matéria, ele entra numa atualização própria, porque este plano não o pede.

## `/noticias/como-se-proteger-de-raios-em-casa-e-na-rua/`

Prioridade 2 · 664 aparições, 7 cliques, posição 6,1 · pacote: `pacotes/como-se-proteger-de-raios-em-casa-e-na-rua.json` · revisão: aprovado

- **Linha fina nova:** Tempestade com raios: dentro de casa, fique longe de tomadas, canos e janelas; na rua, evite árvores isoladas e áreas abertas. Orientações da Defesa Civil.
- Só a linha fina mudou, com 155 caracteres: 'Tempestade com raios: dentro de casa, fique longe de tomadas, canos e janelas; na rua, evite árvores isoladas e áreas abertas. Orientações da Defesa Civil.' É o texto do plano.
- Título e corpo ficam como estavam. Os links que chegam a esta matéria saem da regra automática nas outras matérias.
- **Para o responsável decidir ou conferir:**
  - O link do curso no fim (escola.cursoscruzvermelha.org/cursos/05f2c1fa-…, que redireciona com 301) ficou como estava. O plano deixa a decisão com o responsável: trocar pelo endereço da escola com nome ou apontar para o guia gratuito /curso-de-primeiros-socorros/, pela regra C7 do Ad Grants.

## `/noticias/crescente-vermelho-o-que-e-e-por-que-existe/`

Prioridade 2 · 595 aparições, 6 cliques, posição 6,1 · pacote: `pacotes/crescente-vermelho-o-que-e-e-por-que-existe.json` · revisão: aprovado

- **Linha fina nova:** O crescente vermelho é um emblema de proteção, com o mesmo valor da cruz vermelha. O que significa, por que existe e quando foi reconhecido, em 1929.
- O título continua o mesmo.
- Linha fina nova (149 caracteres): emblema de proteção, com o mesmo valor da cruz vermelha, reconhecido em 1929. O corpo da matéria e as fontes do CICV confirmam.
- O corpo não mudou. Cristal vermelho, crime de guerra, 'seus Protocolos Adicionais' e Princípios Fundamentais recebem os links da regra automática, sem nenhum link à mão.
- **Para o responsável decidir ou conferir:**
  - Os links das páginas /movimento-internacional/ e /emblema/ para esta matéria ficam para o repositório do site.

## ⚑ `/noticias/bombeiro-civil-ou-brigadista-qual-a-diferenca/`

Prioridade 2 · 593 aparições, 2 cliques, posição 6,8 · pacote: `pacotes/bombeiro-civil-ou-brigadista-qual-a-diferenca.json` · revisão: corrigido

- **Título:** Diferença entre bombeiro civil e brigadista na empresa → **Brigadista e bombeiro civil: é a mesma coisa? A diferença**
- **Linha fina nova:** Não são a mesma coisa: no Rio, o curso de brigadista tem no mínimo 16 horas-aula; o bombeiro civil é profissão, com no mínimo 80 horas-aula e homologação.
- Título: 'Brigadista e bombeiro civil: é a mesma coisa? A diferença' (57 caracteres). Era 'Diferença entre bombeiro civil e brigadista na empresa'.
- Linha fina (154 caracteres): 'Não são a mesma coisa: no Rio, o curso de brigadista tem no mínimo 16 horas-aula; o bombeiro civil é profissão, com no mínimo 80 horas-aula e homologação.'
- Abertura nova, que começa com 'Não.' e traz as duas definições, as 16 e as 80 horas-aula, a dispensa de registro para o brigadista e a homologação no CBMERJ. A NT 2-11 está ligada no mesmo endereço que a matéria já usava. Saiu o parágrafo antigo, com o link da escola em 'curso de bombeiro civil'; o botão de matrícula do fim continua.
- As atualizações viraram lista. Bombeiro civil: no mínimo 24 horas-aula, em até 2 anos. Brigadista: no mínimo 8 horas-aula, em até 1 ano (o prazo de 1 ano é dado novo, do item 5.6.6).
- Nova pergunta frequente, a primeira da lista: 'O que é brigadista?', com a definição do item 4.6 da NT 2-11.
- Na seção de fontes, a descrição da NT 2-11 passou a citar os itens 4.2, 4.6, 5.6.1 a 5.6.6 e 5.8.4.
- **Para o responsável decidir ou conferir:**
  - Abrir no navegador o link da Lei nº 11.901/2009 no Planalto antes de publicar. O curl não alcança o site daqui.
  - Saiu da abertura a frase que apresentava a Escola, com o link de venda em 'curso de bombeiro civil'. A Escola continua citada na seção 'Onde aprender na prática' e no botão de matrícula. Confirme se está bom assim.

## `/noticias/diferenca-entre-enchente-inundacao-e-alagamento/`

Prioridade 2 · 493 aparições, 0 cliques, posição 7,7 · pacote: `pacotes/diferenca-entre-enchente-inundacao-e-alagamento.json` · revisão: aprovado

- **Título:** Enchente, inundação e alagamento: qual a diferença → **Diferença entre enchente, cheia, inundação e alagamento**
- **Linha fina nova:** Enchente (ou cheia), inundação e alagamento não são a mesma coisa. Veja a diferença em resumo, o que é enxurrada e o que fazer em cada caso no Rio.
- Título: 'Diferença entre enchente, cheia, inundação e alagamento' (55 caracteres). A editoria continua Emergências e clima.
- Linha fina nova, com 147 caracteres: 'Veja a diferença em resumo' no lugar de 'num quadro'.
- Seção nova 'A diferença em resumo', logo depois da abertura. São 4 itens (enchente ou cheia, inundação, alagamento, enxurrada), cada um com o que é, onde fica a água e o que fazer. As fontes são o SGB, com link, e os materiais do MDR.
- Pergunta frequente nova: 'Cheia e inundação são a mesma coisa?' (segundo o SGB).
- O link 'plano familiar de emergência' passou a apontar para o guia /plano-familiar-de-emergencia/.
- **Para o responsável decidir ou conferir:**
  - O quadro do plano virou uma lista de 4 itens, porque o Markdown do Palácio não tem tabela (lib/content-blocks.ts só lê parágrafo, intertítulo, citação, lista e mídia). Por isso a linha fina diz 'em resumo', e não 'num quadro'. Uma tabela de verdade pediria mudar o Palácio.

## `/noticias/curso-de-primeiros-socorros-lei-lucas-o-que-a-lei-exige-das-escolas/`

Prioridade 2 · 475 aparições, 7 cliques, posição 7,5 · pacote: `pacotes/curso-de-primeiros-socorros-lei-lucas-o-que-a-lei-exige-das-escolas.json` · revisão: aprovado

- **Título:** Lei Lucas: o que é e o que exige das escolas → **Curso de primeiros socorros Lei Lucas: o que a lei exige**
- **Linha fina nova:** A Lei Lucas manda escolas e recreação infantil capacitar parte da equipe em primeiros socorros todo ano. Quem dá o curso, as penalidades e o conteúdo.
- Título: 'Curso de primeiros socorros Lei Lucas: o que a lei exige' (56 caracteres). Antes: 'Lei Lucas: o que é e o que exige das escolas'. A editoria continua Cursos e formação.
- Linha fina nova, a do plano (150 caracteres): quem a lei obriga, a capacitação todo ano, quem dá o curso, as penalidades e o conteúdo.
- 1º parágrafo trocado pela abertura do plano, com o link da Lei nº 13.722/2018 (Planalto) que já estava nas fontes. Saiu a frase 'O objetivo é que a equipe saiba identificar uma emergência...'.
- O resto do texto ficou igual, letra por letra.
- **Para o responsável decidir ou conferir:**
  - Abra no navegador o link do Planalto para a Lei nº 13.722/2018. Daqui ele não responde, e agora também aparece na abertura.
  - O plano esperava o link automático 'Lei Lucas' → /lei-lucas-para-escolas/ na abertura, mas isso não acontece. A abertura do próprio plano começa com 'curso de primeiros socorros da Lei Lucas', e essa é a frase mais longa do mapa: ela aponta para a própria matéria e por isso fica sem link. O link automático para o guia continua existindo, só que mais abaixo, em '...também atende à Lei Lucas'. Confirmei com ligarAssuntos. Decida se isso basta ou se o guia precisa de um link mais no alto.

## `/noticias/vazamento-de-gas-o-que-fazer/`

Prioridade 2 · 411 aparições, 0 cliques, posição 7,1 · pacote: `pacotes/vazamento-de-gas-o-que-fazer.json` · revisão: corrigido

- **Título:** Vazamento de gás: o que fazer ao sentir cheiro de gás → **Cheiro de gás em casa? O que fazer em caso de vazamento**
- **Linha fina nova:** Sentiu cheiro de gás, mesmo fraco ou do nada? Não acenda nada, não mexa em interruptor, feche o registro, abra as janelas, saia e ligue 193 lá de fora.
- Título: 'Vazamento de gás: o que fazer ao sentir cheiro de gás' virou 'Cheiro de gás em casa? O que fazer em caso de vazamento' (55 caracteres). A editoria continua 'Rio de Janeiro', como antes.
- Linha fina nova, a do plano (151 caracteres).
- Primeiro parágrafo trocado pela abertura do plano, letra por letra: tratar todo cheiro de gás como vazamento e, se alguém passar mal depois de respirar o gás, ligar 192.
- Link do SAMU, que dava 404, trocado pelo endereço novo, no texto e nas fontes.
- O link 'plano familiar de emergência no Rio' agora vai para o guia /plano-familiar-de-emergencia/.
- Pergunta frequente nova 'Respirei gás de cozinha. O que faço?': sair sem acionar nada elétrico, ficar do lado de fora, em lugar seguro, e ligar para o SAMU (192) se alguém passar mal, com o serviço gratuito e 24 horas segundo o Ministério da Saúde. Nenhum sintoma foi listado.
- midias: [].
- **Para o responsável decidir ou conferir:**
  - A fonte do Corpo de Bombeiros do Ceará, que sustenta os passos da matéria, não abre por curl. Alguém precisa abrir no navegador e, se o conteúdo estiver no endereço novo, atualizar o link.
  - A editoria continua 'Rio de Janeiro'. Para ir para Emergências e clima, é preciso pôr 'vazamento de gas' no padrão de lib/site/editorias.ts. É mudança de código do Palácio, fora deste pacote.
  - O link novo vindo de /queimaduras/ é mudança no repositório do site, fora deste pacote.

## `/noticias/estagios-operacionais-do-rio-o-que-significa-cada-nivel/`

Prioridade 2 · 312 aparições, 2 cliques, posição 5,2 · pacote: `pacotes/estagios-operacionais-do-rio-o-que-significa-cada-nivel.json` · revisão: corrigido

- **Título:** Estágios operacionais do Rio: o que significa cada nível → **Estágios operacionais do Rio, de 1 a 5: o que é cada nível**
- **Linha fina nova:** Normalidade (1), Mobilização (2), Atenção (3), Alerta (4) e Crise (5): o que cada estágio da cidade do Rio indica e onde ver o estágio em vigor.
- Título: 'Estágios operacionais do Rio, de 1 a 5: o que é cada nível' (58 caracteres). Linha fina nova, com 144, ligando cada nome ao seu número.
- Abertura nova do plano, com os números de 1 a 5 e as frases do COR para os estágios 4 e 5.
- 'Centro de Operações Rio' virou 'Centro de Operações e Resiliência', no texto e no nome da fonte do letreiro.
- Lista numerada nova em 'O que significa cada estágio?', de 1 a 5, com nome, cor e o texto atual do COR, com link. A lista do decreto de 2019 continua logo abaixo, com a frase de entrada original.
- A frase vaga sobre a numeração virou a correspondência completa, de Normalidade (1) a Crise (5).
- 'Como acompanhar' agora fala em se cadastrar no SMS 40199, e a regra automática liga a frase à matéria do SMS. O link do Carioca Digital fica.
- O link 'plano familiar de emergência no Rio' passou a apontar para o guia /plano-familiar-de-emergencia/. 'Áreas alagadas' fica com a regra automática.
- Duas perguntas frequentes novas, 'O que é o estágio 4 no Rio?' e 'E o estágio 5?', com as frases do COR. A pergunta Alerta x Crise agora começa com 'Pelo decreto de 2019,'.
- A página 'Estágios Operacionais da Cidade' do COR entrou nas fontes.
- **Para o responsável decidir ou conferir:**
  - Critério de 12 horas: ficou no texto, sempre creditado ao decreto de 2019 (lista do decreto e 'Pelo decreto de 2019,' na pergunta Alerta x Crise). A página atual do COR não fala nele. Alguém precisa abrir a página do decreto no navegador e decidir se a menção sai.

## ⚑ `/noticias/cicv-o-que-e-o-comite-internacional-da-cruz-vermelha/`

Prioridade 2 · 295 aparições, 1 cliques, posição 9,1 · pacote: `pacotes/cicv-o-que-e-o-comite-internacional-da-cruz-vermelha.json` · revisão: aprovado

- **Linha fina nova:** CICV é a sigla de Comitê Internacional da Cruz Vermelha, fundado em Genebra em 1863. O que faz, a diferença para a Federação e como se liga ao Brasil.
- O título continua o mesmo.
- Linha fina nova (150 caracteres): CICV é a sigla de Comitê Internacional da Cruz Vermelha, fundado em Genebra em 1863. O que faz, a diferença para a Federação e como se liga ao Brasil.
- A seção passa a se chamar 'O CICV e o Brasil: onde a Cruz Vermelha Brasileira se encaixa'.
- A matéria cita agora o Estatuto da CVB (Decreto nº 8.885/2016, art. 7º), com link, no lugar de 'a página do Movimento no nosso site': reconhecimento pelo CICV em 16 de março de 1912 e entrada na Federação em 1919.
- Frase nova: o Brasil promulgou as quatro Convenções de Genebra de 1949 pelo Decreto nº 42.121, de 21 de agosto de 1957, com link.
- Os dois decretos entram na seção de fontes.
- Link manual do plano: 'batalha de Solferino' vai para /noticias/batalha-de-solferino-a-origem-da-cruz-vermelha/.
- Henry Dunant e Convenções de Genebra ficam com os links da regra automática.
- **Para o responsável decidir ou conferir:**
  - No banco, a matéria está com o slug vazio. O pacote usa o slug do endereço publicado, como o conferidor exige. Quem aplicar precisa confirmar que a atualização acha a matéria certa.
  - O Planalto recusa o curl com o agente curto 'Mozilla/5.0' e só responde a um agente completo de navegador. Se o conferidor de links do site usa o agente curto, vai acusar esses dois links como quebrados, sem que estejam.

## `/noticias/o-que-e-dea-desfibrilador/`

Prioridade 2 · 222 aparições, 0 cliques, posição 7,5 · pacote: `pacotes/o-que-e-dea-desfibrilador.json` · revisão: aprovado

- **Título:** Como usar o DEA: o que é e quem pode usar → **DEA: o que é, o que significa a sigla e quem pode usar**
- **Linha fina nova:** DEA é a sigla de desfibrilador externo automático: o aparelho que analisa o coração na parada cardíaca e guia quem está perto. Veja quem pode usar.
- Título: 'DEA: o que é, o que significa a sigla e quem pode usar' (54 caracteres). Antes: 'Como usar o DEA: o que é e quem pode usar'. A editoria continua Rio de Janeiro.
- Linha fina nova, a do 2º item do plano (147 caracteres): o que a sigla quer dizer e o que o aparelho faz.
- Abertura: saiu 'Ele foi feito para ser usado em uma emergência por quem está por perto' e entrou 'Segundo a Anvisa, essas orientações vêm por mensagens sonoras e visuais'.
- Parágrafo novo no fim de 'Por que conhecer o DEA antes da emergência': a Lei estadual nº 7.275/2016 (link para a Alerj) obriga centros de treinamento desportivo, clínicas médicas e laboratórios que fazem teste de esforço a manter um desfibrilador pronto para uso. Tem link para /noticias/desfibrilador-obrigatorio-no-rj-o-que-diz-a-lei/.
- A lei da Alerj entrou na lista de fontes. A pergunta 'O que significa a sigla DEA?' já era a primeira das perguntas frequentes.
- **Para o responsável decidir ou conferir:**
  - O redator usou o título e a linha fina do 2º item do plano: 'DEA: o que é, o que significa a sigla e quem pode usar'. A justificativa é boa: as buscas começam por 'dea'. Se preferir o 1º item, a escolha é sua.
  - A linha fina nova diz que o aparelho 'guia quem está perto', e o parágrafo 'Em resumo: o aparelho foi projetado para guiar quem está perto', que já estava no texto e o plano não marcou, diz o mesmo. É a mesma ideia da frase que o revisor do plano tirou da abertura, e a cartilha da Anvisa não sustenta. A linha fina antiga já dizia 'orienta quem está perto', então deixei como estava. Mesmo assim, vale você decidir se troca por 'orienta quem o usa'.
  - Observação: a página da Alerj mostra também o Art. 1º-A, posto pela Lei nº 11.344, de 14/10/2026 (cartazes que indicam onde está o desfibrilador). Não entrou aqui, mas pode interessar à matéria /noticias/desfibrilador-obrigatorio-no-rj-o-que-diz-a-lei/.

## `/noticias/o-que-e-crime-de-guerra/`

Prioridade 2 · 188 aparições, 0 cliques, posição 7,2 · pacote: `pacotes/o-que-e-crime-de-guerra.json` · revisão: aprovado

- **Título:** O que é crime de guerra: definição pelo DIH → **O que é crime de guerra: definição e exemplos**
- **Linha fina nova:** Crime de guerra é uma violação grave do DIH, como matar ou torturar civis e prisioneiros ou tomar reféns. A definição do Estatuto de Roma e quem responde.
- Título novo: 'O que é crime de guerra: definição e exemplos' (45 caracteres). A editoria (História e Movimento) não muda.
- Linha fina nova (154 caracteres): exemplos (matar ou torturar civis e prisioneiros, tomar reféns), a definição do Estatuto de Roma e quem responde.
- Abertura: logo na segunda frase entram os exemplos do Estatuto de Roma, com link para o artigo 8 no site do CICV: matar intencionalmente ou torturar civis, feridos ou prisioneiros, tomar reféns e dirigir ataques de propósito contra a população civil. Saiu 'como civis, feridos e prisioneiros' da frase seguinte, para não repetir.
- Na seção de fontes, a descrição do artigo 8 ganhou 'os ataques intencionais contra a população civil'.
- **Para o responsável decidir ou conferir:**
  - A página do CICV, em inglês, chama o documento de 'Statute of the International Criminal Court' e não diz 'Rome Statute'. O nome 'Estatuto de Roma do Tribunal Penal Internacional' já estava na matéria, com esse mesmo link.
  - A linha fina nova, que é a do plano, usa a sigla 'DIH' sem explicar, por causa do limite de 160 caracteres. A abertura explica a sigla logo na primeira frase.

## `/noticias/voluntario-recebe-salario-o-que-diz-a-lei/`

Prioridade 3 · 1176 aparições, 10 cliques, posição 4,1 · pacote: `pacotes/voluntario-recebe-salario-o-que-diz-a-lei.json` · revisão: aprovado

- **Linha fina nova:** Não: pela Lei 9.608/1998, o voluntário não recebe salário. Só pode ser ressarcido por despesas comprovadas e autorizadas pela entidade. Entenda a diferença.
- Linha fina nova, com 156 caracteres e idêntica à do plano: "Não: pela Lei 9.608/1998, o voluntário não recebe salário. Só pode ser ressarcido por despesas comprovadas e autorizadas pela entidade. Entenda a diferença." O corpo explica essa diferença na seção "Ressarcimento não é pagamento pelo trabalho".
- O título e o corpo não mudaram. O item "Recebe links de cinco matérias" fala dos links que chegam a esta página. Ele não pede mudança no texto, e o redator fez bem em pular.
- **Para o responsável decidir ou conferir:**
  - Pelo proxy desta sessão, não consegui abrir o endereço do Planalto (resposta vazia). Conferi o mesmo texto na cópia oficial da Câmara. Vale abrir o link do Planalto num navegador comum antes de publicar.

## ⚑ `/noticias/curso-de-socorrista-o-que-e-e-o-que-um-curso-livre-ensina/`

Prioridade 3 · 634 aparições, 6 cliques, posição 8,1 · pacote: `pacotes/curso-de-socorrista-o-que-e-e-o-que-um-curso-livre-ensina.json` · revisão: aprovado

- **Título:** Curso de socorrista: o que é e o que um curso livre ensina → **O que é socorrista: leigo, profissional e o curso livre**
- **Linha fina nova:** Socorrista leigo presta o primeiro atendimento até o socorro chegar; o profissional atua no atendimento pré-hospitalar, como no SAMU 192. Veja a diferença.
- Título: 'O que é socorrista: leigo, profissional e o curso livre' (55 caracteres). Antes: 'Curso de socorrista: o que é e o que um curso livre ensina'. A editoria continua Cursos e formação.
- Linha fina nova, a do plano (155 caracteres): a diferença entre o socorrista leigo e o profissional do atendimento pré-hospitalar, como no SAMU 192.
- Parágrafo novo em 'Como o atendimento pré-hospitalar é organizado': no SAMU 192, a ambulância de suporte básico tem no mínimo um condutor socorrista e um técnico ou auxiliar de enfermagem; a de suporte avançado tem condutor socorrista, enfermeiro e médico. O link vai para o Ministério da Saúde.
- A mesma notícia do Ministério da Saúde entrou na lista de fontes.
- A abertura não mudou. A regra automática liga 'curso de APH', no 1º parágrafo, a /como-ser-socorrista/.
- **Para o responsável decidir ou conferir:**
  - Abra no navegador o link da Portaria GM/MS nº 2.048/2002 na BVS: daqui ele dá 403.
  - O plano não pediu texto novo no corpo, só a fonte do SAMU, com uma afirmação. O parágrafo curto que o redator acrescentou usa exatamente essa afirmação e sustenta a linha fina. Achei que ficava dentro do escopo, mas é a única mudança no corpo.

## `/noticias/primeiros-socorros-o-que-fazer-nas-emergencias-mais-comuns/`

Prioridade 3 · 558 aparições, 5 cliques, posição 6,4 · pacote: `pacotes/primeiros-socorros-o-que-fazer-nas-emergencias-mais-comuns.json` · revisão: aprovado

- **Linha fina nova:** Segurança, quando ligar 192, parada cardíaca, engasgo, sangramento, queimadura e convulsão: o que fazer, segundo as orientações oficiais.
- Linha fina encurtada de 168 para 137 caracteres, com o texto do plano.
- Queimadura: 'resfriar a área com água corrente por pelo menos 10 minutos e, de preferência, 20' (IFRC 2020, tópico Burns), em vez de 'por vários minutos'.
- Link manual de 'queimadura por calor' para o guia /queimaduras/.
- **Para o responsável decidir ou conferir:**
  - Omissão de socorro e febre em criança ficaram para a regra automática do Palácio, como o conferidor mostra. Elas só valem quando a regra de links automáticos estiver publicada no Palácio.

## `/noticias/termo-de-adesao-de-voluntario-o-que-e-e-o-que-deve-ter/`

Prioridade 3 · 444 aparições, 10 cliques, posição 5,0 · pacote: `pacotes/termo-de-adesao-de-voluntario-o-que-e-e-o-que-deve-ter.json` · revisão: aprovado

- **Linha fina nova:** O termo de adesão ao serviço voluntário é exigido pela Lei 9.608/1998: o que é, o que deve ter (objeto e condições) e quando é assinado.
- Linha fina nova, com 136 caracteres e idêntica à do plano: "O termo de adesão ao serviço voluntário é exigido pela Lei 9.608/1998: o que é, o que deve ter (objeto e condições) e quando é assinado." Ela traz a expressão da lei, que também é uma busca. O "quando é assinado" está no corpo (antes de começar a atuar; na Filial, depois do cadastro, da entrevista e do CBFI).
- O título e o corpo não mudaram.
- **Para o responsável decidir ou conferir:**
  - Pelo proxy desta sessão, não consegui abrir o endereço do Planalto (resposta vazia). Conferi o mesmo texto da lei na cópia oficial da Câmara. Vale abrir o link do Planalto num navegador comum antes de publicar, para ver se ele continua no ar.

## `/noticias/o-que-fazer-em-alagamento/`

Prioridade 3 · 331 aparições, 2 cliques, posição 6,4 · pacote: `pacotes/o-que-fazer-em-alagamento.json` · revisão: aprovado

- **Linha fina nova:** Em alagamento, não atravesse a água nem de carro e evite contato com ela. Veja o que fazer antes, durante e depois da chuva forte, segundo a Defesa Civil.
- Linha fina nova, com 154 caracteres: não atravessar a água, nem de carro, e evitar contato com ela (texto do plano).
- 'aviso por celular' virou link para a matéria do alerta da Defesa Civil no celular, com a âncora do plano e na frase indicada.
- O link 'plano familiar de emergência' passou a apontar para o guia /plano-familiar-de-emergencia/.
- Nas fontes, o link 'Saiba como agir' do MDR, que dava 404, foi trocado por gov.br/mdr/pt-br/assuntos/protecao-e-defesa-civil/saiba-como-agir.
- Os links do SMS 40199 e do kit de emergência ficam com a regra automática ('SMS (40199)' e 'kit com água potável', confirmados pelo conferidor).

## `/noticias/curso-de-primeiros-socorros-basico-para-o-dia-a-dia-em-casa/`

Prioridade 3 · 286 aparições, 9 cliques, posição 9,3 · pacote: `pacotes/curso-de-primeiros-socorros-basico-para-o-dia-a-dia-em-casa.json` · revisão: aprovado

- **Título:** Curso de Primeiros Socorros da Cruz Vermelha RJ: o básico → **Curso de primeiros socorros básico: o que se aprende em 8h**
- **Linha fina nova:** O que fazer nos primeiros minutos de uma emergência em casa, quando ligar para o 192 ou o 193, o que ter no kit e o que se aprende no curso básico de 8h.
- Título: 'Curso de primeiros socorros básico: o que se aprende em 8h' (58 caracteres). Era 'Curso de Primeiros Socorros da Cruz Vermelha RJ: o básico', com o nome proibido.
- Linha fina (153 caracteres), que termina em 'o que se aprende no curso básico de 8h'.
- Na lista do que o curso ensina, 'desfibrilador externo automático' virou link para /noticias/o-que-e-dea-desfibrilador/.
- Na frase do art. 135 do Código Penal, 'omissão de socorro' virou link para /noticias/omissao-de-socorro-o-que-diz-a-lei/.
- Nas fontes, o endereço do SAMU 192, que dava 404, foi trocado por gov.br/saude/pt-br/composicao/saes/samu-192.
- **Para o responsável decidir ou conferir:**
  - O título novo não tem 'Cruz Vermelha', e há buscas com a marca ('cruz vermelha curso de primeiros socorros'). Foi decisão do plano: essas buscas ficam com a matrícula, e a matéria se concentra no curso básico. Só registro.

## `/noticias/o-que-fazer-ao-presenciar-um-acidente/`

Prioridade 3 · 232 aparições, 1 cliques, posição 5,1 · pacote: `pacotes/o-que-fazer-ao-presenciar-um-acidente.json` · revisão: aprovado

- **Título:** O que fazer ao presenciar um acidente: guia seguro → **O que fazer ao presenciar um acidente: a atitude correta**
- Título novo: 'O que fazer ao presenciar um acidente: a atitude correta' (56 caracteres). A editoria continua 'Primeiros socorros'.
- O endereço morto do SAMU foi trocado pelo atual nos dois lugares: no texto e nas fontes.
- O link de 'choque elétrico' não foi feito à mão, porque o Palácio já cria esse link sozinho. O conferidor confirma.

## `/noticias/vendaval-o-que-fazer/`

Prioridade 3 · sem dados no Search Console · pacote: `pacotes/vendaval-o-que-fazer.json` · revisão: aprovado

- Link 'Saiba como agir' do MDR nas fontes, que dava 404, trocado pelo endereço novo.
- O link 'plano familiar de emergência' agora vai para o guia /plano-familiar-de-emergencia/.
- O link de 'SMS (40199)' para a matéria do SMS sai da regra automática do Palácio, no parágrafo 'Como receber os avisos oficiais'; o conferidor confirma.
- Título, linha fina e o resto do texto ficaram iguais; midias: [].

## `/noticias/ana-nery-quem-foi/`

Prioridade 3 · sem dados no Search Console · pacote: `pacotes/ana-nery-quem-foi.json` · revisão: aprovado

- **Título:** Ana Nery: quem foi a enfermeira voluntária do Brasil → **Ana Nery, a primeira enfermeira voluntária do Brasil**
- **Linha fina nova:** Ana Nery nasceu na Bahia em 1814 e foi a primeira enfermeira voluntária do Brasil, na Guerra do Paraguai, de 1865 a 1870. Veja sua história e seu legado.
- Título: 'Ana Nery, a primeira enfermeira voluntária do Brasil' (52 caracteres), igual ao do plano.
- Linha fina (153 caracteres): nasceu na Bahia em 1814 e foi a primeira enfermeira voluntária do Brasil, na Guerra do Paraguai, de 1865 a 1870. As fontes do Cofen e do MuNEAN, já citadas na matéria, confirmam.
- O corpo não mudou. A regra automática liga 'Princípios Fundamentais' a /principios-fundamentais/. A editoria continua Voluntariado.
- **Para o responsável decidir ou conferir:**
  - O título novo, que é o do plano, tira 'quem foi'. A busca 'quem foi ana nery' tem só 4 aparições, na posição 14,2. Confirme que aceita essa troca.
  - Os links da página /historia/ para esta matéria ficam para o repositório do site, como o redator disse.

## `/noticias/prisioneiros-de-guerra-o-que-garante-a-convencao-de-genebra/`

Prioridade 3 · sem dados no Search Console · pacote: `pacotes/prisioneiros-de-guerra-o-que-garante-a-convencao-de-genebra.json` · revisão: aprovado

- **Título:** Convenção de Genebra e prisioneiros de guerra: o que garante → **Prisioneiros de guerra: o que garante a Convenção de Genebra**
- Título invertido: 'Prisioneiros de guerra: o que garante a Convenção de Genebra' (60 caracteres), no lugar de 'Convenção de Genebra e prisioneiros de guerra: o que garante'. A editoria (História e Movimento) não muda. O corpo e a linha fina ficaram iguais.
- **Para o responsável decidir ou conferir:**
  - Publique junto com o pacote da matéria das Convenções. Lá o título passa de 'Convenções de Genebra: o que são e o que protegem' para 'Convenção de Genebra: o que é e o que protege', e o plano pede as duas trocas no mesmo momento.

## `/noticias/plano-familiar-de-emergencia-no-rio/`

Prioridade 3 · sem dados no Search Console · pacote: `pacotes/plano-familiar-de-emergencia-no-rio.json` · revisão: aprovado

- **Título:** Plano familiar de emergência no Rio: como montar → **Chuva forte no Rio: o que combinar com a família**
- **Linha fina nova:** Alerta no celular, SMS 40199, sirene e ponto de apoio: o que a família do Rio combina antes da chuva forte. A ficha para preencher está no guia gratuito.
- Título: 'Plano familiar de emergência no Rio: como montar' virou 'Chuva forte no Rio: o que combinar com a família' (48 caracteres). A editoria continua Emergências e clima.
- Linha fina nova, a do plano (153 caracteres).
- Primeiro parágrafo trocado pela abertura do plano, letra por letra. A regra automática do Palácio liga 'plano familiar de emergência' ao guia /plano-familiar-de-emergencia/.
- Link 'Saiba como agir' do MDR, que dava 404, trocado pelo endereço novo, no texto e nas fontes.
- Link do SAMU nas fontes, que dava 404, trocado pelo endereço novo.
- Nada mais mudou: 25 dos 28 parágrafos estão idênticos, e as fotos continuam (midias: []).
- **Para o responsável decidir ou conferir:**
  - A abertura nova deixa a âncora do link automático em 'Um plano familiar de emergência', na primeira frase. A frase 'guia do plano familiar de emergência', duas frases depois, fica sem link. É o que a regra do Palácio faz. Se o responsável preferir o link na palavra 'guia', terá de pôr um link manual.

## `/noticias/hospital-da-cruz-vermelha-no-rio-de-janeiro-a-historia/`

Prioridade — · 464 aparições, 11 cliques, posição 5,4 · pacote: `pacotes/hospital-da-cruz-vermelha-no-rio-de-janeiro-a-historia.json` · revisão: aprovado

- Na pergunta frequente 'Qual era o nome do hospital?', a expressão 'primeira escola de enfermagem da instituição' virou link para /noticias/escola-de-enfermagem-da-cruz-vermelha-no-rio-a-historia/. Título, linha fina e o resto do texto não mudaram.
- **Para o responsável decidir ou conferir:**
  - O título 'Hospital da Cruz Vermelha RJ: história e o que aconteceu' continua com 'Cruz Vermelha RJ'. O plano deixa a troca para o responsável decidir, porque o título casa com a busca 'hospital da cruz vermelha rj', que está na posição 4,3 e traz cliques. O pacote não acrescenta nenhum 'Cruz Vermelha RJ' novo.

## `/noticias/idade-minima-para-ser-voluntario/`

Prioridade — · 319 aparições, 9 cliques, posição 3,5 · pacote: `pacotes/idade-minima-para-ser-voluntario.json` · revisão: aprovado

- Na seção 'O que a lei diz sobre idade', a expressão 'termo de adesão' (na frase do artigo 2º) virou link para /noticias/termo-de-adesao-de-voluntario-o-que-e-e-o-que-deve-ter/.
- Os links para a matéria do salário ('atividade não remunerada') e para os Princípios Fundamentais não foram feitos à mão. A regra automática do Palácio cria os dois.

## `/noticias/curso-de-primeiros-socorros-infantil/`

Prioridade — · 131 aparições, 9 cliques, posição 8,7 · pacote: `pacotes/curso-de-primeiros-socorros-infantil.json` · revisão: aprovado

- Em 'Pais, avós, babás e outros cuidadores', 'babás' virou link para /curso-de-baba/.
- Os dois endereços do SAMU 192 que davam 404, um no texto e um nas fontes, foram trocados por gov.br/saude/pt-br/composicao/saes/samu-192.

## `/noticias/voluntariado-depois-dos-60/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/voluntariado-depois-dos-60.json` · revisão: aprovado

- Na frase "A Lei do Voluntariado prevê o termo de adesão...", a expressão "termo de adesão" virou link para a matéria do termo de adesão. A âncora e a frase são as do plano.
- Frase vaga trocada por número com fonte: "O dado mostra que o voluntariado já faz parte da vida de muita gente..." virou "Ou seja: em 2022, quase 5 em cada 100 pessoas de 50 anos ou mais fizeram trabalho voluntário, mas o dado não separa quem tem mais de 60." O número é do PDF do IBGE, já citado no parágrafo anterior: 4,8%.
- Frase vaga trocada por número com fonte: "Muita gente prefere experimentar uma atividade pontual..." virou "Em 2022, quem fez trabalho voluntário no Brasil dedicou em média 6,6 horas por semana, segundo o IBGE. Dá para experimentar uma atividade pontual antes de assumir uma rotina fixa." A palavra "IBGE" leva ao PDF, que já estava na seção de fontes.
- Na seção de fontes, a linha do PDF do IBGE ganhou "média de 6,6 horas semanais de trabalho voluntário". Não entrou fonte nova.
- O título, a linha fina, os intertítulos e os outros links não mudaram.
- **Para o responsável decidir ou conferir:**
  - Na troca das 6,6 horas, o plano pedia "Dá para começar por uma atividade pontual...". O redator escreveu "Dá para experimentar uma atividade pontual..." para não repetir o "começar aos poucos" da frase anterior. Mantive, porque fica mais perto do texto original. Uma ressalva: 6,6 horas é a média de todos os voluntários, e não uma carga recomendada para começar. O responsável pode ler o parágrafo e ver se a sequência soa natural.
  - A frase "A Lei do Voluntariado prevê o termo de adesão..." fica com dois links para páginas diferentes. Um é feito à mão (termo de adesão). O outro a regra automática acrescenta por cima (Lei do Voluntariado, que aponta para a matéria da lei). A simulação de ligarAssuntos confirmou isso. Esse segundo link já cairia nessa frase antes do pacote, porque a primeira menção à lei já está ligada ao Planalto.

## `/noticias/sirene-da-defesa-civil-o-que-fazer-quando-toca/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/sirene-da-defesa-civil-o-que-fazer-quando-toca.json` · revisão: aprovado

- O link 'plano familiar de emergência' agora vai para o guia /plano-familiar-de-emergencia/ em vez da matéria. Só o endereço mudou.
- Os links novos para 'sinais de deslizamento', 'áreas alagadas' e 'ventos fortes ou raios' saem da regra automática do Palácio; o conferidor confirma os três.
- Título, linha fina e o resto do texto ficaram iguais; midias: [].

## `/noticias/sinais-de-deslizamento-de-terra/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/sinais-de-deslizamento-de-terra.json` · revisão: aprovado

- Link manual novo: 'sirenes ligadas a pluviômetros' agora vai para /noticias/sirene-da-defesa-civil-o-que-fazer-quando-toca/, com a âncora do plano.
- A frase vaga ganhou o número com data e fonte, como o plano pede: 'em maio de 2025, eram 164, em 103 comunidades, segundo o Centro de Operações e Resiliência (COR)', com link para a página do COR.
- O link 'plano familiar de emergência no Rio' agora vai para o guia /plano-familiar-de-emergencia/. 'O artigo sobre o' virou 'O guia do', como pedia a correção do revisor do plano.
- A página do COR entrou na lista de fontes.
- Título e linha fina ficaram iguais; midias: [].
- **Para o responsável decidir ou conferir:**
  - O número das sirenes é de maio de 2025, e a frase usa 'eram'. Se a Defesa Civil divulgar um número mais novo, vale atualizar.

## ⚑ `/noticias/conhecimento-tambem-salva-vidas-cruz-vermelha-brasileira-rio-de-janeiro-leva/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/conhecimento-tambem-salva-vidas-cruz-vermelha-brasileira-rio-de-janeiro-leva.json` · revisão: aprovado

- Na seção 'Por que isso entra na missão humanitária', a expressão 'atuar como voluntário' agora é link para a página de voluntariado (https://cruzvermelhariodejaneiro.org/voluntariado/). A frase é a do plano, e o resto do texto não mudou nem uma letra.
- Título, linha fina, intertítulos, fotos e os outros links ficaram como estavam.
- O link de 'desfibrilador externo automático' para a matéria sobre o DEA não foi feito à mão: a regra automática do Palácio já cria esse link quando monta a página.
- **Para o responsável decidir ou conferir:**
  - Isto vem de antes e o plano não pede mudança: a matéria fica no noticiário e já tem dois links para /matricula-cursos-presenciais/ (o 'cursos presenciais' depois da lista e o 'Site' em 'Como se inscrever'). O pacote não criou link novo de matrícula. Se esses links ficam, diante do achado C7 do Ad Grants, é decisão do responsável.

## `/noticias/curso-de-cuidador-de-idosos-o-que-faz-e-como-se-capacitar/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/curso-de-cuidador-de-idosos-o-que-faz-e-como-se-capacitar.json` · revisão: aprovado

- Na frase sobre o veto integral de 2019, 'profissão de cuidador' virou link para /profissao-cuidador-de-idosos/. Nada mais mudou.

## `/noticias/neutralidade-da-cruz-vermelha-na-pratica/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/neutralidade-da-cruz-vermelha-na-pratica.json` · revisão: aprovado

- Na seção 'Quem pratica a neutralidade no Movimento', a expressão 'Federação Internacional' virou link para /noticias/federacao-internacional-da-cruz-vermelha-o-que-e/. Título, linha fina e o resto do texto não mudaram.
- **Para o responsável decidir ou conferir:**
  - Isto já estava assim antes do pacote, e o plano não pede para mudar: o título 'Cruz Vermelha neutralidade: o que significa na prática' é pouco natural em português, e o conferidor classifica a matéria na editoria 'Rio de Janeiro', não em 'História e Movimento'. Fica para o responsável avaliar numa próxima rodada.

## ⚑ `/noticias/lei-kiss-o-que-mudou-na-prevencao-de-incendio/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/lei-kiss-o-que-mudou-na-prevencao-de-incendio.json` · revisão: aprovado

- O link 'bombeiro civil' do 1º parágrafo agora vai para /curso-de-bombeiro-civil/, como pede o link manual do plano. Antes ia para a matéria do curso, que continua ligada mais abaixo.
- Título, linha fina, fotos e o resto do texto não mudaram.

## `/noticias/protocolos-adicionais-as-convencoes-de-genebra/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/protocolos-adicionais-as-convencoes-de-genebra.json` · revisão: aprovado

- Na pergunta frequente "O que o Protocolo III acrescenta?", a expressão "crescente vermelho" virou link para /noticias/crescente-vermelho-o-que-e-e-por-que-existe/. A âncora e a frase são as do plano. As outras três menções a "crescente vermelho" já estavam dentro de um link ou faziam parte do nome do Movimento.
- O título, a linha fina, as fotos, os intertítulos, os outros links e a seção de fontes não mudaram. A regra automática do Palácio continua ligando "cristal vermelho" e "Princípios Fundamentais". Esses dois links não foram repetidos à mão.

## `/noticias/cruz-vermelha-brasileira-na-primeira-guerra/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/cruz-vermelha-brasileira-na-primeira-guerra.json` · revisão: aprovado

- Link manual do plano: 'Escola de Enfermagem', na frase 'Em 1918, a Escola de Enfermagem foi transformada em local de isolamento durante a gripe espanhola.', vai para /noticias/escola-de-enfermagem-da-cruz-vermelha-no-rio-a-historia/. A matéria de destino existe e conta a história da mesma escola.
- Título, linha fina e o resto do texto não mudam. A regra automática liga 'Comitê Internacional da Cruz Vermelha' à matéria do CICV.

## `/noticias/leptospirose-depois-da-enchente-como-se-proteger/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/leptospirose-depois-da-enchente-como-se-proteger.json` · revisão: aprovado

- A frase vaga da abertura virou: 'Quem tiver sintomas até 30 dias depois do contato com água ou lama de enchente (em geral, entre 7 e 14 dias) deve procurar um serviço de saúde.' A fonte é o Ministério da Saúde, que já tinha link na abertura.
- O link 'prevenção da dengue' passou a apontar para o guia /checklist-dengue/.
- Título e linha fina ficam como estavam. 'Áreas alagadas' fica com a regra automática.

## `/noticias/voluntariado-conta-como-horas-complementares/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/voluntariado-conta-como-horas-complementares.json` · revisão: aprovado

- Na frase "O artigo 2º prevê o termo de adesão...", a expressão "termo de adesão" virou link para a matéria do termo de adesão. É a primeira vez que a expressão aparece no texto, e a frase é a do plano. A regra automática só liga "termo de adesão ao serviço voluntário", e essa expressão não aparece aqui. Por isso o link precisa ser feito à mão.
- O título, a linha fina e o resto do corpo não mudaram.

## ⚑ `/noticias/setembro-amarelo-cruz-vermelha-rj-e-a-valorizacao-da-vida/`

Prioridade — · sem dados no Search Console · pacote: `pacotes/setembro-amarelo-cruz-vermelha-rj-e-a-valorizacao-da-vida.json` · revisão: corrigido

- No último parágrafo, o link 'como doar' agora leva direto à página de doação (https://cruzvermelhariodejaneiro.org/doe/). Antes levava a /doacao.html, que só redireciona (301) para /doe/. A âncora e a frase não mudaram.
- Na mesma frase, 'cursos e capacitações' deixou de ser link. Antes levava a /cursos.html, que redireciona para a matrícula. O plano manda tirar esse link por causa do achado C7 do Ad Grants. O texto ficou igual.
- Título, linha fina, intertítulos, fotos, o link da central de notícias e o resto do corpo ficaram como estavam.
- **Para o responsável decidir ou conferir:**
  - O título 'Setembro Amarelo: Cruz Vermelha RJ e a valorização da vida' usa a forma curta do nome. Ele já era assim, e o plano não pede para trocar. Corrigir para 'Cruz Vermelha Brasileira Rio de Janeiro' fica para o responsável decidir. O título teria de ser reescrito para continuar perto de 60 caracteres.
  - O primeiro parágrafo escreve o nome com travessão: 'Cruz Vermelha Brasileira — Rio de Janeiro'. Já era assim e o plano não pede mudança.
  - O CVV no 188 e os CAPS aparecem sem link para fonte oficial. A regra de saúde pede esse link, mas o trecho já estava no texto e o plano não trata dele. Nenhuma fonte foi aberta e nada foi acrescentado.
  - A tirada do link de 'cursos e capacitações' está no plano, na atualização de /doe/, mas não está na ficha (spec) desta matéria, porque o campo atualizar dela veio vazio. O responsável pode conferir se é isso mesmo que quer: o texto continua citando a agenda de cursos, agora sem link.

