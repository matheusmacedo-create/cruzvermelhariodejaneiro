/* Convite da newsletter em janela (pop-up) do site da Cruz Vermelha Brasileira Rio de Janeiro, sem dependências.

   Feito à mão, como site/chat/chat.js. Toda página em português que tem o chat carrega este arquivo junto
   (scripts/chat_widget.py, tags()), com o hash do conteúdo na URL. Dois usos:

   1. Convite automático aos visitantes (02/12/2026). Abre UMA vez por pessoa, e só quando:
      - a pessoa respondeu ao aviso de cookies (com o aviso na tela, espera; sem resposta, não abre);
      - já passou 8 segundos na página e leu metade dela, ou ficou 25 segundos;
      - nada está aberto por cima (chat, menu, painel de cookies, outra janela) e ela não está digitando;
      - a página não é de matrícula, checkout, doação, cadastro, políticas, outra língua nem tem caixa própria de
        e-mail (os guias com material já pedem o e-mail, e a caixa deles também inscreve na newsletter).
      Visto ou fechado, só volta 30 dias depois; inscrito, nunca mais (armazenamento local "cvrj_newsletter",
      listado na política de cookies). Origem gravada no Palácio: "popup".
   2. Convite depois do cadastro de voluntário (site/voluntariado/cadastro/cadastro.js): a página chama
      window.cvrjNewsletter.abrir({ origem: 'voluntariado', nome, email }) com o e-mail da ficha já preenchido, ou
      window.cvrjNewsletter.inscrever(...) quando a pessoa marcou a caixa da newsletter no próprio formulário.

   O pedido vai para a rota de inscrição do Palácio Virtual (api/newsletter/inscrever), a mesma da home e dos guias.
   WhatsApp sempre junto do e-mail (02/12/2026, pedido do Matheus: "sempre colete o WhatsApp também", porque e-mail
   rende pouco com o público da filial): os dois campos são obrigatórios, cada um com a sua autorização. Os textos são,
   letra por letra, o TEXTO_DO_CONSENTIMENTO e o TEXTO_DO_CONSENTIMENTO_WHATSAPP de lib/newsletter/inscricao.ts, lá: é
   o que o Palácio grava como prova do consentimento. Mudou lá, muda aqui. O número é conferido aqui com a mesma regra
   da rota (normalizarWhatsapp): celular com DDD; fixo não recebe WhatsApp.

   Medição (só existe com o bloco de medição da página): inscrição aceita manda material_pedido (origem, tipo =
   newsletter) e whatsapp_deixado, como as outras caixas; a do convite automático manda também a conversão "Cadastro no site" do Google
   Ads. A do cadastro de voluntário não manda a conversão: a ficha já conta como sign_up, e a mesma pessoa contaria duas
   vezes. Abrir e fechar a janela manda newsletter_convite (acao = aberto ou fechado), sem dado pessoal.
   Documentação: docs/rastreamento.md e docs/voluntariado.md ("Newsletter no cadastro e convite do site"). */
(function () {
  'use strict';
  if (window.cvrjNewsletter) return;

  var ROTA = 'https://redacao.cruzvermelhariodejaneiro.org/api/newsletter/inscrever';
  var ACEITE = 'Autorizo a Cruz Vermelha Brasileira — Filial Rio de Janeiro a enviar para o meu e-mail notícias, campanhas e informações sobre cursos. Sei que posso sair da lista a qualquer momento pelo link presente em todas as mensagens.';
  var ACEITE_WHATSAPP = 'Autorizo a Cruz Vermelha Brasileira — Filial Rio de Janeiro a enviar mensagens para este número pelo WhatsApp, com avisos de cursos, campanhas e orientações. Sei que posso pedir para parar a qualquer momento, respondendo à mensagem.';
  var CHAVE = 'cvrj_newsletter';
  var DIAS_ENTRE_CONVITES = 30;
  var ESPERA_MINIMA_MS = 8000;
  var ESPERA_MAXIMA_MS = 25000;
  // Páginas sem convite automático: onde a pessoa veio fazer outra coisa (matrícula, pagamento, doação, cadastro,
  // conferências), as políticas, a página de links da bio e as outras línguas (a newsletter é em português).
  var SEM_CONVITE = /^\/(matricula-cursos-presenciais|escola-presencial|doe|doar|doacao|doacao-indisponivel|voluntariado\/cadastro|conferir|verificar|bio|link|links|privacidade|cookies|termos|reembolso|gestao|financeiro|pedido-de-documentos|bazar|en|es)(\/|\.html|$)/;
  var ERRO_DE_REDE = 'Não foi possível concluir agora. Confira a sua conexão e tente de novo.';

  // ---------------------------------------------------------------- estado guardado no aparelho
  function lerEstado() {
    try {
      var s = JSON.parse(window.localStorage.getItem(CHAVE) || 'null');
      return s && typeof s === 'object' ? s : null;
    } catch (e) { return null; }
  }
  function gravarEstado(e) {
    try { window.localStorage.setItem(CHAVE, JSON.stringify({ e: e, t: Date.now() })); } catch (x) { /* armazenamento bloqueado */ }
  }
  function jaInscrito() { var s = lerEstado(); return !!(s && s.e === 'inscrito'); }

  // As outras caixas do site (o "Receba novidades" da home e a dos guias) também inscrevem: com o recado de sucesso
  // na tela, a pessoa já está na lista e o convite não aparece mais para ela.
  function recadoDeSucesso(el) { return !!(el && !el.hasAttribute('data-erro') && el.textContent.trim()); }
  function observarOutrasCaixas() {
    var recados = [].slice.call(document.querySelectorAll('#newsletter-recado, .inst-material-recado'));
    recados.forEach(function (r) {
      if (recadoDeSucesso(r)) { gravarEstado('inscrito'); return; }
      if (!window.MutationObserver) return;
      new MutationObserver(function () { if (recadoDeSucesso(r)) gravarEstado('inscrito'); })
        .observe(r, { childList: true, characterData: true, subtree: true, attributes: true });
    });
  }

  // ---------------------------------------------------------------- envio
  // Origem da visita (30/11/2026): só com "sim" para estatística no aviso de cookies; cópia, texto por texto, de
  // FUNCAO_ORIGEM_DA_VISITA (Redação, lib/newsletter/origem-da-visita.ts). Mudou lá, muda aqui, em site/index.html e
  // em scripts/gerar_institucional.py.
  function origemDaVisita(){
          var m=window.cvrjMedicao,c=null;if(!m||typeof m.ler!=='function')return{};
          try{c=m.ler()}catch(e){c=null}
          if(!c||!c.estatistica)return{medicao:false};
          var q=null,s={};try{q=new URLSearchParams(location.search)}catch(e){q=null}
          try{s=JSON.parse(sessionStorage.getItem('mcp_origem')||'{}')||{}}catch(e){s={}}
          function v(k){var x=(q&&q.get(k))||(typeof s[k]==='string'?s[k]:'');return String(x||'').slice(0,160)}
          return{medicao:true,visita:{utm_source:v('utm_source'),utm_medium:v('utm_medium'),utm_campaign:v('utm_campaign'),utm_content:v('utm_content'),clique:(v('gclid')||v('gbraid')||v('wbraid'))?'google':(v('fbclid')?'meta':'')}}
        }

  /** Celular brasileiro com DDD, como a rota confere (normalizarWhatsapp, no Palácio): 55 + DDD + 9 dígitos, ou null. */
  function whatsappValido(bruto) {
    var n = String(bruto || '').replace(/\D/g, '');
    if ((n.length === 12 || n.length === 13) && n.indexOf('55') === 0) n = n.slice(2);
    if ((n.length === 11 || n.length === 12) && n.charAt(0) === '0') n = n.slice(1);
    if (n.length === 10 && /^[1-9][1-9][6-9]/.test(n)) n = n.slice(0, 2) + '9' + n.slice(2);
    return /^[1-9][1-9]9\d{8}$/.test(n) ? '55' + n : null;
  }

  function ga(evento, dados) { try { if (typeof window.gtag === 'function') window.gtag('event', evento, dados || {}); } catch (e) { /* GA4 ausente */ } }

  function medirInscricao(origem, comWhatsapp) {
    ga('material_pedido', { origem: origem, tipo: 'newsletter' });
    if (comWhatsapp) ga('whatsapp_deixado', { origem: origem });
    if (origem !== 'popup') return;
    // Conversão do Google Ads direto pela tag, a mesma dos guias ("Cadastro no site (e-mail e WhatsApp)", principal).
    try {
      if (typeof window.gtag === 'function') {
        window.gtag('config', 'AW-18530820790', { send_page_view: false });
        window.gtag('event', 'conversion', { send_to: 'AW-18530820790/iEQbCL-JhMIdELbFl4RF' });
      }
    } catch (e) { /* segue */ }
  }

  /** Manda o pedido ao Palácio. Devolve sempre uma promessa com { ok, recado } ou { ok: false, erro }. */
  function inscrever(d) {
    d = d || {};
    if (!window.fetch) return Promise.resolve({ ok: false, erro: ERRO_DE_REDE });
    var o = origemDaVisita();
    return window.fetch(ROTA, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ nome: String(d.nome || ''), email: String(d.email || ''), site: String(d.site || ''),
        consentimento: d.consentimento === true, origem: d.origem === 'voluntariado' ? 'voluntariado' : 'popup',
        whatsapp: String(d.whatsapp || ''), consentimento_whatsapp: d.consentimentoWhatsapp === true,
        medicao: o.medicao, visita: o.visita })
    })
      .then(function (x) { return x.json().catch(function () { return {}; }); })
      .then(function (r) {
        r = r && typeof r === 'object' ? r : {};
        if (r.ok) { gravarEstado('inscrito'); medirInscricao(d.origem === 'voluntariado' ? 'voluntariado' : 'popup', !!String(d.whatsapp || '').replace(/\D/g, '')); return r; }
        return { ok: false, erro: r.erro || 'Não foi possível concluir agora. Tente de novo.' };
      })
      .catch(function () { return { ok: false, erro: ERRO_DE_REDE }; });
  }

  // ---------------------------------------------------------------- a janela
  var CSS = [
    'html.cvn-aberto{overflow:hidden}',
    '.cvn{box-sizing:border-box;width:min(460px,calc(100vw - 24px));max-height:calc(100vh - 24px);max-height:calc(100dvh - 24px);margin:auto;padding:26px 24px 24px;border:0;border-radius:18px;background:#fff;color:#1f2933;font-family:inherit;font-size:17px;line-height:1.5;box-shadow:0 24px 60px rgba(17,17,17,.35);overflow:auto;overscroll-behavior:contain}',
    '.cvn *{box-sizing:border-box}',
    '.cvn::backdrop{background:rgba(17,17,17,.62)}',
    '.cvn-fechar{position:absolute;top:8px;right:8px;width:48px;height:48px;border:0;border-radius:50%;background:transparent;color:#1f2933;font:inherit;font-size:30px;line-height:1;cursor:pointer;display:grid;place-items:center}',
    '.cvn-fechar:hover,.cvn-fechar:focus-visible{background:#f2f4f7}',
    '.cvn-olho{margin:0 0 6px;padding-right:44px;color:#cc0000;font-size:13px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}',
    '.cvn h2{margin:0 0 10px;padding-right:36px;color:#111;font-size:24px;line-height:1.2;letter-spacing:-.02em;outline:none}',
    '.cvn-texto{margin:0 0 18px;color:#3d4752}',
    '.cvn form{display:grid;gap:14px;margin:0}',
    '.cvn label.cvn-campo{display:grid;gap:6px;font-weight:700;color:#111;font-size:16px}',
    '.cvn label.cvn-campo small{font-weight:500;color:#5f6b7a}',
    '.cvn input[type=text],.cvn input[type=email],.cvn input[type=tel]{width:100%;min-height:50px;padding:12px 14px;border:1.5px solid #8a94a6;border-radius:12px;background:#fff;color:#111;font:inherit;font-size:17px}',
    '.cvn input[type=text]:focus,.cvn input[type=email]:focus,.cvn input[type=tel]:focus{outline:3px solid rgba(204,0,0,.25);outline-offset:1px;border-color:#cc0000}',
    '.cvn-aceite{display:flex;gap:12px;align-items:flex-start;padding:12px 14px;border:1.5px solid #d5dae1;border-radius:12px;font-size:15px;line-height:1.45;color:#3d4752;cursor:pointer}',
    '.cvn-aceite:has(:checked){border-color:#cc0000;background:#fff7f7}',
    '.cvn-aceite input{flex:0 0 auto;width:24px;height:24px;margin:1px 0 0;accent-color:#cc0000;cursor:pointer}',
    '.cvn-botao{min-height:52px;padding:12px 20px;border:0;border-radius:999px;background:#cc0000;color:#fff;font:inherit;font-size:18px;font-weight:800;cursor:pointer}',
    '.cvn-botao:hover{background:#a30000}',
    '.cvn-botao[disabled]{opacity:.7;cursor:progress}',
    '.cvn-depois{min-height:48px;padding:10px 16px;border:0;border-radius:999px;background:transparent;color:#3d4752;font:inherit;font-size:16px;font-weight:700;text-decoration:underline;cursor:pointer}',
    '.cvn-depois:hover,.cvn-depois:focus-visible{background:#f2f4f7}',
    '.cvn-recado{margin:0;min-height:1em;font-size:16px;color:#a30000}',
    '.cvn-recado:empty{display:none}',
    '.cvn-armadilha{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}',
    '.cvn-pronto p{margin:0 0 18px;color:#3d4752}',
    '.cvn-pronto .cvn-botao{width:100%}',
    '.cvn [hidden]{display:none!important}',
    '@media (max-width:420px){.cvn{padding:22px 18px 18px;font-size:16px}.cvn h2{font-size:22px}}'
  ].join('');

  function estilos() {
    if (document.getElementById('cvn-css')) return;
    var s = document.createElement('style');
    s.id = 'cvn-css';
    s.textContent = CSS;
    document.head.appendChild(s);
  }

  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  var TEXTOS = {
    popup: {
      olho: 'Fique por dentro',
      titulo: 'Receba as novidades da Cruz Vermelha Brasileira Rio de Janeiro',
      texto: 'Ações humanitárias, campanhas, cursos e voluntariado da filial, no seu WhatsApp e no seu e-mail. Para parar, é só responder à mensagem no WhatsApp ou usar o link no fim de cada e-mail.'
    },
    voluntariado: {
      olho: 'Mais uma coisa',
      titulo: 'Quer receber as novidades da filial no WhatsApp e no e-mail?',
      texto: 'Enquanto a coordenação não chama você, acompanhe as ações, as campanhas e o voluntariado da Cruz Vermelha Brasileira Rio de Janeiro. Para parar, é só responder à mensagem no WhatsApp ou usar o link no fim de cada e-mail.'
    }
  };

  var janela = null;

  /** Abre a janela. opcoes: { origem: 'popup' | 'voluntariado', nome, email, whatsapp, aoInscrever }. Devolve false quando não dá para abrir. */
  function abrir(opcoes) {
    opcoes = opcoes || {};
    var origem = opcoes.origem === 'voluntariado' ? 'voluntariado' : 'popup';
    if (janela || !window.HTMLDialogElement || !window.fetch) return false;
    estilos();
    var t = TEXTOS[origem];
    var d = document.createElement('dialog');
    d.className = 'cvn';
    d.setAttribute('aria-labelledby', 'cvn-titulo');
    d.setAttribute('aria-describedby', 'cvn-texto');
    d.innerHTML =
      '<button type="button" class="cvn-fechar" aria-label="Fechar">&times;</button>' +
      '<p class="cvn-olho">' + esc(t.olho) + '</p>' +
      '<h2 id="cvn-titulo" tabindex="-1">' + esc(t.titulo) + '</h2>' +
      '<div class="cvn-pedido">' +
        '<p class="cvn-texto" id="cvn-texto">' + esc(t.texto) + '</p>' +
        '<form novalidate>' +
          '<label class="cvn-armadilha" aria-hidden="true">Não preencha este campo <input type="text" name="site" tabindex="-1" autocomplete="off"></label>' +
          '<label class="cvn-campo"' + (origem === 'voluntariado' ? ' hidden' : '') + '><span>Seu nome <small>(opcional)</small></span>' +
            '<input type="text" name="nome" autocomplete="name" maxlength="80"></label>' +
          '<label class="cvn-campo"><span>Seu WhatsApp, com DDD</span>' +
            '<input type="tel" name="whatsapp" autocomplete="tel-national" inputmode="tel" maxlength="20" placeholder="(21) 99999-9999" required></label>' +
          '<label class="cvn-campo"><span>Seu e-mail</span>' +
            '<input type="email" name="email" autocomplete="email" inputmode="email" maxlength="254" required></label>' +
          '<label class="cvn-aceite"><input type="checkbox" name="consentimento_whatsapp" value="1" required><span>' + esc(ACEITE_WHATSAPP) + '</span></label>' +
          '<label class="cvn-aceite"><input type="checkbox" name="consentimento" value="1" required><span>' + esc(ACEITE) + '</span></label>' +
          '<p class="cvn-recado" role="status" aria-live="polite"></p>' +
          '<button type="submit" class="cvn-botao">Quero receber</button>' +
          '<button type="button" class="cvn-depois">Agora não</button>' +
        '</form>' +
      '</div>' +
      '<div class="cvn-pronto" hidden role="status" aria-live="polite"><p></p><button type="button" class="cvn-botao">Fechar</button></div>';
    document.body.appendChild(d);
    janela = d;

    var form = d.querySelector('form');
    var recado = d.querySelector('.cvn-recado');
    var botao = d.querySelector('.cvn-botao');
    var pedido = d.querySelector('.cvn-pedido');
    var pronto = d.querySelector('.cvn-pronto');
    var inscrita = false;
    form.elements.nome.value = String(opcoes.nome || '').slice(0, 80);
    form.elements.email.value = String(opcoes.email || '').slice(0, 254);
    form.elements.whatsapp.value = String(opcoes.whatsapp || '').slice(0, 20);

    function fechar() { if (d.open) d.close(); }
    d.addEventListener('close', function () {
      document.documentElement.classList.remove('cvn-aberto');
      if (!inscrita) ga('newsletter_convite', { origem: origem, acao: 'fechado' });
      d.remove();
      janela = null;
    });
    // Toque fora da caixa (no fundo escuro) fecha, como o Esc.
    d.addEventListener('click', function (ev) { if (ev.target === d) fechar(); });
    d.querySelector('.cvn-fechar').addEventListener('click', fechar);
    d.querySelector('.cvn-depois').addEventListener('click', fechar);
    pronto.querySelector('button').addEventListener('click', fechar);

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      recado.textContent = '';
      var email = form.elements.email.value.trim();
      if (!whatsappValido(form.elements.whatsapp.value)) {
        recado.textContent = 'Confira o WhatsApp: precisa ser um celular com DDD, por exemplo (21) 99999-9999.';
        form.elements.whatsapp.focus();
        return;
      }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
        recado.textContent = 'Confira o endereço de e-mail digitado.';
        form.elements.email.focus();
        return;
      }
      if (!form.elements.consentimento_whatsapp.checked || !form.elements.consentimento.checked) {
        recado.textContent = 'Para receber, marque as duas autorizações acima do botão: a do WhatsApp e a do e-mail.';
        (form.elements.consentimento_whatsapp.checked ? form.elements.consentimento : form.elements.consentimento_whatsapp).focus();
        return;
      }
      var rotulo = botao.textContent;
      botao.disabled = true;
      botao.textContent = 'Enviando…';
      inscrever({ nome: form.elements.nome.value, email: email, site: form.elements.site.value, consentimento: true, origem: origem,
        whatsapp: form.elements.whatsapp.value, consentimentoWhatsapp: true })
        .then(function (r) {
          botao.disabled = false;
          botao.textContent = rotulo;
          if (!r.ok) { recado.textContent = r.erro; return; }
          inscrita = true;
          pedido.hidden = true;
          pronto.querySelector('p').textContent = 'Inscrição feita! Você passa a receber as novidades da Cruz Vermelha Brasileira Rio de Janeiro no seu WhatsApp e no seu e-mail.';
          pronto.hidden = false;
          pronto.querySelector('button').focus();
          if (typeof opcoes.aoInscrever === 'function') { try { opcoes.aoInscrever(r); } catch (e) { /* segue */ } }
        });
    });

    document.documentElement.classList.add('cvn-aberto');
    d.showModal();
    // O foco vai para o título, e não para o campo: no celular, o teclado não sobe sem a pessoa pedir.
    try { d.querySelector('h2').focus(); } catch (e) { /* segue */ }
    ga('newsletter_convite', { origem: origem, acao: 'aberto' });
    return true;
  }

  window.cvrjNewsletter = { abrir: abrir, inscrever: inscrever, jaInscrito: jaInscrito, whatsappValido: whatsappValido,
    aceite: ACEITE, aceiteWhatsapp: ACEITE_WHATSAPP };

  // ---------------------------------------------------------------- convite automático
  function visivel(el) {
    if (!el || !el.getBoundingClientRect) return false;
    var r = el.getBoundingClientRect();
    return r.bottom > 0 && r.top < (window.innerHeight || document.documentElement.clientHeight);
  }
  function elegivel() {
    if (SEM_CONVITE.test(location.pathname)) return false;
    if (!/^pt/i.test(document.documentElement.getAttribute('lang') || 'pt')) return false;
    if (document.querySelector('.inst-material, [data-sem-convite]')) return false;
    if (!window.HTMLDialogElement || !window.fetch) return false;
    var s = lerEstado();
    if (s && (s.e === 'inscrito' || Date.now() - (Number(s.t) || 0) < DIAS_ENTRE_CONVITES * 864e5)) return false;
    return true;
  }
  function respondeuAosCookies() {
    try { return !!(window.cvrjConsentimento && window.cvrjConsentimento.ler()); } catch (e) { return false; }
  }
  function livreAgora() {
    if (janela || document.querySelector('dialog[open]')) return false;
    if (document.querySelector('.cvrj-ck, .cvrj-ck-fundo')) return false;
    if (!respondeuAosCookies()) return false;
    var chat = document.getElementById('cv-chat-painel');
    if (chat && !chat.hidden) return false;
    if (document.querySelector('.main-header.nav-open')) return false;
    var foco = document.activeElement;
    if (foco && /^(INPUT|TEXTAREA|SELECT)$/.test(foco.tagName)) return false;
    if (visivel(document.getElementById('newsletter-form'))) return false;
    if (document.visibilityState === 'hidden') return false;
    return true;
  }

  function iniciar() {
    observarOutrasCaixas();
    if (!elegivel()) return;
    var inicio = Date.now(), leuMetade = false;
    function metade() {
      var h = document.documentElement, max = h.scrollHeight - (window.innerHeight || h.clientHeight);
      return max <= 0 || (window.pageYOffset || h.scrollTop) / max >= 0.5;
    }
    window.addEventListener('scroll', function () { if (!leuMetade && metade()) leuMetade = true; }, { passive: true });
    var relogio = setInterval(function () {
      var passou = Date.now() - inicio;
      if (passou > 15 * 60000 || !elegivel()) { clearInterval(relogio); return; }
      if (!leuMetade && metade()) leuMetade = true;
      if (passou < ESPERA_MINIMA_MS || !(leuMetade || passou >= ESPERA_MAXIMA_MS)) return;
      if (!livreAgora()) return;
      clearInterval(relogio);
      gravarEstado('visto');
      abrir({ origem: 'popup' });
    }, 1000);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
