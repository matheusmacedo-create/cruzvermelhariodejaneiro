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
   rende pouco com o público da filial): os dois campos são obrigatórios. Na janela, UMA caixa de aceite vale para os
   dois canais (pedido do Matheus no mesmo dia: "apenas uma caixa de aceite"): o texto é, letra por letra, o
   TEXTO_DO_CONSENTIMENTO_UNICO de lib/newsletter/inscricao.ts, lá, e o pedido leva aceite = "unico", para o Palácio
   gravar esse texto como prova nos dois canais. O Palácio tem de estar publicado com esse campo ANTES deste arquivo:
   sem ele, gravaria os dois textos antigos, que a pessoa não leu. O cadastro de voluntário continua com as duas caixas
   dele (TEXTO_DO_CONSENTIMENTO e TEXTO_DO_CONSENTIMENTO_WHATSAPP, as constantes ACEITE e ACEITE_WHATSAPP daqui) e
   chama inscrever() sem o aceite único. Mudou um texto lá, muda aqui. O número é conferido aqui com a mesma regra da
   rota (normalizarWhatsapp): celular com DDD; fixo não recebe WhatsApp.

   Aparência (02/12/2026, segunda versão): faixa vermelha com o título, os assuntos em etiquetas, campos com ícone que
   ganham um visto verde quando o valor serve, o WhatsApp formatado enquanto a pessoa digita, entrada suave e o visto
   desenhado no fim. Quem pede menos movimento no aparelho (prefers-reduced-motion) não vê animação nenhuma.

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
  var ACEITE_UNICO = 'Autorizo a Cruz Vermelha Brasileira — Filial Rio de Janeiro a me enviar notícias, campanhas, orientações e avisos de cursos pelo WhatsApp, no número informado, e por e-mail. Sei que posso parar a qualquer momento: respondendo à mensagem no WhatsApp ou pelo link presente em todos os e-mails.';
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
        aceite: d.aceiteUnico === true ? 'unico' : undefined,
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
    '.cvn{box-sizing:border-box;width:min(460px,calc(100vw - 24px));max-height:calc(100vh - 24px);max-height:calc(100dvh - 24px);margin:auto;padding:0;border:0;border-radius:22px;background:#fff;color:#1f2933;font-family:inherit;font-size:17px;line-height:1.5;box-shadow:0 28px 70px rgba(17,17,17,.4);overflow:auto;overscroll-behavior:contain}',
    '.cvn *{box-sizing:border-box}',
    '.cvn::backdrop{background:rgba(17,17,17,.62)}',
    '.cvn[open]{animation:cvn-entra .34s cubic-bezier(.2,.9,.3,1.15) both}',
    '.cvn[open]::backdrop{animation:cvn-fundo .3s ease both}',
    '@keyframes cvn-entra{from{opacity:0;transform:translateY(26px) scale(.96)}to{opacity:1;transform:none}}',
    '@keyframes cvn-fundo{from{opacity:0}to{opacity:1}}',
    '@keyframes cvn-sobe{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}',
    '@keyframes cvn-treme{20%,60%{transform:translateX(-5px)}40%,80%{transform:translateX(5px)}}',
    '@keyframes cvn-gira{to{transform:rotate(360deg)}}',
    '@keyframes cvn-risca{to{stroke-dashoffset:0}}',
    '@keyframes cvn-pulsa{0%{transform:scale(.6);opacity:0}60%{transform:scale(1.08);opacity:1}100%{transform:scale(1)}}',
    // A faixa de cima: vermelho da casa, com dois círculos claros de enfeite.
    '.cvn-capa{position:relative;padding:22px 64px 22px 24px;background:linear-gradient(135deg,#d90f0f 0%,#b00000 100%);color:#fff;overflow:hidden}',
    '.cvn-capa::before,.cvn-capa::after{content:"";position:absolute;border-radius:50%;background:rgba(255,255,255,.1);pointer-events:none}',
    '.cvn-capa::before{width:170px;height:170px;right:-56px;top:-70px}',
    '.cvn-capa::after{width:110px;height:110px;right:54px;bottom:-78px;background:rgba(255,255,255,.07)}',
    '.cvn-olho{position:relative;display:inline-flex;align-items:center;gap:8px;margin:0 0 10px;padding:5px 12px 5px 8px;border-radius:999px;background:rgba(255,255,255,.18);color:#fff;font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}',
    '.cvn-olho svg{width:18px;height:18px;flex:none}',
    '.cvn h2{position:relative;margin:0;color:#fff;font-size:24px;line-height:1.2;letter-spacing:-.02em;outline:none;text-wrap:balance}',
    '.cvn-fechar{position:absolute;z-index:1;top:10px;right:10px;width:48px;height:48px;border:0;border-radius:50%;background:rgba(255,255,255,.16);color:#fff;cursor:pointer;display:grid;place-items:center;transition:background .15s,transform .15s}',
    '.cvn-fechar svg{width:20px;height:20px}',
    '.cvn-fechar:hover,.cvn-fechar:focus-visible{background:rgba(255,255,255,.32);transform:rotate(90deg)}',
    '.cvn-fechar:focus-visible{outline:3px solid #fff;outline-offset:2px}',
    '.cvn-corpo{padding:18px 24px 14px}',
    '.cvn-texto{margin:0 0 12px;color:#3d4752}',
    '.cvn-assuntos{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px;padding:0;list-style:none}',
    '.cvn-assuntos li{padding:4px 12px;border-radius:999px;background:#fdeeee;color:#8f0000;font-size:14px;font-weight:700;line-height:1.3}',
    '.cvn form{display:grid;gap:14px;margin:0}',
    '.cvn[open] .cvn-pedido>*,.cvn[open] form>*{animation:cvn-sobe .4s ease both}',
    '.cvn[open] form>:nth-child(2){animation-delay:.05s}.cvn[open] form>:nth-child(3){animation-delay:.1s}.cvn[open] form>:nth-child(4){animation-delay:.15s}.cvn[open] form>:nth-child(5){animation-delay:.2s}.cvn[open] form>:nth-child(n+6){animation-delay:.25s}',
    '.cvn label.cvn-campo{display:grid;gap:6px;font-weight:700;color:#111;font-size:16px}',
    '.cvn label.cvn-campo small{font-weight:500;color:#5f6b7a}',
    '.cvn-caixa{position:relative;display:block}',
    '.cvn-caixa>svg{position:absolute;left:14px;top:50%;width:22px;height:22px;margin-top:-11px;color:#5f6b7a;pointer-events:none;transition:color .15s}',
    '.cvn-caixa:focus-within>svg{color:#cc0000}',
    '.cvn-caixa::after{content:"";position:absolute;right:12px;top:50%;width:24px;height:24px;margin-top:-12px;border-radius:50%;background:#15803d url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\'%3E%3Cpath d=\'M6.5 12.5l3.6 3.6 7.4-8\' fill=\'none\' stroke=\'%23fff\' stroke-width=\'2.6\' stroke-linecap=\'round\' stroke-linejoin=\'round\'/%3E%3C/svg%3E") center/contain no-repeat;opacity:0;transform:scale(.4);transition:opacity .2s,transform .25s cubic-bezier(.2,.9,.3,1.4);pointer-events:none}',
    '.cvn-campo.cvn-ok .cvn-caixa::after{opacity:1;transform:none}',
    '.cvn input[type=text],.cvn input[type=email],.cvn input[type=tel]{width:100%;min-height:52px;padding:12px 44px 12px 46px;border:1.5px solid #8a94a6;border-radius:14px;background:#fff;color:#111;font:inherit;font-size:17px;transition:border-color .15s,box-shadow .15s,background .15s}',
    '.cvn input[type=text]:focus,.cvn input[type=email]:focus,.cvn input[type=tel]:focus{outline:0;border-color:#cc0000;box-shadow:0 0 0 4px rgba(204,0,0,.16)}',
    '.cvn-campo.cvn-ok input{border-color:#15803d}',
    '.cvn-campo.cvn-erro input{border-color:#b91c1c;background:#fff7f7}',
    '.cvn-aceite{display:flex;gap:12px;align-items:flex-start;padding:14px;border:1.5px solid #d5dae1;border-radius:14px;background:#f8f9fb;font-size:15px;line-height:1.45;color:#3d4752;cursor:pointer;transition:border-color .15s,background .15s}',
    '.cvn-aceite:has(:checked){border-color:#cc0000;background:#fff7f7}',
    '.cvn-aceite.cvn-erro{border-color:#b91c1c;animation:cvn-treme .35s}',
    '.cvn-aceite input{-webkit-appearance:none;appearance:none;flex:0 0 auto;width:28px;height:28px;margin:0;border:2px solid #6b7480;border-radius:8px;background:#fff center/0 no-repeat;cursor:pointer;transition:background-color .15s,border-color .15s,background-size .2s cubic-bezier(.2,.9,.3,1.4)}',
    '.cvn-aceite input:checked{border-color:#cc0000;background-color:#cc0000;background-size:100%;background-image:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 24 24\'%3E%3Cpath d=\'M6 12.5l4 4 8-8.5\' fill=\'none\' stroke=\'%23fff\' stroke-width=\'2.8\' stroke-linecap=\'round\' stroke-linejoin=\'round\'/%3E%3C/svg%3E")}',
    '.cvn-aceite input:focus-visible{outline:3px solid rgba(204,0,0,.35);outline-offset:2px}',
    '.cvn-botao{display:flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:12px 20px;border:0;border-radius:999px;background:linear-gradient(135deg,#d90f0f,#b00000);color:#fff;font:inherit;font-size:18px;font-weight:800;cursor:pointer;box-shadow:0 8px 20px rgba(204,0,0,.28);transition:transform .15s,box-shadow .15s,filter .15s}',
    // O botão acompanha a rolagem da janela: em tela baixa ele fica sempre à vista, sobre um degradê branco.
    '.cvn-acao{position:sticky;bottom:0;z-index:1;display:grid;margin:0 -6px;padding:14px 6px 10px;background:linear-gradient(rgba(255,255,255,0),#fff 14px)}',
    '.cvn-botao svg{width:20px;height:20px;flex:none;transition:transform .2s}',
    '.cvn-botao:hover{filter:brightness(.93);box-shadow:0 10px 24px rgba(204,0,0,.36)}',
    '.cvn-botao:hover svg{transform:translateX(4px)}',
    '.cvn-botao:active{transform:scale(.98)}',
    '.cvn-botao:focus-visible{outline:3px solid #111;outline-offset:2px}',
    '.cvn-botao[disabled]{opacity:.8;cursor:progress}',
    '.cvn-botao[disabled] svg{display:none}',
    '.cvn-botao[disabled]::before{content:"";width:20px;height:20px;border:3px solid rgba(255,255,255,.4);border-top-color:#fff;border-radius:50%;animation:cvn-gira .7s linear infinite}',
    '.cvn-depois{justify-self:center;min-height:48px;margin-top:-12px;padding:10px 20px;border:0;border-radius:999px;background:transparent;color:#3d4752;font:inherit;font-size:16px;font-weight:700;text-decoration:underline;text-underline-offset:3px;cursor:pointer}',
    '.cvn-depois:hover,.cvn-depois:focus-visible{background:#f2f4f7}',
    '.cvn-recado{margin:0;padding:12px 14px;border-radius:12px;border-left:4px solid #b91c1c;background:#fdecec;font-size:16px;font-weight:600;color:#8f0000;animation:cvn-treme .35s}',
    '.cvn-recado:empty{display:none}',
    '.cvn-armadilha{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}',
    '.cvn-pronto{padding:30px 24px 24px;text-align:center}',
    '.cvn-visto{display:block;width:84px;height:84px;margin:0 auto 14px;animation:cvn-pulsa .5s cubic-bezier(.2,.9,.3,1.2) both}',
    '.cvn-visto path{stroke-dasharray:40;stroke-dashoffset:40;animation:cvn-risca .45s .3s ease-out forwards}',
    '.cvn-pronto h3{margin:0 0 8px;color:#111;font-size:24px;line-height:1.2;letter-spacing:-.02em}',
    '.cvn-pronto p{margin:0 0 20px;color:#3d4752}',
    '.cvn-pronto .cvn-botao{width:100%}',
    '.cvn [hidden]{display:none!important}',
    '@media (max-width:420px){.cvn{font-size:16px}.cvn-capa{padding:18px 60px 18px 18px}.cvn h2{font-size:21px}.cvn-corpo{padding:14px 18px 8px}.cvn-pronto{padding:26px 18px 18px}.cvn form{gap:12px}}',
    '@media (prefers-reduced-motion:reduce){.cvn,.cvn *,.cvn::backdrop,.cvn *::before,.cvn *::after{animation:none!important;transition:none!important}.cvn-visto path{stroke-dashoffset:0}}'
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
      texto: 'Direto no seu WhatsApp e no seu e-mail. Você para quando quiser.'
    },
    voluntariado: {
      olho: 'Mais uma coisa',
      titulo: 'Quer receber as novidades da filial no WhatsApp e no e-mail?',
      texto: 'Enquanto a coordenação não chama você, acompanhe a Cruz Vermelha Brasileira Rio de Janeiro. Você para quando quiser.'
    }
  };
  var ASSUNTOS = ['Ações humanitárias', 'Campanhas', 'Cursos', 'Voluntariado'];

  // Ícones de traço, desenhados aqui (sem arquivo de imagem): herdam a cor do texto.
  function icone(d) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + d + '</svg>'; }
  var IC = {
    sino: icone('<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z"/><path d="M10 21h4"/>'),
    fechar: icone('<path d="M6 6l12 12M18 6L6 18" stroke-width="2.6"/>'),
    pessoa: icone('<circle cx="12" cy="8" r="3.6"/><path d="M4.5 20c.9-3.6 3.9-5.5 7.5-5.5s6.6 1.9 7.5 5.5"/>'),
    conversa: icone('<path d="M12 3.5a8.5 8.5 0 0 0-7.3 12.9L3.5 20.5l4.3-1.1A8.5 8.5 0 1 0 12 3.5z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5"/>'),
    carta: icone('<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 7l8.5 6.5L20.5 7"/>'),
    seta: icone('<path d="M5 12h14M13 6l6 6-6 6" stroke-width="2.4"/>')
  };

  /** O número como a pessoa lê: (21) 99999-9999. Só arruma o que já foi digitado; quem confere é whatsappValido. */
  function formatarWhatsapp(bruto) {
    var n = String(bruto || '').replace(/\D/g, '');
    if (n.length > 11 && n.indexOf('55') === 0) n = n.slice(2);
    if (n.length > 10 && n.charAt(0) === '0') n = n.slice(1);
    n = n.slice(0, 11);
    if (n.length < 3) return n.length ? '(' + n : '';
    if (n.length < 7) return '(' + n.slice(0, 2) + ') ' + n.slice(2);
    var corte = n.length === 11 ? 7 : 6;
    return '(' + n.slice(0, 2) + ') ' + n.slice(2, corte) + '-' + n.slice(corte);
  }
  function emailValido(t) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(t || '').trim()); }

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
    function campo(nome, rotulo, ic, atributos, escondido) {
      return '<label class="cvn-campo" data-campo="' + nome + '"' + (escondido ? ' hidden' : '') + '><span>' + rotulo + '</span>' +
        '<span class="cvn-caixa">' + ic + '<input name="' + nome + '" ' + atributos + '></span></label>';
    }
    d.innerHTML =
      '<button type="button" class="cvn-fechar" aria-label="Fechar">' + IC.fechar + '</button>' +
      '<div class="cvn-capa">' +
        '<p class="cvn-olho">' + IC.sino + esc(t.olho) + '</p>' +
        '<h2 id="cvn-titulo" tabindex="-1">' + esc(t.titulo) + '</h2>' +
      '</div>' +
      '<div class="cvn-corpo cvn-pedido">' +
        '<p class="cvn-texto" id="cvn-texto">' + esc(t.texto) + '</p>' +
        '<ul class="cvn-assuntos" aria-label="O que você recebe">' + ASSUNTOS.map(function (a) { return '<li>' + esc(a) + '</li>'; }).join('') + '</ul>' +
        '<form novalidate>' +
          '<label class="cvn-armadilha" aria-hidden="true">Não preencha este campo <input type="text" name="site" tabindex="-1" autocomplete="off"></label>' +
          campo('nome', 'Seu nome <small>(opcional)</small>', IC.pessoa, 'type="text" autocomplete="name" maxlength="80"', origem === 'voluntariado') +
          campo('whatsapp', 'Seu WhatsApp, com DDD', IC.conversa, 'type="tel" autocomplete="tel-national" inputmode="tel" maxlength="20" placeholder="(21) 99999-9999" required') +
          campo('email', 'Seu e-mail', IC.carta, 'type="email" autocomplete="email" inputmode="email" maxlength="254" placeholder="voce@exemplo.com" required') +
          '<label class="cvn-aceite"><input type="checkbox" name="consentimento" value="1" required><span>' + esc(ACEITE_UNICO) + '</span></label>' +
          '<p class="cvn-recado" role="status" aria-live="polite"></p>' +
          '<div class="cvn-acao"><button type="submit" class="cvn-botao"><span>Quero receber</span>' + IC.seta + '</button></div>' +
          '<button type="button" class="cvn-depois">Agora não</button>' +
        '</form>' +
      '</div>' +
      '<div class="cvn-pronto" hidden role="status" aria-live="polite">' +
        '<svg class="cvn-visto" viewBox="0 0 84 84" aria-hidden="true" focusable="false"><circle cx="42" cy="42" r="42" fill="#15803d"/><path d="M26 43.5l11 11 21-23" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>' +
        '<h3>Inscrição feita!</h3><p></p><button type="button" class="cvn-botao">Fechar</button></div>';
    document.body.appendChild(d);
    janela = d;

    var form = d.querySelector('form');
    var recado = d.querySelector('.cvn-recado');
    var botao = d.querySelector('.cvn-botao');
    var rotuloDoBotao = botao.querySelector('span');
    var aceite = d.querySelector('.cvn-aceite');
    var pedido = d.querySelector('.cvn-pedido');
    var pronto = d.querySelector('.cvn-pronto');
    var inscrita = false;
    form.elements.nome.value = String(opcoes.nome || '').slice(0, 80);
    form.elements.email.value = String(opcoes.email || '').slice(0, 254);
    form.elements.whatsapp.value = formatarWhatsapp(opcoes.whatsapp) || String(opcoes.whatsapp || '').slice(0, 20);

    // O visto verde de cada campo, e o número arrumado enquanto a pessoa digita (só quando ela acrescenta no fim:
    // apagando ou corrigindo no meio, o texto fica como ela deixou).
    function rotuloDe(nome) { return form.querySelector('[data-campo="' + nome + '"]'); }
    function marcar(nome, ok) { var l = rotuloDe(nome); l.classList.toggle('cvn-ok', !!ok); if (ok) l.classList.remove('cvn-erro'); }
    function conferirCampos() {
      marcar('nome', form.elements.nome.value.trim().length > 1);
      marcar('whatsapp', whatsappValido(form.elements.whatsapp.value));
      marcar('email', emailValido(form.elements.email.value));
    }
    function erroNo(nome, texto) {
      recado.textContent = '';
      // Um instante vazio para o leitor de tela anunciar de novo um recado repetido, e para o tremor recomeçar.
      setTimeout(function () { recado.textContent = texto; }, 30);
      if (nome === 'consentimento') { aceite.classList.remove('cvn-erro'); void aceite.offsetWidth; aceite.classList.add('cvn-erro'); }
      else rotuloDe(nome).classList.add('cvn-erro');
      form.elements[nome].focus();
    }
    form.elements.whatsapp.addEventListener('input', function (ev) {
      var el = form.elements.whatsapp, apagando = /^delete/.test(String(ev.inputType || ''));
      var noFim = el.selectionStart == null || el.selectionStart === el.value.length;
      if (!apagando && noFim) el.value = formatarWhatsapp(el.value);
    });
    form.addEventListener('input', function (ev) {
      var l = ev.target && ev.target.closest ? ev.target.closest('.cvn-campo') : null;
      if (l && l.classList.contains('cvn-erro')) { l.classList.remove('cvn-erro'); recado.textContent = ''; }
      conferirCampos();
    });
    form.elements.consentimento.addEventListener('change', function () {
      aceite.classList.remove('cvn-erro');
      if (form.elements.consentimento.checked && /autorização/.test(recado.textContent)) recado.textContent = '';
    });
    conferirCampos();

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
        erroNo('whatsapp', 'Confira o WhatsApp: precisa ser um celular com DDD, por exemplo (21) 99999-9999.');
        return;
      }
      if (!emailValido(email)) {
        erroNo('email', 'Confira o endereço de e-mail digitado.');
        return;
      }
      if (!form.elements.consentimento.checked) {
        erroNo('consentimento', 'Para receber, marque a autorização acima do botão.');
        return;
      }
      var rotulo = rotuloDoBotao.textContent;
      botao.disabled = true;
      rotuloDoBotao.textContent = 'Enviando…';
      // Uma caixa, os dois canais: o Palácio grava o texto único (aceite = "unico"). As duas marcas antigas vão junto.
      inscrever({ nome: form.elements.nome.value, email: email, site: form.elements.site.value, consentimento: true, origem: origem,
        whatsapp: form.elements.whatsapp.value, consentimentoWhatsapp: true, aceiteUnico: true })
        .then(function (r) {
          botao.disabled = false;
          rotuloDoBotao.textContent = rotulo;
          if (!r.ok) { recado.textContent = r.erro; return; }
          inscrita = true;
          pedido.hidden = true;
          d.querySelector('.cvn-capa').hidden = true;
          d.removeAttribute('aria-describedby');
          pronto.querySelector('p').textContent = 'Você passa a receber as novidades da Cruz Vermelha Brasileira Rio de Janeiro no seu WhatsApp e no seu e-mail.';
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
    aceite: ACEITE, aceiteWhatsapp: ACEITE_WHATSAPP, aceiteUnico: ACEITE_UNICO };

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
