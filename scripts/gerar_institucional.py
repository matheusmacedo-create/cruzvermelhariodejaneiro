#!/usr/bin/env python3
"""Gera as páginas institucionais da filial a partir de site/institucional.json (11/10/2026).

Páginas: /quem-somos/, /principios-fundamentais/, /base-legal/, /emblema/, /movimento-internacional/,
/direito-internacional-humanitario/, /cursos-gratuitos/, /voluntariado/, /cbfi/ (o link do CBFI, 27/10/2026) e
/kit-de-emergencia/ (guia do kit de emergência e de primeiros socorros, 08/11/2026), com as duas páginas que o
complementam desde 10/11/2026: /mochila-de-emergencia/ (a mochila para sair de casa, o "kit de sobrevivência") e
/kit-de-primeiros-socorros/ (o kit de casa, item por item), na trilha Início › Kit de emergência › Página; e /bazar/
(11/11/2026: arrecadação de roupas e itens domésticos para o bazar solidário; sem fontes oficiais, a caixa de fontes
não aparece). Desde 11/11/2026, as três para instituições (trilha Início › Página): /lei-lucas-para-escolas/ e
/plano-de-contingencia/, cada uma com um material em PDF liberado pelo e-mail, e /empresas-e-orgaos-publicos/, a porta
de turmas fechadas e parcerias. O conteúdo (textos, fontes oficiais,
perguntas, termos e normas) fica no JSON; aqui só a moldura: cabeçalho, rodapé, CSS, GA4, Pixel (com o aviso de
cookies) e o script do menu vêm de site/index.html (partes_da_home), como nos outros geradores, e o chat de
contato entra no fim.

Regras do conteúdo (docs/institucional/mapa-leis-principios-2026-10.md):
- Textos oficiais em <blockquote class="inst-oficial"> com a fonte; leis e decretos podem ser reproduzidos
  (Lei 9.610/1998, art. 8º, IV); textos do CICV só em citação curta, com crédito e link.
- Cada página tem mais texto próprio da filial do que trechos citados e links (regra do Google contra páginas
  copiadas ou feitas só de links). O canonical é sempre a própria página, nunca a fonte.
- A formação de voluntários (filial, gratuita e só para voluntários aceitos) e os cursos pagos (escola, O-CVB
  Filial Rio de Janeiro Ensino Ltda) ficam em ambientes separados; a página da formação (/cursos-gratuitos/) só
  aponta para os pagos num bloco final, dizendo quem vende. A filial não abre curso gratuito ao público: nenhum
  texto pode dar a entender o contrário (pedido do Matheus, 11/10/2026).

JSON-LD: WebPage (AboutPage em /quem-somos/) ligado a #site e #organizacao, BreadcrumbList, FAQPage (só
semântica: o Google tirou o resultado rico de FAQ da busca em 2026), DefinedTermSet com os 7 princípios e
Legislation para cada norma da base legal (vocabulário schema.org, sem resultado rico prometido).

Figuras (15/10/2026): o html das seções aceita <figure class="inst-figura"> com <img> e <figcaption>, galerias em
<div class="inst-figuras"> (ícones; com inst-figuras-fotos para fotos) e <figure class="inst-figura inst-figura-emblema">
para emblemas centralizados, inst-figura-media (600 px centralizada) e inst-figura-lado (flutua à direita no
computador, 42%; vira bloco no celular). Toda <img> ganha loading="lazy". A página pode ter imagem_og (1200x630) e atualizado
(AAAA-MM-DD) próprios; as figuras entram no JSON-LD (WebPage.image).

Vídeos (09/11/2026, guia do kit): <div class="inst-video" data-yt="ID" data-titulo="…" data-canal="…"></div> vira uma
capa (miniatura do YouTube + botão de tocar) que é um link comum para o vídeo. Com JavaScript, o toque troca a capa
pelo player em youtube-nocookie.com, dentro da página; antes do toque nada do YouTube carrega além da miniatura
(sem cookie). Só entram vídeos de canais conferidos pelo oEmbed do YouTube (autor e título). O toque manda ao GA4 o
evento video_start (video_title, video_provider). Desde 03/12/2026 (páginas da Lei 15.556/2026), o bloco aceita um quarto
atributo, data-capa="sem": a capa sai sem a miniatura (título e canal escritos sobre fundo escuro), e aí NADA do YouTube
é pedido antes do toque, nem a imagem de i.ytimg.com. As páginas do kit continuam com a miniatura.

Cliques medidos (09/11/2026): um <a data-evento="nome" data-origem="…"> manda ao GA4 o evento "nome" com o
parâmetro origem (dimensão já registrada). Usado no botão do PDF do kit: kit_baixar (docs/rastreamento.md).

Material com e-mail (11/11/2026, /manual-de-identidade/): <div class="inst-material"> com um <form> que manda para a
rota de inscrição da Redação (api/newsletter/inscrever, com o campo material) e um botão de baixar escondido. O botão
só aparece depois de o pedido ser aceito; a Redação grava o e-mail com o aceite e manda uma cópia do link. O PDF
continua público (a porta é um convite, não uma cerca: decisão 3 de lib/newsletter/materiais.ts, na Redação). O aceite
da página tem de ser, letra por letra, o `consentimento` do material lá: é o que fica gravado como o que a pessoa leu.
Sem JavaScript, o formulário navega para a página de resposta da Redação e o link chega por e-mail. Com o pedido
aceito, o aparelho guarda que já pediu (localStorage) e, na volta, mostra o botão direto. Medição: manual_pedir (pedido
aceito) e manual_baixar (toque no botão). Desde 20/11/2026, junto com o evento próprio de cada material ("…_pedir"), o
pedido aceito manda também material_pedido (origem = pagina, tipo = o campo material): um nome só para todos os
materiais, que é o que o Google Ads importa como conversão (docs/rastreamento.md).

Lista do kit para a família (29/11/2026, só em /kit-de-emergencia/): logo abaixo do título, a pessoa diz quantas
pessoas moram na casa e se há bebê, idoso ou animal, e a página monta a lista dela, com as quantidades, na tela
(FAMILIA_HTML, FAMILIA_JS). Só depois aparece a caixa do e-mail, para guardar a lista: o pedido leva o campo `lista`
("4-1-0-1") e a mensagem da Redação traz um link que reabre a página com a mesma lista (?lista=4-1-0-1). Nada das
respostas é gravado. Os itens e as quantidades são os da tabela da seção lista-emergencia e os acréscimos são os da
seção cada-casa: ITENS_DA_FAMILIA repete os nomes da tabela, e a geração para se a tabela mudar. Sem JavaScript, o
questionário não aparece e a caixa do e-mail fica como nos outros guias. Medição: kit_lista_montada (origem = pagina,
ou email quando a lista veio do link da mensagem).

WhatsApp nas caixas de material (29/11/2026): toda caixa inst-material ganha, na geração (campo_whatsapp), um campo
opcional "Seu WhatsApp, com DDD" e uma autorização própria, separada da do e-mail. O texto dela tem de ser, letra por
letra, o TEXTO_DO_CONSENTIMENTO_WHATSAPP de lib/newsletter/inscricao.ts, na Redação. Não está no institucional.json: é
igual em todas as caixas. Com JavaScript, a autorização só aparece quando a pessoa começa a digitar o número. Número
deixado com o pedido aceito manda também o evento whatsapp_deixado (origem = pagina).

Convite para apoiar (19/11/2026): nos guias de saúde e emergência (lista CONVITE_APOIO), uma linha discreta logo
depois do índice ("Doe a partir de R$ 5") e um bloco curto depois da seção "baixar" (a do PDF), com "Doe agora" e
"Seja voluntário no Rio". O bloco "Ajude a Cruz Vermelha" do fim continua igual. Os botões contam o clique pelo
data-evento (apoio_doar e apoio_voluntario, origem = <slug>-topo ou <slug>-meio) e, se a visita chegou com utm_* ou
gclid no endereço (anúncio), o clique leva esses parâmetros para /doe/ e para o cadastro (APOIO_JS, sem guardar nada).

Página em rascunho (02/12/2026, /guia-do-verao-no-rio/): a entrada do JSON pode ter "noindex": true (robots "noindex,
nofollow", sem o chat de contato; a página não entra no menu, no sitemap, em GUIAS nem em CONVITE_APOIO, e nenhuma
outra página aponta para ela) e "barra_emergencia": true (CSS do quadro "Em perigo", dos telefones e a barra fixa
"Emergência: 199 / 193" no pé da tela). Para abrir ao público: tirar "noindex" do JSON, decidir o menu e o sitemap
(scripts/gerar_sitemaps.py tem lista manual) e publicar à parte.

Uso:  python3 scripts/gerar_institucional.py [slug ...]
Depois: publicar as pastas geradas (lista em scripts/publicacao-institucional.txt) e o sitemap.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from html import escape

import cbfi
import chat_widget
import icones
from gerar_matricula_presencial import HOME, RAIZ, partes_da_home

ORIGEM = "https://cruzvermelhariodejaneiro.org"
CONTEUDO = RAIZ / "site" / "institucional.json"
ATUALIZADO = date(2026, 10, 11)
IMAGEM_OG = f"{ORIGEM}/assets/otim/og-home.jpg"
ORDEM = ["quem-somos", "principios-fundamentais", "movimento-internacional", "emblema", "manual-de-identidade",
         "direito-internacional-humanitario", "base-legal", "cursos-gratuitos", "voluntariado", "cbfi", "kit-de-emergencia",
         "mochila-de-emergencia", "kit-de-primeiros-socorros", "plano-familiar-de-emergencia", "quando-ligar-192",
         "verao-seguro", "el-nino", "guia-do-verao-no-rio", "acidentes-em-casa", "checklist-dengue", "cuidador-de-idosos",
         "rcp-e-manobra-de-heimlich", "febre-em-crianca", "pressao-alta-e-pressao-baixa", "intoxicacao-alimentar", "queimaduras",
         "guia-do-bombeiro-civil", "guia-dos-cursos", "curso-de-primeiros-socorros", "curso-de-cuidador-de-idosos",
         "profissao-cuidador-de-idosos", "curso-de-bombeiro-civil", "brigada-de-incendio", "como-ser-socorrista",
         "curso-de-baba", "onde-buscar-ajuda", "bazar", "lei-lucas-para-escolas",
         "plano-de-contingencia", "empresas-e-orgaos-publicos", "cartaz-da-cruz-vermelha",
         # A série da Lei 15.556/2026 (03/12/2026): a lei, o que muda para bares e restaurantes, o cartaz (com PDF),
         # o treinamento, a campanha e a parte das gestantes (art. 10-A do ECA).
         "lei-15556", "lei-do-engasgo-bares-e-restaurantes", "cartaz-de-desengasgo", "treinamento-de-desengasgo",
         "recrutando-anjos", "primeiros-socorros-para-gestantes"]
# Páginas de "Quem somos" (trilha Início › Quem somos › Página), do voluntariado (Início › Voluntariado › Página), as que
# complementam o guia do kit (Início › Kit de emergência › Página) e as de "Atuação" (Início › Página).
QUEM_SOMOS = {"principios-fundamentais", "movimento-internacional", "emblema", "manual-de-identidade", "cartaz-da-cruz-vermelha",
              "direito-internacional-humanitario", "base-legal"}
VOLUNTARIADO = {"cbfi"}
KIT = {"mochila-de-emergencia", "kit-de-primeiros-socorros", "plano-familiar-de-emergencia"}
NOMES_CURTOS = {"quem-somos": "Quem somos", "principios-fundamentais": "Princípios Fundamentais",
                "movimento-internacional": "Movimento Internacional", "emblema": "O emblema",
                "manual-de-identidade": "Manual de identidade",
                "direito-internacional-humanitario": "Direito Internacional Humanitário", "base-legal": "Base legal",
                "cursos-gratuitos": "Formação de voluntários", "voluntariado": "Voluntariado", "cbfi": "CBFI",
                "kit-de-emergencia": "Kit de emergência", "mochila-de-emergencia": "Mochila de emergência",
                "kit-de-primeiros-socorros": "Kit de primeiros socorros",
                "plano-familiar-de-emergencia": "Plano familiar de emergência", "quando-ligar-192": "Quando ligar 192",
                "verao-seguro": "Verão seguro no Rio", "el-nino": "El Niño: como se preparar", "guia-do-verao-no-rio": "Guia do verão no Rio",
                "acidentes-em-casa": "Acidentes em casa",
                "checklist-dengue": "Checklist contra a dengue", "cuidador-de-idosos": "Guia do cuidador de idosos",
                "rcp-e-manobra-de-heimlich": "RCP e manobra de Heimlich", "febre-em-crianca": "Febre em criança",
                "guia-do-bombeiro-civil": "Guia do bombeiro civil", "guia-dos-cursos": "Guia dos cursos",
                "pressao-alta-e-pressao-baixa": "Pressão alta e pressão baixa", "intoxicacao-alimentar": "Intoxicação alimentar",
                "queimaduras": "Queimaduras", "onde-buscar-ajuda": "Onde buscar ajuda", "cartaz-da-cruz-vermelha": "A Cruz Vermelha em uma página",
                "bazar": "Bazar solidário",
                "lei-lucas-para-escolas": "Lei Lucas para escolas", "plano-de-contingencia": "Plano de contingência",
                "empresas-e-orgaos-publicos": "Empresas e órgãos públicos",
                "curso-de-primeiros-socorros": "Curso de primeiros socorros",
                "curso-de-cuidador-de-idosos": "Curso de cuidador de idosos",
                "profissao-cuidador-de-idosos": "Cuidador de idosos: a profissão",
                "curso-de-bombeiro-civil": "Bombeiro civil: profissão e curso",
                "brigada-de-incendio": "Brigada de incêndio", "como-ser-socorrista": "Como ser socorrista",
                "curso-de-baba": "Babá e cuidador infantil",
                "lei-15556": "Lei 15.556/2026", "lei-do-engasgo-bares-e-restaurantes": "Lei do engasgo: bares e restaurantes",
                "cartaz-de-desengasgo": "Cartaz de desengasgo", "treinamento-de-desengasgo": "Treinamento de desengasgo",
                "recrutando-anjos": "Campanha Recrutando Anjos",
                "primeiros-socorros-para-gestantes": "Primeiros socorros para gestantes"}
# Os guias gratuitos. Cada guia lista os outros no fim da página ("Mais guias gratuitos"): na revisão de SEO de
# 16/11/2026, dez deles não recebiam nenhum link de outra página do site (só o sitemap os citava), e página sem
# link interno o Google rastreia pouco e classifica mal. Guia novo = uma linha aqui.
GUIAS = ["kit-de-emergencia", "mochila-de-emergencia", "kit-de-primeiros-socorros", "plano-familiar-de-emergencia",
         "quando-ligar-192", "rcp-e-manobra-de-heimlich", "acidentes-em-casa", "queimaduras", "febre-em-crianca",
         "pressao-alta-e-pressao-baixa", "intoxicacao-alimentar", "verao-seguro", "el-nino", "checklist-dengue",
         "cuidador-de-idosos", "onde-buscar-ajuda", "guia-dos-cursos", "guia-do-bombeiro-civil",
         "curso-de-primeiros-socorros", "curso-de-cuidador-de-idosos", "profissao-cuidador-de-idosos",
         "curso-de-bombeiro-civil", "brigada-de-incendio", "como-ser-socorrista", "curso-de-baba",
         "lei-lucas-para-escolas", "plano-de-contingencia", "cartaz-da-cruz-vermelha", "manual-de-identidade",
         "lei-15556", "lei-do-engasgo-bares-e-restaurantes", "cartaz-de-desengasgo", "treinamento-de-desengasgo",
         "recrutando-anjos", "primeiros-socorros-para-gestantes"]
# Os guias que levam o convite para apoiar (19/11/2026): os de saúde e de emergência. Ficam de fora, de propósito:
# onde-buscar-ajuda (trata de suicídio e violência: não é lugar para pedir doação), os guias da escola
# (guia-dos-cursos, guia-do-bombeiro-civil e os sete de profissão e curso de 27/11/2026) e os institucionais (cartaz-da-cruz-vermelha, manual-de-identidade).
# As páginas fora de GUIAS (quem somos, voluntariado, formação, base legal, empresas...) nunca entram.
# Da série da Lei 15.556/2026 (03/12/2026) entram só as duas de saúde: o cartaz de desengasgo e a das gestantes. Ficam
# de fora a página da lei, a dos bares e restaurantes e a do treinamento (falam com empresas ou vendem curso da
# escola) e a da campanha Recrutando Anjos (ela diz que a filial não tem vínculo com a campanha: pedir doação logo
# abaixo confundiria).
CONVITE_APOIO = ["kit-de-emergencia", "mochila-de-emergencia", "kit-de-primeiros-socorros", "plano-familiar-de-emergencia",
                 "quando-ligar-192", "rcp-e-manobra-de-heimlich", "acidentes-em-casa", "queimaduras", "febre-em-crianca",
                 "pressao-alta-e-pressao-baixa", "intoxicacao-alimentar", "verao-seguro", "el-nino", "checklist-dengue",
                 "cuidador-de-idosos", "lei-lucas-para-escolas", "plano-de-contingencia",
                 "cartaz-de-desengasgo", "primeiros-socorros-para-gestantes"]
assert set(CONVITE_APOIO) <= set(GUIAS) and "onde-buscar-ajuda" not in CONVITE_APOIO
# A mesma página em outra língua (scripts/gerar_ingles.py e gerar_idiomas.py declaram o par do lado de lá).
# hreflang só de um lado o Google ignora: a página em português precisa citar as traduções de volta.
TRADUCOES = {"direito-internacional-humanitario": {"en": "/en/international-humanitarian-law/",
                                                   "es": "/es/derecho-internacional-humanitario/"}}
# Páginas que já existem no site e podem aparecer em "relacionadas".
EXISTENTES = {"historia": ("/historia/", "Nossa história", "Da fundação da Cruz Vermelha Brasileira, em 1908, ao Palácio da Cruz Vermelha."),
              "campanha-agasalho": ("/campanha-agasalho.html", "Campanha do Agasalho", "Roupas de frio, cobertores e calçados entregues a famílias em situação de vulnerabilidade."),
              "equipe": ("/equipe.html", "Equipe", "Quem dirige a filial e coordena cada frente de trabalho."),
              "transparencia": ("/transparencia/", "Transparência", "Os documentos publicados pela filial, cada um com código de verificação.")}
FORCA_LEGAL = {"vigente": "https://schema.org/InForce", "revogado": "https://schema.org/NotInForce",
               "revogada": "https://schema.org/NotInForce", "revogado em parte": "https://schema.org/PartiallyInForce"}
DOMINIO_PROIBIDO = "cruzvermelharj.org.br"

CSS = """  <style>
    /* Páginas institucionais (scripts/gerar_institucional.py). O cinza da home (#718096) não chega a 4,5:1 sobre
       o fundo claro; aqui o texto secundário usa um cinza mais escuro. */
    main.inst-pagina { --muted: #5f6b7a; }
    main.inst-pagina .inst-topo { background: var(--soft); border-bottom: 1px solid var(--line); padding: 40px 0 34px; }
    main.inst-pagina .inst-relacionadas { padding: 40px 0 48px; }
    .inst-trilha { display: block !important; font-size: .82rem; color: var(--muted); margin: 0 0 18px; }  /* a home esconde todo <nav> no celular */
    main.inst-pagina section.inst-secao, main.inst-pagina section.inst-perguntas { padding: 0; }  /* a home dá 86 px a todo <section> */
    .inst-trilha ol { list-style: none; display: flex; flex-wrap: wrap; gap: 6px; margin: 0; padding: 0; }
    .inst-trilha li + li::before { content: "›"; margin-right: 6px; color: var(--line); }
    .inst-trilha a { color: var(--muted); }
    .inst-trilha a:hover { color: var(--red); }
    .inst-topo h1 { color: var(--black); font-size: clamp(2rem, 4.4vw, 3.1rem); line-height: 1.08; letter-spacing: -.03em; margin: 6px 0 14px; max-width: 22ch; }
    .inst-topo .lead { max-width: 66ch; }
    .inst-indice { display: flex; flex-wrap: wrap; gap: 8px; margin: 22px 0 0; padding: 0; list-style: none; }
    .inst-indice a { display: inline-block; padding: 7px 12px; border-radius: 999px; background: var(--paper); border: 1px solid var(--line); font-size: .84rem; font-weight: 600; color: var(--text); }
    .inst-indice a:hover { border-color: var(--red); color: var(--red); }
    .inst-corpo { padding: 44px 0 20px; }
    .inst-corpo .wrap { max-width: 860px; }
    .inst-secao { scroll-margin-top: 110px; margin: 0 0 38px; }
    .inst-secao h2 { font-size: clamp(1.45rem, 2.6vw, 1.85rem); line-height: 1.2; letter-spacing: -.02em; margin: 0 0 14px; }
    .inst-secao h3 { font-size: 1.1rem; margin: 22px 0 8px; }
    .inst-secao p, .inst-secao li { font-size: 1.04rem; line-height: 1.72; color: var(--text); }
    .inst-secao p { margin: 0 0 14px; }
    .inst-secao ul, .inst-secao ol { margin: 0 0 16px; padding-left: 22px; }
    .inst-secao li { margin: 0 0 6px; }
    .inst-secao a { color: var(--red); text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px; }
    .inst-secao a.btn { color: #fff; text-decoration: none; }
    .inst-secao a.btn-outline { color: var(--black); }
    .inst-secao a.btn-outline:hover { color: var(--red); }
    .inst-oficial { margin: 18px 0 18px; padding: 18px 22px; border-left: 4px solid var(--red); background: var(--soft); border-radius: 0 12px 12px 0; }
    .inst-oficial p { font-size: 1rem; font-style: italic; margin: 0 0 8px; }
    .inst-oficial cite { display: block; font-size: .84rem; font-style: normal; color: var(--muted); }
    .inst-oficial cite a { color: var(--muted); }
    .inst-tabela-rolagem { overflow-x: auto; margin: 0 0 18px; border: 1px solid var(--line); border-radius: 12px; }
    .inst-tabela-rolagem:focus-visible { outline: 3px solid var(--red); outline-offset: 2px; }
    .inst-tabela { width: 100%; border-collapse: collapse; font-size: .95rem; min-width: 620px; }
    .inst-tabela th, .inst-tabela td { text-align: left; vertical-align: top; padding: 11px 14px; border-bottom: 1px solid var(--line); line-height: 1.5; }
    .inst-tabela thead th { background: var(--soft); font-size: .78rem; text-transform: uppercase; letter-spacing: .05em; color: var(--muted); }
    .inst-tabela tbody tr:last-child td { border-bottom: 0; }
    .inst-perguntas details { border: 1px solid var(--line); border-radius: 12px; padding: 0 18px; margin: 0 0 10px; background: var(--paper); }
    .inst-perguntas summary { cursor: pointer; font-weight: 700; padding: 15px 0; list-style-position: outside; }
    .inst-perguntas details p { margin: 0 0 16px; color: var(--text); line-height: 1.7; }
    .inst-fontes { margin: 8px 0 40px; padding: 22px 24px; border: 1px solid var(--line); border-radius: 14px; background: var(--soft); }
    .inst-fontes h2 { font-size: 1.05rem; margin: 0 0 12px; letter-spacing: 0; }
    .inst-fontes ul { margin: 0; padding-left: 20px; }
    .inst-fontes li { font-size: .92rem; line-height: 1.6; margin: 0 0 6px; }
    .inst-fontes a { color: var(--text); text-decoration: underline; text-underline-offset: 3px; text-decoration-color: var(--line); }
    .inst-fontes a:hover { color: var(--red); }
    .inst-atualizado { font-size: .82rem; color: var(--muted); margin: 0 0 40px; }
    .inst-relacionadas { background: var(--soft); border-top: 1px solid var(--line); }
    .inst-relacionadas h2 { font-size: 1.35rem; margin: 0 0 18px; }
    .inst-cartoes { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; }
    .inst-cartao { display: block; padding: 18px 20px; border: 1px solid var(--line); border-radius: 14px; background: var(--paper); color: var(--text); transition: border-color .2s, transform .18s; }
    .inst-cartao:hover { border-color: var(--red); transform: translateY(-2px); }
    .inst-cartao b { display: block; font-size: 1rem; margin: 0 0 6px; color: var(--black); }
    .inst-cartao span { font-size: .9rem; color: var(--muted); line-height: 1.5; }
    .inst-guias { margin: 34px 0 0; }
    .inst-guias h2 { font-size: 1.15rem; margin: 0 0 12px; }
    .inst-guias ul { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 8px; }
    .inst-guias a { display: flex; align-items: center; min-height: 44px; padding: 8px 16px; border: 1px solid var(--line); border-radius: 999px; background: var(--paper); color: var(--black); font-size: .95rem; font-weight: 600; }
    .inst-guias a:hover { border-color: var(--red); color: var(--red); }
    /* Figuras (15/10/2026, página do emblema): figura isolada, galeria de emblemas (ícones) e galeria de fotos. */
    .inst-figura { margin: 18px 0 22px; padding: 0; border: 1px solid var(--line); border-radius: 12px; background: var(--paper); overflow: hidden; }
    .inst-figura img { display: block; width: 100%; height: auto; }
    .inst-figura figcaption { padding: 10px 14px 12px; font-size: .88rem; line-height: 1.5; color: var(--muted); border-top: 1px solid var(--line); }
    .inst-figura figcaption a { color: var(--muted); }
    .inst-figuras { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 14px; margin: 18px 0 22px; }
    .inst-figuras .inst-figura { margin: 0; display: flex; flex-direction: column; }
    .inst-figuras .inst-figura figcaption { margin-top: auto; }
    .inst-figuras-fotos { grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }
    .inst-figura-emblema img { width: auto; max-width: 170px; max-height: 140px; margin: 22px auto 14px; }
    .inst-figura-emblema figcaption b { display: block; color: var(--black); font-size: .95rem; margin: 0 0 2px; }
    .inst-figura-logo { max-width: 540px; margin-left: auto; margin-right: auto; }
    .inst-figura-media { max-width: 600px; margin-left: auto; margin-right: auto; }
    .inst-figura-lado { float: right; width: 42%; margin: 6px 0 14px 24px; }
    .inst-secao::after { content: ""; display: table; clear: both; }
    @media (max-width: 720px) { .inst-figura-lado { float: none; width: auto; margin: 18px 0 22px; } }
    .inst-figura-logo img { padding: 18px 22px; box-sizing: border-box; }
    /* Bloco de ação no fim de cada página (19/10/2026): doar, ser voluntário ou falar com a filial. */
    main.inst-pagina .inst-acao { padding: 0 0 44px; }
    .inst-acao-caixa { max-width: 860px; margin: 0 auto; padding: 26px 28px; border: 1px solid var(--line); border-left: 5px solid var(--red); border-radius: 14px; background: var(--paper); }
    .inst-acao h2 { font-size: 1.35rem; letter-spacing: -.01em; margin: 0 0 8px; }
    .inst-acao p { color: var(--muted); margin: 0 0 18px; max-width: 64ch; }
    @media (max-width: 620px) {
      .inst-acao-caixa { padding: 22px 18px; }
      main.inst-pagina .inst-topo { padding: 28px 0 26px; }
      .inst-corpo { padding: 32px 0 12px; }
      .inst-oficial { padding: 14px 16px; }
    }
  </style>"""


def esc(t: str) -> str:
    return escape(str(t), quote=True)


def resposta_texto(q: dict) -> str:
    """Resposta do FAQPage: "resposta_cbfi" (opcional) vale até a turma do CBFI de 28/11 (scripts/cbfi.py)."""
    return q["resposta_cbfi"] if q.get("resposta_cbfi") and cbfi.aberto() else q["resposta"]


def resposta_html(q: dict) -> str:
    if q.get("resposta_cbfi"):
        return cbfi.alternar(esc(q["resposta_cbfi"]), esc(q["resposta"]))
    return esc(q["resposta"])


ACEITE_WHATSAPP = ("Autorizo a Cruz Vermelha Brasileira — Filial Rio de Janeiro a enviar mensagens para este número pelo WhatsApp, "
                   "com avisos de cursos, campanhas e orientações. Sei que posso pedir para parar a qualquer momento, respondendo à mensagem.")
CAMPO_WHATSAPP = ('<label class="inst-material-rotulo" for="inst-material-email-zap">Seu WhatsApp, com DDD <span class="inst-material-opcional">(opcional)</span></label>'
                  '<input id="inst-material-email-zap" type="tel" name="whatsapp" autocomplete="tel-national" inputmode="tel" placeholder="(21) 99999-9999" maxlength="20">'
                  '<label class="inst-material-aceite inst-material-aceite-zap"><input type="checkbox" name="consentimento_whatsapp" value="1">'
                  f'<span>{ACEITE_WHATSAPP}</span></label>')
BOTAO_DA_CAIXA = '<button type="submit" class="btn btn-red">'


def campo_whatsapp(html: str) -> str:
    """Põe o campo opcional de WhatsApp e a autorização dele em cada caixa de material, antes do botão (29/11/2026)."""
    partes = html.split('<form class="inst-material-form"')
    for i in range(1, len(partes)):
        assert partes[i].count(BOTAO_DA_CAIXA) >= 1 and 'name="whatsapp"' not in partes[i], "a caixa do material mudou de formato"
        partes[i] = partes[i].replace(BOTAO_DA_CAIXA, CAMPO_WHATSAPP + BOTAO_DA_CAIXA, 1)
    return '<form class="inst-material-form"'.join(partes)


def carregar() -> dict:
    dados = json.loads(CONTEUDO.read_text(encoding="utf-8"))
    paginas = {p["slug"]: p for p in dados["paginas"]}
    for p in paginas.values():
        for s in p.get("secoes", []):
            s["html"] = campo_whatsapp(s["html"])
    faltam = [s for s in ORDEM if s not in paginas]
    if faltam:
        raise SystemExit(f"institucional.json sem as páginas: {', '.join(faltam)}")
    texto = json.dumps(dados, ensure_ascii=False)
    if DOMINIO_PROIBIDO in texto:
        raise SystemExit(f"institucional.json cita {DOMINIO_PROIBIDO}, que o site não pode usar nem linkar")
    return paginas


def video(m: re.Match) -> str:
    """Capa de um vídeo do YouTube: link comum, que o VIDEO_JS troca pelo player no toque."""
    dados = dict(re.findall(r'data-([a-z]+)="([^"]*)"', m.group(1)))
    yt, nome, canal = dados["yt"], dados["titulo"], dados["canal"]
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", yt):
        raise SystemExit(f"inst-video com identificador inválido: {yt}")
    if dados.get("capa") == "sem":  # sem miniatura: nenhum pedido ao YouTube antes do toque (03/12/2026)
        return (f'<figure class="inst-figura inst-video"><a class="inst-video-capa inst-video-sem-capa" '
                f'href="https://www.youtube.com/watch?v={yt}" data-yt="{yt}" data-titulo="{nome}" target="_blank" '
                f'rel="noopener" aria-label="Assistir ao vídeo: {nome}"><span class="inst-video-tocar" aria-hidden="true"></span>'
                f'<span class="inst-video-nome"><b>{nome}</b>{canal} · YouTube</span></a>'
                '<figcaption>Toque para assistir aqui mesmo. O vídeo é do YouTube e só é carregado depois do toque.</figcaption></figure>')
    return (f'<figure class="inst-figura inst-video"><a class="inst-video-capa" href="https://www.youtube.com/watch?v={yt}" '
            f'data-yt="{yt}" data-titulo="{nome}" target="_blank" rel="noopener" aria-label="Assistir ao vídeo: {nome}">'
            f'<img src="https://i.ytimg.com/vi/{yt}/hqdefault.jpg" width="480" height="360" alt="">'
            '<span class="inst-video-tocar" aria-hidden="true"></span></a>'
            f'<figcaption><b>{nome}</b>Vídeo do canal {canal}, no YouTube. Toque para assistir.</figcaption></figure>')


EVENTO_JS = """<script>
  /* Cliques medidos: <a data-evento="nome" data-origem="…"> manda o evento ao GA4 (docs/rastreamento.md). */
  document.querySelectorAll('a[data-evento]').forEach(function (a) {
    a.addEventListener('click', function () {
      if (typeof gtag === 'function') gtag('event', a.getAttribute('data-evento'), { origem: a.getAttribute('data-origem') || '' });
    });
  });
</script>"""

# Só entra nas páginas que têm vídeo, para as outras não mudarem de tamanho.
VIDEO_CSS = """  <style>
    /* Vídeos do YouTube (09/11/2026): capa clicável; o player só carrega depois do toque. */
    .inst-video { max-width: 720px; margin-left: auto; margin-right: auto; }
    .inst-video-capa { position: relative; display: block; aspect-ratio: 16 / 9; background: #000; }
    .inst-video-capa img, .inst-video iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; object-fit: cover; }
    .inst-video-quadro { position: relative; aspect-ratio: 16 / 9; background: #000; }
    .inst-video-tocar { position: absolute; left: 50%; top: 50%; width: 76px; height: 76px; margin: -38px 0 0 -38px; border-radius: 50%; background: var(--red); box-shadow: 0 6px 22px rgba(0, 0, 0, .45); }
    .inst-video-tocar::after { content: ""; position: absolute; left: 30px; top: 22px; border-style: solid; border-width: 16px 0 16px 26px; border-color: transparent transparent transparent #fff; }
    .inst-video-capa:hover .inst-video-tocar, .inst-video-capa:focus-visible .inst-video-tocar { background: var(--red-dark); }
    .inst-video-capa:focus-visible { outline: 3px solid var(--red); outline-offset: 2px; }
    .inst-video figcaption b { display: block; color: var(--black); font-size: .98rem; margin: 0 0 2px; }
    /* Capa sem miniatura (data-capa="sem", 03/12/2026): título e canal no lugar da imagem; nada vem do YouTube antes do toque. */
    .inst-video a.inst-video-sem-capa { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; padding: 18px 16px; background: #1d1d1f; color: #fff; text-align: center; text-decoration: none; }
    .inst-video-sem-capa .inst-video-tocar { position: relative; left: auto; top: auto; margin: 0; flex: none; }
    .inst-video-nome { font-size: .86rem; line-height: 1.35; color: #d8d8dc; max-width: 34em; }
    .inst-video-nome b { display: block; color: #fff; font-size: 1.02rem; line-height: 1.3; margin: 0 0 4px; }
    @media (max-width: 520px) {
      .inst-video-sem-capa .inst-video-tocar { width: 60px; height: 60px; }
      .inst-video-sem-capa .inst-video-tocar::after { left: 24px; top: 17px; border-width: 13px 0 13px 21px; }
      .inst-video-nome b { font-size: .96rem; }
    }
  </style>"""

VIDEO_JS = """<script>
  /* Vídeos: troca a capa pelo player do YouTube (sem cookie até tocar). Sem JavaScript, a capa abre o YouTube. */
  document.querySelectorAll('.inst-video-capa').forEach(function (capa) {
    capa.addEventListener('click', function (e) {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      var quadro = document.createElement('div');
      quadro.className = 'inst-video-quadro';
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + capa.getAttribute('data-yt') + '?autoplay=1&rel=0';
      f.title = capa.getAttribute('data-titulo');
      f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      f.allowFullscreen = true;
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      quadro.appendChild(f);
      capa.parentNode.replaceChild(quadro, capa);
      if (typeof gtag === 'function') gtag('event', 'video_start', { video_provider: 'youtube', video_title: f.title });
    });
  });
</script>"""


# Só entra nas páginas que têm o material com e-mail (o manual de identidade).
MATERIAL_CSS = """  <style>
    /* Material com e-mail (11/11/2026): capa ao lado do formulário no computador; um sob o outro no celular. */
    .inst-material { display: grid; grid-template-columns: 200px minmax(0, 1fr); gap: 28px; align-items: start; margin: 22px 0 8px; padding: 24px; border: 1px solid var(--line); border-top: 4px solid var(--red); border-radius: 14px; background: var(--soft); }
    .inst-material [hidden] { display: none !important; }
    .inst-material-capa { margin: 0; border: 1px solid var(--line); border-radius: 8px; overflow: hidden; background: #fff; box-shadow: 0 6px 18px rgba(0, 0, 0, .08); }
    .inst-material-capa img { display: block; width: 100%; height: auto; }
    .inst-secao .inst-material-ficha { margin: 0 0 14px; font-size: .9rem; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; color: var(--muted); }
    .inst-material-form { display: grid; gap: 12px; }
    .inst-material-rotulo { margin-bottom: -6px; font-size: 1rem; font-weight: 700; color: var(--black); }
    .inst-material input[type=email], .inst-material input[type=tel] { width: 100%; min-height: 52px; padding: 12px 14px; border: 1.5px solid #6b7480; border-radius: 8px; background: #fff; color: var(--black); font: inherit; font-size: 17px; box-sizing: border-box; }
    .inst-material input[type=email]:focus-visible, .inst-material input[type=tel]:focus-visible { outline: 3px solid var(--red); outline-offset: 1px; }
    .inst-material-aceite { display: flex; gap: 12px; align-items: flex-start; font-size: .95rem; line-height: 1.55; color: var(--text); cursor: pointer; }
    .inst-material-opcional { font-weight: 400; color: var(--muted); }
    .inst-material-aceite input { flex: 0 0 auto; width: 24px; height: 24px; margin: 1px 0 0; accent-color: var(--red); }
    .inst-material button.btn, .inst-material-baixar .btn { min-height: 52px; width: 100%; justify-content: center; font-size: 1.05rem; border: 0; cursor: pointer; }
    .inst-material button[disabled] { opacity: .7; cursor: progress; }
    .inst-material-armadilha { position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }
    .inst-secao .inst-material-recado { margin: 14px 0 0; font-size: 1.05rem; line-height: 1.5; font-weight: 600; color: #14532d; }
    .inst-secao .inst-material-recado:empty { display: none; }
    .inst-secao .inst-material-recado[data-erro] { color: #991b1b; }
    .inst-secao .inst-material-baixar { margin: 14px 0 0; }
    /* A caixa do alto (27/11/2026): o mesmo pedido da seção do PDF, logo abaixo do título, para caber na primeira tela. */
    .inst-material-topo { grid-template-columns: 1fr; gap: 14px; max-width: 620px; margin: 22px 0 6px; padding: 20px; background: #fff; box-shadow: 0 10px 28px rgba(0, 0, 0, .08); }
    .inst-material-topo .inst-material-cab { display: flex; gap: 14px; align-items: center; }
    .inst-material-topo .inst-material-capa { flex: 0 0 76px; max-width: 76px; box-shadow: 0 3px 10px rgba(0, 0, 0, .12); }
    .inst-material-topo .inst-material-titulo { margin: 0 0 4px; font-size: 1.3rem; line-height: 1.25; font-weight: 800; color: var(--black); }
    .inst-material-topo .inst-material-ficha { margin: 0; font-size: .88rem; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; color: var(--muted); }
    .inst-material-topo .inst-material-como { margin: 0; font-size: 1rem; line-height: 1.5; color: var(--text); }
    .inst-material-topo .inst-material-recado { margin: 4px 0 0; font-size: 1.05rem; line-height: 1.5; font-weight: 600; color: #14532d; }
    .inst-material-topo .inst-material-recado:empty { display: none; }
    .inst-material-topo .inst-material-recado[data-erro] { color: #991b1b; }
    .inst-material-topo .inst-material-baixar { margin: 4px 0 0; }
    @media (max-width: 620px) {
      .inst-material { grid-template-columns: 1fr; padding: 18px; gap: 18px; }
      .inst-material-capa { max-width: 150px; }
    }
  </style>"""

# A lista do kit para a família. Cada item: o nome (igual ao da tabela de lista-emergencia) e a quantidade, em que
# {p} é o número de pessoas, {pessoas} "1 pessoa"/"N pessoas", {agua} 6 litros por pessoa (2 por dia, 3 dias) e
# {agua4} 12 por pessoa. "um|vários" escolhe o texto de uma pessoa ou de mais de uma.
ITENS_DA_FAMILIA = [
    ("Água potável", "{agua} litros para 3 dias (2 litros por pessoa, por dia). Se couber, {agua4} litros"),
    ("Comida que não estraga", "para {pessoas}, por 3 dias, e um abridor de latas manual"),
    ("Lanterna e pilhas extras", "1 lanterna|{p} lanternas (uma por pessoa, se possível)"),
    ("Rádio a pilha ou a manivela", "1"),
    ("Kit de primeiros socorros", "1"),
    ("Remédios de uso contínuo", "para pelo menos 7 dias, com as receitas de quem usa"),
    ("Cópias de documentos", "os seus, num saco plástico fechado|das {p} pessoas, num saco plástico fechado"),
    ("Celular, carregador e bateria portátil", "carregados"),
    ("Contatos anotados em papel", "1 folha"),
    ("Dinheiro em espécie", "algum troco"),
    ("Higiene", "para {pessoas}, por 3 dias"),
    ("Roupa, calçado fechado e capa de chuva", "1 muda|{p} mudas (uma por pessoa)"),
    ("Manta térmica ou cobertor", "1|{p} (um por pessoa)"),
    ("Apito", "1"),
    ("Ferramenta multiuso e fita adesiva", "1 de cada"),
    ("Chaves reserva", "de casa e do carro"),
]
# Os acréscimos, com as palavras da seção cada-casa.
EXTRAS_DA_FAMILIA = {
    "bebe": ("Para o bebê ou a criança", "fraldas, mamadeiras, fórmula infantil e papinhas"),
    "idoso": ("Para o idoso ou a pessoa com deficiência", "óculos de grau reserva, aparelho auditivo com pilhas extras e o andador, para quem usa. Combine antes quem ajuda quem a sair de casa"),
    "animal": ("Para o animal de estimação", "ração, água, os remédios do animal, potes, guia e caixa de transporte. Deixe a identificação presa à coleira"),
}
PAGINA_DA_FAMILIA = "kit-de-emergencia"

FAMILIA_CSS = """  <style>
    /* A lista do kit para a família (gerar_institucional.py). */
    .inst-material[hidden] { display: none !important; }
    .kit-familia { max-width: 620px; margin: 22px 0 6px; padding: 20px; border: 1px solid var(--line); border-top: 4px solid var(--red); border-radius: 14px; background: #fff; box-shadow: 0 10px 28px rgba(0, 0, 0, .08); }
    .kit-familia[hidden], .kit-familia [hidden] { display: none !important; }
    .kit-familia-titulo { margin: 0 0 6px; font-size: 1.35rem; line-height: 1.25; font-weight: 800; color: var(--black); }
    .kit-familia-sub { margin: 0 0 16px; font-size: 1.05rem; line-height: 1.5; color: var(--text); }
    .kit-familia-rotulo { margin: 0 0 10px; font-size: 1.1rem; font-weight: 700; color: var(--black); }
    .kit-familia-passo { margin: 0 0 18px; }
    .kit-familia-contador { display: flex; align-items: center; gap: 14px; }
    .kit-familia-contador button { width: 56px; height: 56px; border: 2px solid var(--black); border-radius: 12px; background: #fff; color: var(--black); font: inherit; font-size: 1.8rem; font-weight: 700; line-height: 1; cursor: pointer; }
    .kit-familia-contador button[disabled] { opacity: .35; cursor: default; }
    .kit-familia-contador output { min-width: 150px; text-align: center; font-size: 1.3rem; font-weight: 800; color: var(--black); }
    .kit-familia-opcao { display: flex; align-items: center; gap: 14px; min-height: 56px; margin: 0 0 10px; padding: 10px 14px; border: 1.5px solid #6b7480; border-radius: 12px; font-size: 1.1rem; line-height: 1.35; color: var(--black); cursor: pointer; }
    .kit-familia-opcao input { flex: 0 0 auto; width: 26px; height: 26px; margin: 0; accent-color: var(--red); }
    .kit-familia-opcao:has(input:checked) { border-color: var(--red); background: var(--soft); }
    .kit-familia-resultado p:has(> .btn) { margin: 0 0 14px; }
    .kit-familia .btn { min-height: 54px; width: 100%; justify-content: center; font-size: 1.1rem; border: 0; cursor: pointer; }
    .kit-familia button:focus-visible, .kit-familia-opcao:focus-within { outline: 3px solid var(--red); outline-offset: 2px; }
    .kit-familia-resultado h3 { margin: 0 0 6px; font-size: 1.3rem; line-height: 1.25; font-weight: 800; color: var(--black); }
    .kit-familia-nota { margin: 0 0 12px; font-size: 1rem; line-height: 1.5; color: var(--muted); }
    .kit-familia-lista { list-style: none; margin: 0 0 14px; padding: 0; border-top: 1px solid var(--line); }
    .kit-familia-lista li { margin: 0; border-bottom: 1px solid var(--line); }
    .kit-familia-lista label { display: flex; align-items: flex-start; gap: 14px; min-height: 52px; padding: 12px 2px; font-size: 1.05rem; line-height: 1.45; color: var(--text); cursor: pointer; }
    .kit-familia-lista input { flex: 0 0 auto; width: 26px; height: 26px; margin: 1px 0 0; accent-color: var(--red); }
    .kit-familia-lista strong { color: var(--black); }
    .kit-familia-lista input:checked + span { color: var(--muted); text-decoration: line-through; }
    .kit-familia-lista .kit-familia-extra strong { color: var(--red); }
    .kit-familia-refazer { min-height: 48px; padding: 8px 4px; border: 0; background: none; color: var(--red); font: inherit; font-size: 1.05rem; font-weight: 700; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
  </style>"""

FAMILIA_HTML = """
        <div class="kit-familia" id="minha-lista" hidden>
          <div data-kf="perguntas">
            <h2 class="kit-familia-titulo">Monte a lista do kit para a sua família</h2>
            <p class="kit-familia-sub">Responda abaixo e a lista aparece aqui, com as quantidades certas para a sua casa.</p>
            <div class="kit-familia-passo">
              <p class="kit-familia-rotulo" id="kf-pessoas">Quantas pessoas moram na casa?</p>
              <div class="kit-familia-contador" role="group" aria-labelledby="kf-pessoas"><button type="button" data-kf="menos" aria-label="Uma pessoa a menos">−</button><output data-kf="pessoas" aria-live="polite">2 pessoas</output><button type="button" data-kf="mais" aria-label="Uma pessoa a mais">+</button></div>
            </div>
            <div class="kit-familia-passo">
              <p class="kit-familia-rotulo">Marque o que tem na sua casa:</p>
              <label class="kit-familia-opcao"><input type="checkbox" data-kf="bebe"><span>Bebê ou criança pequena</span></label>
              <label class="kit-familia-opcao"><input type="checkbox" data-kf="idoso"><span>Idoso ou pessoa com deficiência</span></label>
              <label class="kit-familia-opcao"><input type="checkbox" data-kf="animal"><span>Animal de estimação</span></label>
            </div>
            <button type="button" class="btn btn-red" data-kf="ver">Ver a minha lista</button>
          </div>
          <div class="kit-familia-resultado" data-kf="resultado" tabindex="-1" hidden>
            <h3 data-kf="titulo"></h3>
            <p class="kit-familia-nota">Para os 3 primeiros dias (72 horas). Toque num item para marcar o que você já tem.</p>
            <p><a class="btn btn-red" href="#receber">Guardar a lista no meu e-mail</a></p>
            <ul class="kit-familia-lista" data-kf="lista"></ul>
            <button type="button" class="kit-familia-refazer" data-kf="refazer">Mudar as respostas</button>
          </div>
        </div>"""

FAMILIA_JS = """<script>
  /* A lista do kit para a família: monta na tela e só então mostra a caixa do e-mail (gerar_institucional.py). */
  (function () {
    var raiz = document.getElementById('minha-lista'); if (!raiz) return;
    var ITENS = __ITENS__, EXTRAS = __EXTRAS__, MAX = 12;
    function q(n) { return raiz.querySelector('[data-kf=' + n + ']'); }
    var topo = document.querySelector('.inst-material-topo'), p = 2;
    var saida = q('pessoas'), menos = q('menos'), mais = q('mais'), perguntas = q('perguntas'), resultado = q('resultado');
    function pessoas(n) { return n === 1 ? '1 pessoa' : n + ' pessoas'; }
    function pintar() { saida.textContent = pessoas(p); menos.disabled = p <= 1; mais.disabled = p >= MAX; }
    function quanto(modelo) {
      var partes = modelo.split('|'), m = partes.length > 1 && p > 1 ? partes[1] : partes[0];
      return m.replace('{pessoas}', pessoas(p)).replace('{agua4}', String(p * 12)).replace('{agua}', String(p * 6)).replace('{p}', String(p));
    }
    function linha(nome, texto, extra) {
      var li = document.createElement('li'), l = document.createElement('label'), c = document.createElement('input'), s = document.createElement('span'), b = document.createElement('strong');
      c.type = 'checkbox'; b.textContent = nome + ':'; s.appendChild(b); s.appendChild(document.createTextNode(' ' + texto + '.'));
      if (extra) li.className = 'kit-familia-extra';
      l.appendChild(c); l.appendChild(s); li.appendChild(l); return li;
    }
    function codigo() { return [p, q('bebe').checked ? 1 : 0, q('idoso').checked ? 1 : 0, q('animal').checked ? 1 : 0].join('-'); }
    function mostrar(origem) {
      var ul = q('lista'); ul.textContent = '';
      ITENS.forEach(function (i) { ul.appendChild(linha(i[0], quanto(i[1]))); });
      ['bebe', 'idoso', 'animal'].forEach(function (k) { if (q(k).checked) ul.appendChild(linha(EXTRAS[k][0], EXTRAS[k][1], true)); });
      q('titulo').textContent = 'A lista da sua casa: ' + pessoas(p);
      perguntas.hidden = true; resultado.hidden = false;
      var c = codigo();
      [].forEach.call(document.querySelectorAll('.inst-material form'), function (f) {
        var i = f.querySelector('input[name=lista]');
        if (!i) { i = document.createElement('input'); i.type = 'hidden'; i.name = 'lista'; f.appendChild(i); }
        i.value = c;
      });
      if (topo) {
        var t = topo.querySelector('.inst-material-titulo'), como = topo.querySelector('.inst-material-como');
        if (t) t.textContent = 'Guarde esta lista no seu e-mail, grátis';
        if (como) como.textContent = 'Enviamos o link da sua lista e a versão em PDF, para imprimir. O botão de baixar também aparece aqui na hora.';
        topo.hidden = false;
      }
      try { var u = new URL(location.href); u.searchParams.set('lista', c); history.replaceState(null, '', u.pathname + u.search + '#minha-lista'); } catch (e) {}
      try { if (typeof gtag === 'function') gtag('event', 'kit_lista_montada', { origem: origem }); } catch (e) {}
    }
    menos.addEventListener('click', function () { if (p > 1) { p--; pintar(); } });
    mais.addEventListener('click', function () { if (p < MAX) { p++; pintar(); } });
    q('ver').addEventListener('click', function () { mostrar('pagina'); resultado.focus(); resultado.scrollIntoView({ block: 'start' }); });
    q('refazer').addEventListener('click', function () { resultado.hidden = true; perguntas.hidden = false; q('ver').focus(); });
    raiz.hidden = false; if (topo) topo.hidden = true; pintar();
    // A lista que veio no link da mensagem (?lista=4-1-0-1) abre já montada.
    var m = /^([1-9]|1[0-2])-([01])-([01])-([01])$/.exec(new URLSearchParams(location.search).get('lista') || '');
    if (m) { p = Number(m[1]); q('bebe').checked = m[2] === '1'; q('idoso').checked = m[3] === '1'; q('animal').checked = m[4] === '1'; pintar(); mostrar('email'); }
  })();
</script>"""


def familia(p: dict) -> tuple[str, str, str]:
    """O questionário, o estilo e o script da lista do kit para a família; vazio fora da página do kit."""
    if p["slug"] != PAGINA_DA_FAMILIA:
        return "", "", ""
    tabela = next(s["html"] for s in p["secoes"] if s["id"] == "lista-emergencia")
    nomes = [re.sub(r"<[^>]+>", "", n) for n in re.findall(r"<tr><td>(.*?)</td>", tabela, re.S)]
    assert nomes == [n for n, _ in ITENS_DA_FAMILIA], f"a tabela do kit mudou: acerte ITENS_DA_FAMILIA ({nomes})"
    js = (FAMILIA_JS.replace("__ITENS__", json.dumps([list(i) for i in ITENS_DA_FAMILIA], ensure_ascii=False))
          .replace("__EXTRAS__", json.dumps({k: list(v) for k, v in EXTRAS_DA_FAMILIA.items()}, ensure_ascii=False)))
    return FAMILIA_HTML, "\n" + FAMILIA_CSS, "\n" + js


MATERIAL_JS = """<script>
  /* Material com e-mail: manda o pedido para a Redação e, aceito, mostra o botão de baixar (gerar_institucional.py). */
  (function () {
    // Origem da visita (30/11/2026): só com "sim" para estatística no aviso de cookies; cópia, texto por texto, de
    // FUNCAO_ORIGEM_DA_VISITA (Redação, lib/newsletter/origem-da-visita.ts). Mudou lá, muda aqui e em site/index.html.
    function origemDaVisita(){
          var m=window.cvrjMedicao,c=null;if(!m||typeof m.ler!=='function')return{};
          try{c=m.ler()}catch(e){c=null}
          if(!c||!c.estatistica)return{medicao:false};
          var q=null,s={};try{q=new URLSearchParams(location.search)}catch(e){q=null}
          try{s=JSON.parse(sessionStorage.getItem('mcp_origem')||'{}')||{}}catch(e){s={}}
          function v(k){var x=(q&&q.get(k))||(typeof s[k]==='string'?s[k]:'');return String(x||'').slice(0,160)}
          return{medicao:true,visita:{utm_source:v('utm_source'),utm_medium:v('utm_medium'),utm_campaign:v('utm_campaign'),utm_content:v('utm_content'),clique:(v('gclid')||v('gbraid')||v('wbraid'))?'google':(v('fbclid')?'meta':'')}}
        }
    var caixas = [].slice.call(document.querySelectorAll('.inst-material')); if (!caixas.length) return;
    // A página pode ter duas caixas do mesmo material: a do alto e a da seção do PDF. O pedido aceito numa libera as duas.
    function liberar(recado) {
      caixas.forEach(function (c) {
        var cf = c.querySelector('form'), cr = c.querySelector('.inst-material-recado'), cb = c.querySelector('.inst-material-baixar');
        cf.hidden = true; cb.hidden = false; cr.removeAttribute('data-erro'); cr.textContent = recado;
      });
    }
    var chave = caixas[0].getAttribute('data-chave');
    try { if (window.localStorage && localStorage.getItem(chave)) liberar('Você já deixou o seu e-mail neste aparelho. Toque no botão para baixar.'); } catch (e) {}
    if (!window.fetch) return;
    caixas.forEach(function (caixa) {
    var f = caixa.querySelector('form'), r = caixa.querySelector('.inst-material-recado'), baixar = caixa.querySelector('.inst-material-baixar');
    // WhatsApp (opcional): a autorização dele só aparece quando há número, e só então é obrigatória.
    var zap = f.querySelector('input[name=whatsapp]'), zapAceite = f.querySelector('.inst-material-aceite-zap');
    if (zap && zapAceite) {
      var zapCaixa = zapAceite.querySelector('input');
      var verZap = function () { var tem = zap.value.replace(/\\D/g, '').length > 0; zapAceite.hidden = !tem; zapCaixa.required = tem; if (!tem) zapCaixa.checked = false; };
      zap.addEventListener('input', verZap); verZap();
    }
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var b = f.querySelector('button[type=submit]'), rotulo = b.textContent, d = new FormData(f);
      b.disabled = true; b.textContent = 'Enviando…'; r.removeAttribute('data-erro'); r.textContent = '';
      var o = origemDaVisita();
      fetch(f.action, { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: d.get('email'), site: d.get('site'), consentimento: d.get('consentimento') === '1', material: d.get('material'), origem: 'materia',
          whatsapp: String(d.get('whatsapp') || ''), consentimento_whatsapp: d.get('consentimento_whatsapp') === '1', medicao: o.medicao, visita: o.visita }) })
        .then(function (x) { return x.json().catch(function () { return {}; }); })
        .then(function (resp) {
          if (resp && resp.ok) {
            liberar('Pronto! Toque no botão abaixo para baixar. Também enviamos o link para o seu e-mail (confira a caixa de spam).');
            try { localStorage.setItem(chave, '1'); } catch (e) {}
            try { if (typeof gtag === 'function') gtag('event', caixa.getAttribute('data-evento'), { origem: 'pagina' }); } catch (e) {}
            // Um evento só para todos os materiais (20/11/2026): é o que o Google Ads importa, em vez de um por guia.
            try { if (typeof gtag === 'function') gtag('event', 'material_pedido', { origem: 'pagina', tipo: String(d.get('material') || '') }); } catch (e) {}
            try { if (typeof gtag === 'function' && String(d.get('whatsapp') || '').replace(/\\D/g, '')) gtag('event', 'whatsapp_deixado', { origem: 'pagina' }); } catch (e) {}
            // Conversão do Google Ads direto pela tag (30/11/2026): "Cadastro no site (e-mail e WhatsApp)", principal.
            // Não depende da importação do GA4; por isso o material_pedido NÃO deve ser importado (contaria duas vezes).
            try { if (typeof gtag === 'function') { gtag('config', 'AW-18530820790', { send_page_view: false }); gtag('event', 'conversion', { send_to: 'AW-18530820790/iEQbCL-JhMIdELbFl4RF' }); } } catch (e) {}
            var a = baixar.querySelector('a'); if (a) a.focus();
          } else {
            r.setAttribute('data-erro', '1'); r.textContent = (resp && resp.erro) || 'Não foi possível concluir agora. Tente de novo.';
          }
        })
        .catch(function () { r.setAttribute('data-erro', '1'); r.textContent = 'Não foi possível concluir agora. Confira a sua conexão e tente de novo.'; })
        .then(function () { b.disabled = false; b.textContent = rotulo; });
    });
    });
  })();
</script>"""


# Só entra na página do bazar. O formulário manda para api/bazar.php, que grava o registro e avisa a responsável do
# bazar (docs/bazar.md). As chaves dos itens e das entregas são as de MCP_BAZAR_ITENS e MCP_BAZAR_ENTREGAS, em
# api/lib/bazar.php: scripts/testar_bazar_integracao.php confere que as duas listas são iguais.
BAZAR_ITENS = [("roupas", "Roupas"), ("calcados", "Calçados"), ("acessorios", "Bolsas e acessórios"),
               ("cama-mesa-banho", "Cama, mesa e banho"), ("cozinha", "Utensílios de cozinha"), ("casa", "Objetos de casa"),
               ("aparelhos", "Pequenos aparelhos"), ("outros", "Outros itens")]
BAZAR_ENTREGAS = [("esta-semana", "Esta semana"), ("proxima-semana", "Na próxima semana"), ("este-mes", "Ainda neste mês"),
                  ("nao-sei", "Ainda não sei")]
BAZAR_API = "/matricula-cursos-presenciais/api/bazar.php"


def bazar_form() -> str:
    itens = "".join(f'<label class="bz-opcao"><input type="checkbox" name="itens" value="{c}"><span>{esc(r)}</span></label>' for c, r in BAZAR_ITENS)
    entregas = "".join(f'<label class="bz-opcao"><input type="radio" name="entrega" value="{c}"{" checked" if c == "nao-sei" else ""}><span>{esc(r)}</span></label>'
                       for c, r in BAZAR_ENTREGAS)
    return f"""<div class="inst-bazar">
<form class="bz-form" action="{BAZAR_API}" method="post" novalidate>
<div class="bz-campo"><label for="bz-nome">Seu nome</label><input id="bz-nome" name="nome" type="text" autocomplete="name" maxlength="120" required></div>
<div class="bz-campo"><label for="bz-telefone">Seu WhatsApp, com DDD</label><input id="bz-telefone" name="telefone" type="tel" inputmode="tel" autocomplete="tel-national" maxlength="20" placeholder="(21) 91234-5678" required><p class="bz-dica">É por ele que a equipe do bazar fala com você.</p></div>
<fieldset class="bz-campo" id="bz-itens"><legend>O que você quer doar? Marque tudo o que tiver.</legend>{itens}</fieldset>
<div class="bz-campo"><label for="bz-descricao">Quer contar mais? (não é obrigatório)</label><textarea id="bz-descricao" name="descricao" rows="3" maxlength="600" placeholder="Por exemplo: três sacos de roupa de criança e um jogo de panelas."></textarea></div>
<fieldset class="bz-campo"><legend>Quando você pretende trazer?</legend>{entregas}</fieldset>
<div class="bz-armadilha" aria-hidden="true"><label for="bz-site">Não preencha este campo</label><input id="bz-site" name="site" type="text" tabindex="-1" autocomplete="off"></div>
<label class="bz-opcao bz-aceite" id="bz-aceite"><input type="checkbox" name="aceite" value="1" required><span>Concordo que a Cruz Vermelha Brasileira Rio de Janeiro use o meu nome e o meu WhatsApp para combinar a entrega desta doação, como diz a <a href="/privacidade/">Política de Privacidade</a>.</span></label>
<p class="bz-recado" role="alert" aria-live="assertive"></p>
<button class="btn btn-red bz-enviar" type="submit">Avisar a equipe do bazar</button>
</form>
<div class="bz-pronto" hidden tabindex="-1">
<h3>Recebemos o seu aviso<span class="bz-pronto-nome"></span>!</h3>
<p>O seu protocolo é <strong class="bz-pronto-protocolo"></strong>. Anote ou tire uma foto desta tela.</p>
<p>Agora é só trazer a doação à sede, na Praça da Cruz Vermelha, 10, Centro, de segunda a sexta, das 10h às 17h. Se for preciso combinar algum detalhe, a equipe do bazar chama você pelo WhatsApp.</p>
</div>
<noscript><p>Este formulário precisa do JavaScript ligado no navegador. Sem ele, não tem problema: é só trazer a doação à sede no horário de atendimento.</p></noscript>
</div>"""


BAZAR_CSS = """  <style>
    /* Formulário do bazar (11/11/2026): pensado para o celular e para quem tem mais de 50 anos: letra grande, um campo
       por linha, opções que ocupam a largura toda e alvos de toque de 52 px. */
    .inst-bazar { margin: 18px 0 8px; padding: 22px; border: 1px solid var(--line); border-radius: 14px; background: var(--soft); }
    .bz-campo { margin: 0 0 22px; padding: 0; border: 0; min-width: 0; }
    .bz-campo > label:not(.bz-opcao), .bz-campo > legend { display: block; font-size: 1.08rem; font-weight: 700; color: var(--black); margin: 0 0 8px; padding: 0; line-height: 1.35; }
    .bz-campo input[type=text], .bz-campo input[type=tel], .bz-campo textarea { display: block; width: 100%; box-sizing: border-box; min-height: 52px; padding: 12px 14px; font: inherit; font-size: 1.1rem; line-height: 1.4; color: var(--black); background: var(--paper); border: 2px solid #8a94a3; border-radius: 10px; }
    .bz-campo input:focus, .bz-campo textarea:focus { outline: 3px solid var(--red); outline-offset: 1px; border-color: var(--red); }
    .bz-dica { font-size: .95rem !important; color: var(--muted) !important; margin: 6px 0 0 !important; }
    .bz-opcao { display: flex; align-items: center; gap: 12px; min-height: 52px; box-sizing: border-box; padding: 10px 14px; margin: 0 0 8px; background: var(--paper); border: 2px solid var(--line); border-radius: 10px; font-size: 1.06rem; line-height: 1.35; color: var(--text); cursor: pointer; }
    .bz-opcao input { flex: 0 0 auto; width: 24px; height: 24px; margin: 0; accent-color: var(--red); }
    .bz-opcao:has(input:checked) { border-color: var(--red); background: #fff5f5; }
    .bz-opcao:has(input:focus-visible) { outline: 3px solid var(--red); outline-offset: 1px; }
    .bz-aceite { align-items: flex-start; font-size: .98rem; margin: 0 0 18px; }
    .bz-aceite input { margin-top: 2px; }
    .bz-armadilha { position: absolute; left: -9999px; width: 1px; height: 1px; overflow: hidden; }
    .bz-erro > label:not(.bz-opcao), .bz-erro > legend { color: var(--red); }
    .bz-erro input[type=text], .bz-erro input[type=tel], .bz-erro textarea, .bz-opcao.bz-erro { border-color: var(--red); }
    .bz-recado { margin: 0 0 14px !important; font-size: 1.05rem !important; font-weight: 700; color: var(--red) !important; }
    .bz-recado:empty { display: none; }
    .inst-bazar .bz-enviar { display: block; width: 100%; min-height: 56px; font-size: 1.1rem; cursor: pointer; }
    .inst-bazar .bz-enviar[disabled] { opacity: .65; cursor: default; }
    .bz-pronto { padding: 4px 0; }
    .bz-pronto:focus { outline: none; }
    .bz-pronto h3 { margin: 0 0 10px; font-size: 1.3rem; color: var(--black); }
    .bz-pronto-protocolo { font-size: 1.2rem; white-space: nowrap; }
    @media (max-width: 620px) { .inst-bazar { padding: 16px 14px; } }
  </style>"""

BAZAR_JS = """<script>
  /* Formulário do bazar: manda o aviso para api/bazar.php e mostra o protocolo (gerar_institucional.py). */
  (function () {
    var caixa = document.querySelector('.inst-bazar'); if (!caixa || !window.fetch) return;
    var f = caixa.querySelector('form'), recado = f.querySelector('.bz-recado'), botao = f.querySelector('.bz-enviar'), pronto = caixa.querySelector('.bz-pronto');
    var alvos = { nome: '#bz-nome', telefone: '#bz-telefone', itens: '#bz-itens', descricao: '#bz-descricao', aceite: '#bz-aceite' };
    function limpar() {
      recado.textContent = '';
      Array.prototype.forEach.call(f.querySelectorAll('.bz-erro'), function (e) { e.classList.remove('bz-erro'); });
    }
    function erro(campo, texto) {
      recado.textContent = texto;
      var alvo = campo && alvos[campo] ? f.querySelector(alvos[campo]) : null;
      if (alvo) {
        var bloco = alvo.classList.contains('bz-campo') || alvo.classList.contains('bz-opcao') ? alvo : alvo.parentNode;
        bloco.classList.add('bz-erro');
        var foco = alvo.matches('input, textarea') ? alvo : alvo.querySelector('input');
        if (foco) foco.focus();
        bloco.scrollIntoView({ block: 'center' });
      }
    }
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      limpar();
      var d = new FormData(f), itens = d.getAll('itens');
      var nome = String(d.get('nome') || '').trim(), telefone = String(d.get('telefone') || '').replace(/\D/g, ''), descricao = String(d.get('descricao') || '').trim();
      if (nome.length < 2) return erro('nome', 'Digite o seu nome.');
      if (telefone.length < 10 || telefone.length > 13) return erro('telefone', 'Digite o seu celular com DDD, por exemplo (21) 91234-5678.');
      if (!itens.length) return erro('itens', 'Marque pelo menos um tipo de item que você quer doar.');
      if (itens.indexOf('outros') !== -1 && descricao.length < 3) return erro('descricao', 'Você marcou “Outros itens”: escreva quais são.');
      if (!d.get('aceite')) return erro('aceite', 'Marque que você concorda com o uso dos seus dados para combinarmos a entrega.');
      var rotulo = botao.textContent;
      botao.disabled = true; botao.textContent = 'Enviando…';
      fetch(f.action, { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ nome: nome, telefone: String(d.get('telefone') || ''), itens: itens, descricao: descricao, entrega: d.get('entrega') || 'nao-sei', aceite: true, site: d.get('site') || '' }) })
        .then(function (x) { return x.json().catch(function () { return {}; }); })
        .then(function (r) {
          if (r && r.ok) {
            caixa.querySelector('.bz-pronto-nome').textContent = r.nome ? ', ' + r.nome : '';
            caixa.querySelector('.bz-pronto-protocolo').textContent = r.protocolo || '';
            f.hidden = true; pronto.hidden = false; pronto.focus();
            pronto.scrollIntoView({ block: 'center' });
            try { if (typeof gtag === 'function') gtag('event', 'bazar_registrar', { origem: 'pagina' }); } catch (e) {}
          } else {
            erro(r && r.campo, (r && r.erro) || 'Não foi possível enviar agora. Tente de novo em instantes.');
          }
        })
        .catch(function () { erro(null, 'Não foi possível enviar agora. Confira a sua internet e tente de novo.'); })
        .then(function () { botao.disabled = false; botao.textContent = rotulo; });
    });
  })();
</script>"""


def tratar_html(html: str, titulo: str = "") -> str:
    """Links externos abrem em outra aba; tabelas ganham rolagem horizontal no celular."""
    def link(m: re.Match) -> str:
        attrs = m.group(1)
        href = re.search(r'href="([^"]+)"', attrs)
        if href and href.group(1).startswith("http") and not href.group(1).startswith(ORIGEM) and "target=" not in attrs:
            attrs += ' target="_blank" rel="noopener"'
        return f"<a{attrs}>"
    html = re.sub(r'<div class="inst-video"([^>]*)></div>', video, html)
    html = html.replace('<div class="inst-bazar"></div>', bazar_form())
    html = re.sub(r"<a(\s[^>]*)>", link, html)
    # Figuras ficam abaixo da primeira dobra: carregam quando se aproximam da tela.
    html = re.sub(r"<img(?![^>]*\bloading=)", '<img loading="lazy" decoding="async"', html)
    # A caixa rola na horizontal no celular: tabindex deixa rolar pelo teclado, e o rótulo diz o que é. O rótulo
    # leva o título da seção (e um número, se a seção tiver mais de uma tabela) para cada região ter nome único.
    tabelas = html.count('<table class="inst-tabela">')
    contador = iter(range(1, tabelas + 1))
    def caixa(_m: re.Match) -> str:
        n = next(contador)
        nome = f"Tabela: {titulo}" if titulo else "Tabela"
        if tabelas > 1:
            nome += f" ({n} de {tabelas})"
        return (f'<div class="inst-tabela-rolagem" tabindex="0" role="region" aria-label="{esc(nome)}, '
                'role para o lado para ver todas as colunas"><table class="inst-tabela">')
    html = re.sub(r'<table class="inst-tabela">', caixa, html)
    html = html.replace("</table>", "</table></div>")
    return html


def url_de(slug: str) -> str:
    return f"{ORIGEM}/{slug}/"


def trilha(p: dict) -> list[tuple[str, str]]:
    itens = [("Início", f"{ORIGEM}/")]
    if p["slug"] in QUEM_SOMOS:
        itens.append(("Quem somos", url_de("quem-somos")))
    elif p["slug"] in VOLUNTARIADO:
        itens.append(("Voluntariado", url_de("voluntariado")))
    elif p["slug"] in KIT:
        itens.append(("Kit de emergência", url_de("kit-de-emergencia")))
    itens.append((NOMES_CURTOS[p["slug"]], url_de(p["slug"])))
    return itens


def cabecalho(partes: dict, slug: str) -> str:
    header = partes["header"].replace(' aria-current="page"', "")
    alvo = f'<a href="/{slug}/">'
    if alvo in header:
        header = header.replace(alvo, f'<a href="/{slug}/" aria-current="page">', 1)
    return header


def json_ld(p: dict, paginas: dict) -> str:
    url = url_de(p["slug"])
    tipo = "AboutPage" if p["slug"] == "quem-somos" else "WebPage"
    pagina = {
        "@type": tipo, "@id": f"{url}#pagina", "url": url, "name": p["h1"], "description": p["descricao_seo"],
        "inLanguage": "pt-BR", "isPartOf": {"@id": f"{ORIGEM}/#site"},
        "publisher": {"@id": f"{ORIGEM}/#organizacao"}, "breadcrumb": {"@id": f"{url}#trilha"},
        "dateModified": atualizado_em(p).isoformat(),
        "citation": [f["url"] for f in p["fontes"]],
    }
    if p.get("imagem_og"):
        pagina["primaryImageOfPage"] = {"@type": "ImageObject", "url": imagem_og(p), "width": 1200, "height": 630}
    figuras = [m if m.startswith("http") else f"{ORIGEM}{m}" for s in p["secoes"]
               for m in re.findall(r'<img[^>]*\ssrc="([^"]+)"', s["html"])]
    if figuras:
        pagina["image"] = figuras
    if p["slug"] == "quem-somos":
        pagina["about"] = {"@id": f"{ORIGEM}/#organizacao"}
        pagina["mainEntity"] = {"@id": f"{ORIGEM}/#organizacao"}
    grafo = [pagina, {
        "@type": "BreadcrumbList", "@id": f"{url}#trilha",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(trilha(p))],
    }]
    if p.get("termos"):
        conjunto = f"{url}#principios"
        pagina["mainEntity"] = {"@id": conjunto}
        pagina["isBasedOn"] = "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8885.htm"
        pagina["about"] = {"@type": "Thing", "name": "Princípios Fundamentais do Movimento Internacional da Cruz Vermelha e do Crescente Vermelho",
                           "sameAs": "https://www.wikidata.org/wiki/Q19284407"}
        grafo.append({"@type": "DefinedTermSet", "@id": conjunto, "name": "Princípios Fundamentais do Movimento Internacional da Cruz Vermelha e do Crescente Vermelho",
                      "inLanguage": "pt-BR",
                      "hasDefinedTerm": [{"@type": "DefinedTerm", "@id": f"{url}#{t['id']}", "name": t["nome"], "description": t["descricao"],
                                          "url": f"{url}#{t['id']}", "inDefinedTermSet": {"@id": conjunto}} for t in p["termos"]]})
    if p.get("normas"):
        lista = f"{url}#normas"
        pagina["mainEntity"] = {"@id": lista}
        itens = []
        for i, n in enumerate(p["normas"]):
            norma = {"@type": "Legislation", "name": n["nome"], "legislationIdentifier": n["identificador"],
                     "legislationDate": n["data"], "legislationType": n["tipo"], "url": n["url"],
                     "legislationJurisdiction": n["jurisdicao"]}
            forca = FORCA_LEGAL.get(n["situacao"].strip().lower())
            if forca:
                norma["legislationLegalForce"] = forca
            itens.append({"@type": "ListItem", "position": i + 1, "item": norma})
        grafo.append({"@type": "ItemList", "@id": lista, "name": "Leis e decretos da Cruz Vermelha Brasileira e da filial", "itemListElement": itens})
    if p.get("perguntas"):
        grafo.append({"@type": "FAQPage", "@id": f"{url}#perguntas", "isPartOf": {"@id": f"{url}#pagina"},
                      "mainEntity": [{"@type": "Question", "name": q["pergunta"],
                                      "acceptedAnswer": {"@type": "Answer", "text": resposta_texto(q)}} for q in p["perguntas"]]})
    ld = {"@context": "https://schema.org", "@graph": grafo}
    texto = json.dumps(ld, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f'  <script type="application/ld+json">\n{texto}\n  </script>'


# O bloco de ação: os três caminhos que funcionam hoje (a doação online, o cadastro do voluntariado e o contato).
ACAO = """    <section class="inst-acao" aria-labelledby="inst-acao-titulo">
      <div class="wrap">
        <div class="inst-acao-caixa">
          <h2 id="inst-acao-titulo">Ajude a Cruz Vermelha Brasileira Rio de Janeiro</h2>
          <p>Doe para manter a formação de voluntários e as ações da filial, cadastre-se no voluntariado ou fale com a equipe, que responde pelo e-mail institucional.</p>
          <div class="cta-row">
            <a class="btn btn-red" href="/doe/">Doe agora</a>
            <a class="btn btn-outline" href="/voluntariado/cadastro/">Seja voluntário</a>
            <a class="btn btn-outline" href="/#contato">Fale com a filial</a>
          </div>
        </div>
      </div>
    </section>"""


# O convite para apoiar nos guias (CONVITE_APOIO). Só o que a página de doação diz: PIX ou cartão, a partir de R$ 5,
# em menos de um minuto, e para onde vai a doação. O voluntariado é presencial, só para quem mora na cidade do Rio e
# tem 18 anos ou mais: o botão diz "no Rio" porque os guias são lidos no Brasil inteiro.
APOIO_CSS = """  <style>
    /* Convite para apoiar nos guias (19/11/2026): uma linha leve no topo e um bloco curto depois do PDF. */
    .inst-apoio-linha { margin: 18px 0 0; max-width: 66ch; font-size: 1rem; line-height: 1.6; color: var(--text); }
    .inst-apoio-linha a { padding: 12px 0; color: var(--red); font-weight: 700; text-decoration: underline; text-underline-offset: 3px; text-decoration-thickness: 1px; white-space: nowrap; }
    .inst-apoio { margin: 0 0 38px; padding: 22px 24px; border: 1px solid var(--line); border-left: 5px solid var(--red); border-radius: 14px; background: var(--paper); }
    .inst-apoio h2 { font-size: 1.25rem; line-height: 1.3; letter-spacing: -.01em; margin: 0 0 8px; }
    .inst-apoio p { font-size: 1.04rem; line-height: 1.6; color: var(--text); margin: 0 0 16px; max-width: 64ch; }
    .inst-apoio .inst-apoio-nota { font-size: 1rem; color: var(--muted); margin: 14px 0 0; }
    .inst-apoio a.btn { text-decoration: none; }
    /* O botão do guia (PDF/material) continua sendo o maior e o único com sombra: o convite não compete com ele. */
    .inst-apoio .btn-red { box-shadow: none; }
    @media (max-width: 620px) { .inst-apoio { padding: 20px 18px; } .inst-apoio .cta-row { align-items: flex-start; } }
  </style>"""

APOIO_JS = """<script>
  /* Convite para apoiar: quem chegou ao guia por anúncio (utm_*, gclid, fbclid no endereço) leva esses parâmetros para
     /doe/ e para o cadastro no clique, e a origem fica gravada lá. Só reescreve o link: não guarda nada. */
  (function () {
    try {
      var aqui = new URLSearchParams(location.search), levar = [];
      ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid'].forEach(function (k) {
        var v = aqui.get(k); if (v) levar.push([k, v]);
      });
      if (!levar.length) return;
      document.querySelectorAll('a[data-evento^="apoio_"]').forEach(function (a) {
        function acrescentar() {
          var u = new URL(a.getAttribute('href'), location.href);
          levar.forEach(function (par) { if (!u.searchParams.has(par[0])) u.searchParams.set(par[0], par[1]); });
          a.setAttribute('href', u.pathname + u.search + u.hash);
        }
        ['click', 'auxclick', 'contextmenu'].forEach(function (ev) { a.addEventListener(ev, acrescentar); });
      });
    } catch (e) { /* navegador antigo: o link segue sem os parâmetros */ }
  })();
</script>"""


def apoio_linha(slug: str) -> str:
    """A linha do topo, logo depois do índice "Nesta página"."""
    return ('\n        <p class="inst-apoio-linha">Guia gratuito da Cruz Vermelha Brasileira Rio de Janeiro. Quer apoiar este '
            f'trabalho? <a href="/doe/?de={slug}" data-evento="apoio_doar" data-origem="{slug}-topo">Doe a partir de R$ 5</a>.</p>')


def apoio_bloco(slug: str) -> str:
    """O bloco do meio, depois da seção do PDF (ou da primeira seção)."""
    return f"""      <aside class="inst-apoio" aria-labelledby="inst-apoio-titulo">
        <h2 id="inst-apoio-titulo">Este guia é gratuito</h2>
        <p>Sua doação, a partir de R$ 5, ajuda a manter a formação de voluntários, a capacitação em primeiros socorros e as ações humanitárias da filial. Leva menos de um minuto, por PIX ou cartão.</p>
        <div class="cta-row">
          <a class="btn btn-red" href="/doe/?de={slug}" data-evento="apoio_doar" data-origem="{slug}-meio">Doe agora</a>
          <a class="btn btn-outline" href="/voluntariado/cadastro/" data-evento="apoio_voluntario" data-origem="{slug}-meio">Seja voluntário no Rio</a>
        </div>
        <p class="inst-apoio-nota">O voluntariado é presencial, para quem mora na cidade do Rio de Janeiro e tem 18 anos ou mais.</p>
      </aside>"""


# Guia de emergência (02/12/2026): o quadro "Em perigo" no topo, os telefones em destaque e a barra fixa no pé da tela.
EMERGENCIA_CSS = """  <style>
    #em-perigo { padding: 20px 22px 8px; border: 2px solid var(--red); border-radius: 14px; background: #fff5f5; }
    #em-perigo h2 { color: var(--red); }
    #em-perigo li { font-weight: 500; }
    .inst-secao blockquote { margin: 0 0 16px; padding: 14px 18px; border-left: 4px solid var(--red); background: var(--soft); border-radius: 0 12px 12px 0; }
    .inst-secao blockquote p { margin: 0; font-weight: 600; }
    .inst-secao a[href^="tel:"], .inst-secao a[href^="sms:"] { font-weight: 800; white-space: nowrap; }
    body { padding-bottom: 64px; }
    .guia-emergencia { position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; display: flex; justify-content: center; align-items: center; gap: 14px; padding: 10px 16px; background: var(--red); color: #fff; font-weight: 800; font-size: 1.05rem; box-shadow: 0 -2px 12px rgba(0,0,0,.18); }
    .guia-emergencia a { color: #fff; text-decoration: underline; text-underline-offset: 3px; min-height: 44px; display: inline-flex; align-items: center; padding: 0 6px; }
  </style>"""
EMERGENCIA_BARRA = """  <aside class="guia-emergencia" aria-label="Telefones de emergência">
    <span>Emergência:</span> <a href="tel:199">199</a> <span aria-hidden="true">/</span> <a href="tel:193">193</a>
  </aside>"""


def relacionadas(p: dict, paginas: dict) -> str:
    cartoes = []
    for slug in p.get("relacionadas", []):
        if slug in paginas and slug != p["slug"]:
            q = paginas[slug]
            cartoes.append((f"/{slug}/", NOMES_CURTOS.get(slug, q["h1"]), q["lead"]))
        elif slug in EXISTENTES:
            cartoes.append(EXISTENTES[slug])
    guias = mais_guias(p, paginas)
    if not cartoes and not guias:
        return ""
    itens = "\n          ".join(f'<a class="inst-cartao" href="{esc(u)}"><b>{esc(t)}</b><span>{esc(d)}</span></a>' for u, t, d in cartoes[:4])
    bloco = f"""        <h2 id="inst-relacionadas-titulo">Veja também</h2>
        <div class="inst-cartoes">
          {itens}
        </div>""" if cartoes else ""
    rotulo = "inst-relacionadas-titulo" if cartoes else "inst-guias-titulo"
    return f"""    <section class="inst-relacionadas" aria-labelledby="{rotulo}">
      <div class="wrap">
{bloco}{guias}
      </div>
    </section>"""


def mais_guias(p: dict, paginas: dict) -> str:
    """Nos guias gratuitos, a lista dos outros guias (ver GUIAS). É <div role="navigation">, não <nav>: o CSS da
    home esconde <nav> solto em tela estreita (o menu do cabeçalho), e a lista sumia no celular."""
    if p["slug"] not in GUIAS:
        return ""
    itens = "\n            ".join(f'<li><a href="/{g}/">{esc(NOMES_CURTOS.get(g, paginas[g]["h1"]))}</a></li>'
                                  for g in GUIAS if g != p["slug"] and g in paginas)
    return f"""
        <div class="inst-guias" role="navigation" aria-labelledby="inst-guias-titulo">
          <h2 id="inst-guias-titulo">Mais guias gratuitos</h2>
          <ul>
            {itens}
          </ul>
        </div>"""


def material_do_alto(p: dict) -> str:
    """A caixa de pedido do PDF repetida logo abaixo do título (27/11/2026). No celular, a caixa da seção ficava de
    4 a 7 telas abaixo do topo; quem chega pelo anúncio decide na primeira. É a mesma caixa (mesmo material, mesmo
    aceite, letra por letra), com outro id no campo e um título curto. Só nos guias (GUIAS)."""
    if p["slug"] not in GUIAS:
        return ""
    for s in p["secoes"]:
        i = s["html"].find('<div class="inst-material"')
        if i < 0:
            continue
        # O bloco vai da abertura ao </div> que a fecha (as <div> de dentro contam).
        nivel, j = 0, i
        for m in re.finditer(r"<div\b|</div>", s["html"][i:]):
            nivel += 1 if m.group(0) != "</div>" else -1
            if nivel == 0:
                j = i + m.end()
                break
        bloco = s["html"][i:j]
        capa = re.search(r'<figure class="inst-material-capa">.*?</figure>', bloco, re.S)
        ficha = re.search(r'<p class="inst-material-ficha">.*?</p>', bloco, re.S)
        assert capa and ficha and 'id="inst-material-email"' in bloco, f"{p['slug']}: a caixa do material mudou de formato"
        # O título fala do que a pessoa recebe ("o guia", "o cartaz", "a lista"), não do formato do arquivo: o nome
        # sai do botão de baixar da própria caixa ("Baixar o guia em PDF").
        nome = re.search(r">Baixar (.+?) em PDF<", bloco)
        objeto = nome.group(1) if nome else "o material"
        cab = (f'<div class="inst-material-cab">{capa.group(0)}<div><h2 class="inst-material-titulo" id="receber">Receba {esc(objeto)} no seu e-mail, grátis</h2>'
               f'{ficha.group(0)}</div></div><p class="inst-material-como">O botão de baixar aparece aqui na hora. Serve para ler no celular ou imprimir.</p>')
        bloco = bloco.replace(capa.group(0), "", 1).replace(ficha.group(0), "", 1)
        bloco = bloco.replace('<div class="inst-material-miolo">', '<div class="inst-material-miolo">' + cab, 1)
        bloco = bloco.replace('class="inst-material"', 'class="inst-material inst-material-topo"', 1)
        bloco = bloco.replace("inst-material-email", "inst-material-email-topo")
        return "\n        " + bloco
    return ""


def hreflang(p: dict) -> str:
    """As tags de idioma da página que tem tradução (TRADUCOES), com x-default no português."""
    outras = TRADUCOES.get(p["slug"])
    if not outras:
        return ""
    url = url_de(p["slug"])
    linhas = [f'  <link rel="alternate" hreflang="pt-BR" href="{url}">']
    linhas += [f'  <link rel="alternate" hreflang="{lingua}" href="{ORIGEM}{caminho}">' for lingua, caminho in outras.items()]
    linhas.append(f'  <link rel="alternate" hreflang="x-default" href="{url}">')
    return "\n" + "\n".join(linhas)


def imagem_og(p: dict) -> str:
    """A página pode ter a própria imagem de compartilhamento (1200x630), em imagem_og (caminho a partir da raiz do site)."""
    return f"{ORIGEM}{p['imagem_og']}" if p.get("imagem_og") else IMAGEM_OG


def atualizado_em(p: dict) -> date:
    return date.fromisoformat(p["atualizado"]) if p.get("atualizado") else ATUALIZADO


def gerar(p: dict, paginas: dict, partes: dict) -> str:
    slug, url = p["slug"], url_de(p["slug"])
    ga4 = partes["ga4"].replace("gtag('config', 'G-", "gtag('set', { content_group: 'institucional' });\n    gtag('config', 'G-", 1)
    assert "content_group: 'institucional'" in ga4, "não achei o gtag('config') da home para inserir o content_group"
    trilha_html = "".join(
        f'<li><a href="{esc(u.replace(ORIGEM, "") or "/")}">{esc(n)}</a></li>' if i < len(trilha(p)) - 1
        else f'<li aria-current="page">{esc(n)}</li>' for i, (n, u) in enumerate(trilha(p)))
    indice = "\n          ".join(f'<li><a href="#{esc(s["id"])}">{esc(s["h2"])}</a></li>' for s in p["secoes"])
    blocos = [
        f'      <section class="inst-secao" id="{esc(s["id"])}" aria-labelledby="{esc(s["id"])}-titulo">\n'
        f'        <h2 id="{esc(s["id"])}-titulo">{esc(s["h2"])}</h2>\n'
        f'        {tratar_html(s["html"], s["h2"])}\n      </section>' for s in p["secoes"]]
    # Convite para apoiar (CONVITE_APOIO): o bloco entra depois da seção "baixar" (a do PDF) ou, sem ela, da primeira.
    convite = slug in CONVITE_APOIO
    if convite:
        ids = [s["id"] for s in p["secoes"]]
        blocos.insert((ids.index("baixar") if "baixar" in ids else 0) + 1, apoio_bloco(slug))
    secoes = "\n\n".join(blocos)
    linha_apoio = apoio_linha(slug) if convite else ""
    apoio_css, apoio_js = ("\n" + APOIO_CSS, "\n" + APOIO_JS) if convite else ("", "")
    tem_video = any('class="inst-video"' in s["html"] for s in p["secoes"])
    video_css, video_js = ("\n" + VIDEO_CSS, "\n" + VIDEO_JS) if tem_video else ("", "")
    evento_js = "\n" + EVENTO_JS if convite or any("data-evento=" in s["html"] for s in p["secoes"]) else ""
    tem_material = any('class="inst-material"' in s["html"] for s in p["secoes"])
    material_css, material_js = ("\n" + MATERIAL_CSS, "\n" + MATERIAL_JS) if tem_material else ("", "")
    familia_html, familia_css, familia_js = familia(p)
    if familia_html:  # só a página do kit manda a lista montada junto com o pedido
        com_lista = material_js.replace("origem: 'materia',", "origem: 'materia', lista: String(d.get('lista') || ''),", 1)
        assert com_lista != material_js, "o script da caixa mudou: a lista da família não seria enviada"
        material_js = com_lista
    material_css, material_js = material_css + familia_css, material_js + familia_js
    if any('class="inst-bazar"' in s["html"] for s in p["secoes"]):
        material_css, material_js = material_css + "\n" + BAZAR_CSS, material_js + "\n" + BAZAR_JS
    perguntas = ""
    if p.get("perguntas"):
        itens = "\n        ".join(f"<details><summary>{esc(q['pergunta'])}</summary><p>{resposta_html(q)}</p></details>" for q in p["perguntas"])
        perguntas = f"""
      <section class="inst-secao inst-perguntas" id="perguntas" aria-labelledby="perguntas-titulo">
        <h2 id="perguntas-titulo">Perguntas frequentes</h2>
        {itens}
      </section>"""
    fontes = "\n          ".join(f'<li><a href="{esc(f["url"])}" target="_blank" rel="noopener">{esc(f["rotulo"])}</a></li>' for f in p["fontes"])
    # Página sem fontes oficiais (o bazar) não leva a caixa vazia.
    caixa_fontes = f"""
      <aside class="inst-fontes" aria-labelledby="inst-fontes-titulo">
        <h2 id="inst-fontes-titulo">Fontes oficiais</h2>
        <ul>
          {fontes}
        </ul>
      </aside>""" if p["fontes"] else ""
    titulo = p["titulo_seo"]
    # Rascunho (campo "noindex"): fora dos buscadores e sem o chat de contato (em emergência, 199 e 193).
    noindex = bool(p.get("noindex"))
    robots = "noindex, nofollow" if noindex else "index, follow, max-image-preview:large"
    chat = "" if noindex else chat_widget.tags()
    emergencia = bool(p.get("barra_emergencia"))
    emergencia_css = "\n" + EMERGENCIA_CSS if emergencia else ""
    barra_emergencia = "\n" + EMERGENCIA_BARRA if emergencia else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
  <link rel="icon" type="image/png" href="/assets/favicon.png">
  <title>{esc(titulo)}</title>
  <meta name="description" content="{esc(p['descricao_seo'])}">
  <link rel="canonical" href="{url}">{hreflang(p)}
  <meta name="robots" content="{robots}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Cruz Vermelha Brasileira Rio de Janeiro">
  <meta property="og:title" content="{esc(titulo)}">
  <meta property="og:description" content="{esc(p['descricao_seo'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{imagem_og(p)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(titulo)}">
  <meta name="twitter:description" content="{esc(p['descricao_seo'])}">
  <meta name="twitter:image" content="{imagem_og(p)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" as="style" onload="this.onload=null;this.rel='stylesheet'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap"></noscript>
  <!-- Estilos copiados da home (site/index.html): mesmo padrão visual da filial. -->
{partes["estilo"]}
{CSS}{video_css}{material_css}{apoio_css}{emergencia_css}
{ga4}
{partes["pixel"]}
{json_ld(p, paginas)}
</head>
<body>
{cabecalho(partes, slug)}

  <main id="conteudo" class="inst-pagina" data-pagina="{esc(slug)}">
    <section class="inst-topo" aria-labelledby="inst-titulo">
      <div class="wrap">
        <nav class="inst-trilha" aria-label="Você está em"><ol>{trilha_html}</ol></nav>
        <p class="eyebrow">{esc(p['eyebrow'])}</p>
        <h1 id="inst-titulo">{esc(p['h1'])}</h1>
        <p class="lead">{esc(p['lead'])}</p>{familia_html}{material_do_alto(p)}
        <ul class="inst-indice" aria-label="Nesta página">
          {indice}
        </ul>{linha_apoio}
      </div>
    </section>

    <div class="inst-corpo">
      <div class="wrap">
{secoes}
{perguntas}
{caixa_fontes}
      <p class="inst-atualizado">Atualizado em {atualizado_em(p):%d/%m/%Y}.</p>
      </div>
    </div>

{ACAO}

{relacionadas(p, paginas)}
  </main>

{partes["footer"]}

{partes["menu_js"]}
{chat}{video_js}{evento_js}{material_js}{apoio_js}{barra_emergencia}
</body>
</html>
"""


def main() -> int:
    paginas = carregar()
    partes = partes_da_home(HOME.read_text(encoding="utf-8"))
    so = set(sys.argv[1:]) or set(ORDEM)
    for slug in ORDEM:
        if slug not in so:
            continue
        html = cbfi.resolver(icones.converter(gerar(paginas[slug], paginas, partes)))
        pasta = RAIZ / "site" / slug
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / "index.html").write_text(html, encoding="utf-8")
        print(f"gravado site/{slug}/index.html ({len(html.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
