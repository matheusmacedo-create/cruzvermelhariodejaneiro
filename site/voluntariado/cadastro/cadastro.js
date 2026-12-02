/* Cadastro de voluntário da Cruz Vermelha Brasileira Rio de Janeiro (site/voluntariado/cadastro/), sem dependências.

   Sem JavaScript o <form> faz um POST comum (application/x-www-form-urlencoded) para a API, que responde com um
   redirect para /voluntariado/cadastro/?protocolo=VOL-... ou ?erro=<campo>. Com JavaScript, este arquivo:
   - valida campo a campo no navegador, com mensagens em português, e leva o foco ao primeiro campo com erro;
   - envia a ficha em JSON (fetch, mesmo padrão de site/chat/chat.js) e trata 201, 409, 422, 429 e falha de rede;
   - troca o formulário pela tela de sucesso, com o protocolo em destaque e os próximos passos;
   - lê ?protocolo= e ?erro= da URL (o caminho sem JavaScript, quando a página volta da API);
   - aplica máscaras simples de telefone e CPF;
   - selfie obrigatória (27/10/2026): mostra a prévia e reduz a foto no navegador (até 800 px, JPG, sem os metadados da câmera) antes
     de mandar junto do JSON, no campo "selfie" (data URL). O servidor confere e regrava de novo;
   - newsletter (02/12/2026): mostra a caixa opcional "Quero receber as novidades da filial no WhatsApp e no e-mail"
     quando o convite (site/newsletter/popup.js, window.cvrjNewsletter) carregou; marcada, pede também a autorização do
     WhatsApp para o telefone da ficha, que precisa ser celular (o WhatsApp vai sempre junto, pedido do Matheus). As
     caixas NÃO vão para a API do site: com a ficha aceita, marcadas, o pedido vai ao Palácio pelo popup.js (origem
     "voluntariado"); desmarcadas, abre o convite em janela com o e-mail e o telefone da ficha já preenchidos. A ficha
     nunca espera a newsletter.
   O CPF nunca vai para o GA4 nem para o Pixel: os eventos de medição levam só o id do formulário.
   Fonte: site/voluntariado/cadastro/cadastro.js; a página referencia cadastro.js?v=<hash> (scripts/gerar_voluntariado_cadastro.py). */
(function () {
  'use strict';
  var form = document.getElementById('ficha');
  if (!form) return;
  var API = form.getAttribute('action') || '/matricula-cursos-presenciais/api/voluntarios.php';
  var FORM_ID = 'voluntariado-cadastro';
  var aviso = document.getElementById('vc-aviso');
  var sucesso = document.getElementById('vc-sucesso');
  var botao = form.querySelector('button[type="submit"]');
  var rotuloBotao = botao ? botao.textContent : '';
  var enviando = false, comecou = false;

  function $(sel, raiz) { return (raiz || document).querySelector(sel); }
  function $$(sel, raiz) { return Array.prototype.slice.call((raiz || document).querySelectorAll(sel)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function digitos(s) { return String(s || '').replace(/\D/g, ''); }
  function valor(nome) { var c = form.elements[nome]; return c && typeof c.value === 'string' ? c.value.trim() : ''; }
  function marcados(nome) { return $$('input[name="' + nome + '"]:checked', form).map(function (c) { return c.value; }); }
  function marcado(nome) { var c = form.elements[nome]; return !!(c && c.checked); }

  // GA4 só sai com a permissão de estatística e o Pixel só com a de marketing (aviso de cookies da home); sem eles,
  // gtag/fbq não existem e nada acontece. Nenhum dado pessoal vai nesses eventos.
  function ga(evento, dados) { try { if (window.gtag) window.gtag('event', evento, dados || {}); } catch (e) { /* GA4 ausente */ } }
  function pixel(evento, dados, id) { try { if (window.fbq) window.fbq('track', evento, dados || {}, id ? { eventID: id } : undefined); } catch (e) { /* Pixel ausente */ } }
  function novoId(prefixo) {
    try { if (window.cvrjMedicao && window.cvrjMedicao.novoId) return window.cvrjMedicao.novoId(prefixo); } catch (e) { /* sem bloco de medição */ }
    return prefixo + '.' + Date.now().toString(36) + '.' + Math.random().toString(36).slice(2, 10);
  }
  /* utm_*, fbclid e gclid: da URL atual ou os que o checkout/chat guardaram na sessão (mesma chave, mcp_origem).
     Só com consentimento de estatística no aviso de cookies (window.cvrjMedicao), como no chat. */
  function origem() {
    var o = {}, c = null;
    try { c = window.cvrjMedicao && window.cvrjMedicao.ler(); } catch (e) { c = null; }
    if (!c || !c.estatistica) return o;
    new URLSearchParams(location.search).forEach(function (v, k) { if (/^(utm_|fbclid$|gclid$)/.test(k)) o[k] = v.slice(0, 255); });
    try {
      var salvo = JSON.parse(sessionStorage.getItem('mcp_origem') || '{}');
      Object.keys(salvo).forEach(function (k) { if (!o[k]) o[k] = salvo[k]; });
    } catch (e) { /* armazenamento bloqueado */ }
    return o;
  }

  // ------------------------------------------------------------------ campos: caixa [data-campo], controle, erro
  function caixa(campo) { return $('[data-campo="' + campo + '"]', form); }
  function controle(campo) {
    var w = caixa(campo);
    return w ? $('input:not([type="hidden"]), select, textarea', w) : null;
  }
  function rotulo(campo) {
    var w = caixa(campo);
    if (!w) return campo;
    if (w.getAttribute('data-rotulo')) return w.getAttribute('data-rotulo');
    var l = w.tagName === 'FIELDSET' ? $('legend', w) : $('label', w);
    return l ? l.textContent.replace(/\*/g, '').replace(/\(opcional\)/i, '').replace(/\s+/g, ' ').trim() : campo;
  }
  function limparErros() {
    $$('.vc-erro', form).forEach(function (e) { e.textContent = ''; e.hidden = true; });
    $$('[aria-invalid]', form).forEach(function (c) { c.removeAttribute('aria-invalid'); });
    $$('.vc-invalido', form).forEach(function (w) { w.classList.remove('vc-invalido'); });
    aviso.hidden = true;
    aviso.innerHTML = '';
  }
  function marcarErro(campo, texto) {
    var w = caixa(campo);
    if (!w) return false;
    var e = $('.vc-erro', w);
    if (e) { e.textContent = texto; e.hidden = false; }
    w.classList.add('vc-invalido');
    // Nos grupos de caixas (frentes, dias...) o estado vai no fieldset; nos outros, no próprio controle.
    var alvo = w.tagName === 'FIELDSET' ? w : controle(campo);
    if (alvo) {
      alvo.setAttribute('aria-invalid', 'true');
      if (e && e.id) {
        var desc = (alvo.getAttribute('aria-describedby') || '').split(/\s+/).filter(Boolean);
        if (desc.indexOf(e.id) < 0) { desc.push(e.id); alvo.setAttribute('aria-describedby', desc.join(' ')); }
      }
    }
    return true;
  }
  function focar(campo) {
    var c = controle(campo);
    if (!c) return;
    var w = caixa(campo) || c;
    if (w.hidden) w.hidden = false;
    try { c.focus({ preventScroll: true }); } catch (e) { c.focus(); }
    try { w.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (e) { w.scrollIntoView(); }
  }
  function mostrarAviso(html, focarAviso) {
    aviso.innerHTML = html;
    aviso.hidden = false;
    if (focarAviso) {
      try { aviso.focus({ preventScroll: true }); } catch (e) { aviso.focus(); }
      try { aviso.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (e) { aviso.scrollIntoView(); }
    }
  }
  function p(texto) { return '<p>' + esc(texto) + '</p>'; }
  function resumoErros(erros) {
    var itens = erros.map(function (e) {
      return '<li><a href="#" data-campo="' + esc(e.campo) + '">' + esc(rotulo(e.campo)) + '</a>: ' + esc(e.texto) + '</li>';
    }).join('');
    return '<p><b>' + (erros.length === 1 ? 'Falta acertar um campo:' : 'Faltam acertar ' + erros.length + ' campos:') + '</b></p><ul>' + itens + '</ul>';
  }
  aviso.addEventListener('click', function (ev) {
    var a = ev.target.closest ? ev.target.closest('a[data-campo]') : null;
    if (!a) return;
    ev.preventDefault();
    focar(a.getAttribute('data-campo'));
  });

  // ------------------------------------------------------------------ validação
  // Aceita AAAA-MM-DD (type=date) ou DD/MM/AAAA (navegador sem suporte a type=date).
  function dataIso(v) {
    var m = /^(\d{2})\/(\d{2})\/(\d{4})$/.exec(v);
    return m ? m[3] + '-' + m[2] + '-' + m[1] : v;
  }
  function idade(iso) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso);
    if (!m) return null;
    var d = new Date(+m[1], +m[2] - 1, +m[3]);
    if (d.getFullYear() !== +m[1] || d.getMonth() !== +m[2] - 1 || d.getDate() !== +m[3]) return null;
    var hoje = new Date(), anos = hoje.getFullYear() - d.getFullYear();
    if (hoje.getMonth() < d.getMonth() || (hoje.getMonth() === d.getMonth() && hoje.getDate() < d.getDate())) anos--;
    return anos;
  }
  function cpfValido(c) {
    if (!/^\d{11}$/.test(c) || /^(\d)\1{10}$/.test(c)) return false;
    for (var t = 9; t < 11; t++) {
      var soma = 0;
      for (var i = 0; i < t; i++) soma += Number(c[i]) * (t + 1 - i);
      if ((soma * 10) % 11 % 10 !== Number(c[t])) return false;
    }
    return true;
  }
  var MSG_MENOR = 'No momento, o voluntariado aceita só quem tem 18 anos ou mais.';
  function validar() {
    var erros = [];
    function erro(campo, texto) { erros.push({ campo: campo, texto: texto }); }
    var nome = valor('nome');
    // As mesmas regras da API (api/voluntarios.php): nome com 5+ caracteres e um espaço, ficha completa (CPF, bairro, profissão,
    // experiência e habilidades de 3 a 1000, como conheceu), motivação 20 a 1500.
    if (nome.length < 5 || nome.indexOf(' ') < 0) erro('nome', 'Digite seu nome completo, com nome e sobrenome.');
    var anos = idade(dataIso(valor('data_nascimento')));
    if (anos === null) erro('data_nascimento', 'Digite a data de nascimento completa: dia, mês e ano.');
    else if (anos < 0 || anos > 110) erro('data_nascimento', 'Confira a data de nascimento.');
    else if (anos < 18) erro('data_nascimento', MSG_MENOR);
    var cpf = digitos(valor('cpf'));
    if (!cpf) erro('cpf', 'Digite o seu CPF.');
    else if (!cpfValido(cpf)) erro('cpf', 'Esse CPF não parece válido. Confira os números.');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(valor('email'))) erro('email', 'Digite um e-mail válido: é por ele que a confirmação chega.');
    var tel = digitos(valor('telefone'));
    if (tel.length < 10 || tel.length > 11) erro('telefone', 'Digite o telefone com DDD, por exemplo (21) 99999-9999.');
    if (valor('cidade').length < 2) erro('cidade', 'Digite a cidade onde você mora.');
    if (valor('bairro').length < 2) erro('bairro', 'Digite o bairro onde você mora.');
    if (!valor('estado')) erro('estado', 'Escolha o estado.');
    if (!valor('escolaridade')) erro('escolaridade', 'Escolha a sua escolaridade.');
    if (valor('profissao').length < 2) erro('profissao', 'Digite a sua profissão ou ocupação (estudante, aposentado e desempregado também valem).');
    var saude = marcados('saude')[0];
    if (!saude) erro('saude', 'Diga se você tem formação na área da saúde.');
    else if (saude === 'sim' && valor('saude_qual').length < 2) erro('saude_qual', 'Conte qual é a sua formação na área da saúde.');
    if (!marcados('frentes[]').length) erro('frentes', 'Marque pelo menos uma frente em que você quer ajudar.');
    if (!marcados('dias[]').length) erro('dias', 'Marque pelo menos um dia da semana.');
    if (!marcados('periodos[]').length) erro('periodos', 'Marque pelo menos um período.');
    var motivacao = valor('motivacao');
    if (motivacao.length < 20) erro('motivacao', 'Conte um pouco mais: a motivação precisa ter pelo menos 20 caracteres.');
    else if (motivacao.length > 1500) erro('motivacao', 'A motivação pode ter até 1500 caracteres.');
    if (valor('experiencia').length < 3) erro('experiencia', 'Conte a sua experiência com voluntariado ou trabalho social. Se ainda não teve, escreva "nenhuma".');
    if (valor('habilidades').length < 3) erro('habilidades', 'Conte as habilidades que você quer colocar à disposição.');
    ['experiencia', 'habilidades'].forEach(function (c) { if (valor(c).length > 1000) erro(c, 'Esse texto pode ter até 1000 caracteres.'); });
    if (!valor('como_conheceu')) erro('como_conheceu', 'Escolha como você conheceu a Cruz Vermelha RJ.');
    // A selfie é obrigatória; a redução ainda em curso conta como enviada (o envio espera por ela).
    if (selfieCampo && !selfieDados && !(selfieCampo.files && selfieCampo.files.length)) erro('selfie', 'Envie uma selfie: uma foto do seu rosto, em JPG ou PNG.');
    if (!marcado('consentimento')) erro('consentimento', 'Para seguir, você precisa ler e aceitar a Política de Privacidade.');
    if (!marcado('veracidade')) erro('veracidade', 'Confirme que as informações são verdadeiras.');
    // Newsletter (opcional): marcada, o WhatsApp vai junto, com a autorização própria, e o telefone precisa ser celular.
    if (marcado('newsletter') && newsCaixa && !newsCaixa.hidden) {
      if (!marcado('newsletter_whatsapp')) erro('newsletter_whatsapp', 'Para receber as novidades, marque também a autorização do WhatsApp, ou desmarque a caixa de cima.');
      else if (tel.length >= 10 && tel.length <= 11 && window.cvrjNewsletter && !window.cvrjNewsletter.whatsappValido(tel)) {
        erro('telefone', 'Para receber as novidades no WhatsApp, o telefone precisa ser um celular com DDD. Troque o número ou desmarque a caixa das novidades.');
      }
    }
    return erros;
  }

  // ------------------------------------------------------------------ selfie (obrigatória)
  var selfieCampo = form.elements.selfie;
  var selfiePrevia = document.getElementById('vc-selfie-previa');
  var selfieImg = document.getElementById('vc-selfie-img');
  var selfieDados = null;              // data URL já reduzida
  var selfiePronta = Promise.resolve(); // a redução é assíncrona: o envio espera por ela
  function limparSelfie() {
    selfieDados = null;
    if (selfieCampo) selfieCampo.value = '';
    if (selfiePrevia) selfiePrevia.hidden = true;
    if (selfieImg) selfieImg.removeAttribute('src');
  }
  function carregarImagem(arquivo) {
    // createImageBitmap aplica a rotação do EXIF; o <img> é o caminho dos navegadores mais antigos (que também giram, desde 2020).
    if (window.createImageBitmap) {
      return createImageBitmap(arquivo, { imageOrientation: 'from-image' }).catch(function () { return createImageBitmap(arquivo); });
    }
    return new Promise(function (ok, falha) {
      var url = URL.createObjectURL(arquivo), img = new Image();
      img.onload = function () { URL.revokeObjectURL(url); ok(img); };
      img.onerror = function () { URL.revokeObjectURL(url); falha(new Error('imagem')); };
      img.src = url;
    });
  }
  function reduzir(arquivo) {
    return carregarImagem(arquivo).then(function (img) {
      var w = img.width, h = img.height, escala = Math.min(1, 800 / Math.max(w, h));
      var tela = document.createElement('canvas');
      tela.width = Math.max(1, Math.round(w * escala));
      tela.height = Math.max(1, Math.round(h * escala));
      var ctx = tela.getContext('2d');
      ctx.fillStyle = '#fff';
      ctx.fillRect(0, 0, tela.width, tela.height);
      ctx.drawImage(img, 0, 0, tela.width, tela.height);
      if (img.close) img.close();
      return tela.toDataURL('image/jpeg', 0.82);
    });
  }
  if (selfieCampo) {
    selfieCampo.addEventListener('change', function () {
      var w = caixa('selfie'), e = w && $('.vc-erro', w);
      if (e) { e.textContent = ''; e.hidden = true; }
      if (w) w.classList.remove('vc-invalido');
      selfieCampo.removeAttribute('aria-invalid');
      var arquivo = selfieCampo.files && selfieCampo.files[0];
      selfieDados = null;
      if (!arquivo) { limparSelfie(); return; }
      if (!/^image\/(jpeg|png)$/.test(arquivo.type)) { limparSelfie(); marcarErro('selfie', 'A selfie precisa ser uma foto em JPG ou PNG.'); return; }
      if (arquivo.size > 10 * 1024 * 1024) { limparSelfie(); marcarErro('selfie', 'A selfie pode ter até 10 MB. Tire outra foto.'); return; }
      selfiePronta = reduzir(arquivo).then(function (dados) {
        selfieDados = dados;
        if (selfieImg) selfieImg.src = dados;
        if (selfiePrevia) selfiePrevia.hidden = false;
      }).catch(function () {
        limparSelfie();
        marcarErro('selfie', 'Não consegui abrir essa foto. Tente outra, em JPG ou PNG.');
      });
    });
  }
  var selfieRemover = document.getElementById('vc-selfie-remover');
  if (selfieRemover) selfieRemover.addEventListener('click', function () { limparSelfie(); if (selfieCampo) selfieCampo.focus(); });

  // ------------------------------------------------------------------ envio
  function montarCorpo() {
    var saude = marcados('saude')[0] || '';
    var cpf = digitos(valor('cpf'));
    var corpo = {
      nome: valor('nome'), data_nascimento: dataIso(valor('data_nascimento')), email: valor('email').toLowerCase(),
      telefone: valor('telefone'), cidade: valor('cidade'), bairro: valor('bairro'), estado: valor('estado'),
      escolaridade: valor('escolaridade'), profissao: valor('profissao'), saude: saude,
      saude_qual: saude === 'sim' ? valor('saude_qual') : '', experiencia: valor('experiencia'), habilidades: valor('habilidades'),
      frentes: marcados('frentes[]'), dias: marcados('dias[]'), periodos: marcados('periodos[]'),
      motivacao: valor('motivacao'), como_conheceu: valor('como_conheceu'),
      aceita_contato: marcado('aceita_contato'), consentimento: marcado('consentimento'), veracidade: marcado('veracidade'),
      // pagina vai sempre, mas só o caminho: os utm_* da query string só seguem em origem, com consentimento.
      site: valor('site'), pagina: location.pathname.slice(0, 255), origem: origem(),
      // O id do CompleteRegistration do Pixel: o servidor pode mandar o mesmo evento à API de Conversões com esse id.
      evento_id: novoId('vol')
    };
    if (cpf) corpo.cpf = cpf;
    if (selfieDados) corpo.selfie = selfieDados;
    return corpo;
  }
  function ocupado(sim) {
    enviando = sim;
    if (!botao) return;
    botao.disabled = sim;
    if (sim) { botao.setAttribute('aria-busy', 'true'); botao.textContent = 'Enviando…'; }
    else { botao.removeAttribute('aria-busy'); botao.textContent = rotuloBotao; }
  }
  form.addEventListener('input', function () {
    if (comecou) return;
    comecou = true;
    ga('form_start', { form_id: FORM_ID });
  });
  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (enviando) return;
    limparErros();
    var erros = validar();
    if (erros.length) {
      // Só o nome do primeiro campo recusado e quantos foram; nunca o que foi digitado (docs/rastreamento.md, 24/10/2026).
      ga('cadastro_erro', { form_id: FORM_ID, tipo: 'validacao', campo: erros[0].campo, erros: erros.length });
      erros.forEach(function (e) { marcarErro(e.campo, e.texto); });
      mostrarAviso(resumoErros(erros), false);
      focar(erros[0].campo);
      return;
    }
    ocupado(true);
    selfiePronta.then(function () { enviar(montarCorpo()); });
  });
  function enviar(corpo) {
    fetch(API, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(corpo) })
      .then(function (resp) { return resp.json().catch(function () { return null; }).then(function (d) { return { http: resp.status, d: d }; }); })
      .catch(function () { return { http: 0, d: null }; })
      .then(function (x) {
        ocupado(false);
        var d = x.d && typeof x.d === 'object' ? x.d : {};
        if (d.ok === true || x.http === 201) {
          concluir(d, corpo);
          return;
        }
        ga('cadastro_erro', { form_id: FORM_ID, tipo: 'servidor', http: x.http, campo: String(d.campo || '').slice(0, 40) });
        if (x.http === 0) {
          mostrarAviso(p('Sem conexão. Verifique a internet e tente de novo.'), true);
        } else if (x.http === 422 && d.campo && caixa(d.campo)) {
          var texto = d.erro || 'Confira este campo.';
          marcarErro(d.campo, texto);
          mostrarAviso(resumoErros([{ campo: d.campo, texto: texto }]), false);
          focar(d.campo);
        } else if (x.http === 409) {
          mostrarAviso(p(d.erro || 'Já recebemos a sua ficha há pouco tempo. A equipe do voluntariado entra em contato pelo WhatsApp, no telefone informado.'), true);
        } else if (x.http === 429) {
          mostrarAviso(p(d.erro || 'Recebemos muitos envios em pouco tempo. Aguarde um pouco e tente de novo.'), true);
        } else {
          mostrarAviso(p(d.erro || 'Não consegui enviar agora. Tente de novo em instantes.'), true);
        }
      });
  }
  function concluir(d, corpo) {
    mostrarSucesso({ protocolo: d.protocolo, nome: d.nome, email: d.email || corpo.email, prazo: d.prazo, aviso: d.aviso, menor: d.menor === true });
    // sign_up, não generate_lead: o generate_lead é o envio do checkout, e os dois são eventos-chave separados (24/10/2026).
    ga('sign_up', { method: 'voluntariado', form_id: FORM_ID, lead_source: 'site' });
    pixel('CompleteRegistration', { content_name: 'voluntariado', content_category: 'voluntariado' }, corpo.evento_id);
    newsletterDepoisDaFicha(corpo);
  }

  // ------------------------------------------------------------------ newsletter (02/12/2026)
  var newsCaixa = caixa('newsletter'), newsZap = caixa('newsletter_whatsapp');
  function verZap() {
    if (!newsCaixa || !newsZap) return;
    var quer = !newsCaixa.hidden && marcado('newsletter');
    newsZap.hidden = !quer;
    controle('newsletter_whatsapp').required = quer;
    if (!quer) controle('newsletter_whatsapp').checked = false;
  }
  function ligarNewsletter() {
    if (!newsCaixa || !window.cvrjNewsletter || !window.fetch) return;
    newsCaixa.hidden = false;
    controle('newsletter').addEventListener('change', verZap);
    verZap();
  }
  // O popup.js vem depois deste arquivo (tags do chat): os dois são adiados, e o DOMContentLoaded só chega depois de todos.
  if (document.readyState === 'complete') ligarNewsletter(); else document.addEventListener('DOMContentLoaded', ligarNewsletter);

  function avisoNewsletter(html, erro) {
    var el = sucesso && $('[data-vc="news"]', sucesso);
    if (!el) return null;
    el.innerHTML = html;
    if (erro) el.setAttribute('data-erro', '1'); else el.removeAttribute('data-erro');
    el.hidden = false;
    return el;
  }
  function conviteNewsletter(corpo, atraso) {
    var n = window.cvrjNewsletter;
    if (!n) return;
    setTimeout(function () {
      n.abrir({ origem: 'voluntariado', nome: corpo.nome, email: corpo.email, whatsapp: corpo.telefone, aoInscrever: function () {
        avisoNewsletter('<p><b>Pronto:</b> você também passa a receber as novidades da filial no WhatsApp e no e-mail.</p>', false);
      } });
    }, atraso);
  }
  function newsletterDepoisDaFicha(corpo) {
    var n = window.cvrjNewsletter;
    if (!n || !newsCaixa || newsCaixa.hidden) return;
    if (!marcado('newsletter')) {
      // Um instante para a pessoa ver o protocolo antes da janela.
      if (!n.jaInscrito()) conviteNewsletter(corpo, 1500);
      return;
    }
    avisoNewsletter('<p>Inscrevendo você na newsletter…</p>', false);
    n.inscrever({ nome: corpo.nome, email: corpo.email, consentimento: true, origem: 'voluntariado',
      whatsapp: corpo.telefone, consentimentoWhatsapp: marcado('newsletter_whatsapp') }).then(function (r) {
      if (r.ok) {
        avisoNewsletter('<p><b>Novidades:</b> você também passa a receber as novidades da filial no WhatsApp e em <b>' + esc(corpo.email) + '</b>. Para parar, é só responder à mensagem no WhatsApp ou usar o link no fim de cada e-mail.</p>', false);
        return;
      }
      var el = avisoNewsletter('<p><b>A sua ficha foi recebida</b>, mas a inscrição na newsletter não foi concluída: ' + esc(r.erro || 'tente de novo.') + '</p>' +
        '<button type="button" class="btn btn-outline">Tentar de novo</button>', true);
      var b = el && el.querySelector('button');
      if (b) b.addEventListener('click', function () { conviteNewsletter(corpo, 0); });
    });
  }

  // ------------------------------------------------------------------ tela de sucesso
  function mostrarSucesso(o) {
    if (!sucesso) return;
    var texto = function (chave, t) { $$('[data-vc="' + chave + '"]', sucesso).forEach(function (el) { el.textContent = t; }); };
    texto('protocolo', o.protocolo || '');
    texto('saudacao', o.nome ? 'Obrigado, ' + o.nome + '! Recebemos o seu cadastro.' : 'Obrigado! Recebemos o seu cadastro.');
    var emailFrase = $('[data-vc="email-frase"]', sucesso);
    if (emailFrase) emailFrase.innerHTML = o.email ? 'Enviamos a confirmação para <b>' + esc(o.email) + '</b>.' : 'Enviamos a confirmação para o e-mail que você informou.';
    // "aviso" é a frase pronta da API (turma do CBFI até 28/11, depois as novas entradas em janeiro); "prazo" ficou para respostas antigas.
    texto('prazo-frase', o.aviso ? o.aviso : o.prazo ? 'As novas entradas abrem em ' + o.prazo + ': a equipe do voluntariado entra em contato com você pelo WhatsApp nessa época, e até lá não é preciso esperar resposta.' : 'A equipe do voluntariado entra em contato pelo WhatsApp para a próxima etapa.');
    $$('[data-vc="menor"]', sucesso).forEach(function (el) { el.hidden = !o.menor; });
    var intro = document.getElementById('vc-intro-form');
    if (intro) intro.hidden = true;
    form.hidden = true;
    sucesso.hidden = false;
    try { sucesso.focus({ preventScroll: true }); } catch (e) { sucesso.focus(); }
    try { sucesso.scrollIntoView({ block: 'start' }); } catch (e) { /* segue */ }
  }

  // ------------------------------------------------------------------ máscaras, contador, campo condicional, ocultos
  // Formata só enquanto a pessoa digita (não ao apagar), para o backspace não brigar com a pontuação.
  function mascara(el, fn) {
    if (!el) return;
    var anterior = el.value;
    el.addEventListener('input', function () {
      if (el.value.length < anterior.length) { anterior = el.value; return; }
      var novo = fn(el.value);
      if (novo !== el.value) {
        el.value = novo;
        try { el.setSelectionRange(novo.length, novo.length); } catch (e) { /* tipo sem seleção */ }
      }
      anterior = el.value;
    });
  }
  function telefoneBonito(v) {
    var d = digitos(v).slice(0, 11);
    if (!d) return '';
    if (d.length <= 2) return '(' + d;
    if (d.length <= 6) return '(' + d.slice(0, 2) + ') ' + d.slice(2);
    if (d.length <= 10) return '(' + d.slice(0, 2) + ') ' + d.slice(2, 6) + '-' + d.slice(6);
    return '(' + d.slice(0, 2) + ') ' + d.slice(2, 7) + '-' + d.slice(7);
  }
  function cpfBonito(v) {
    var d = digitos(v).slice(0, 11);
    return d.replace(/^(\d{3})(\d)/, '$1.$2').replace(/^(\d{3}\.\d{3})(\d)/, '$1.$2').replace(/^(\d{3}\.\d{3}\.\d{3})(\d)/, '$1-$2');
  }
  mascara(form.elements.telefone, telefoneBonito);
  mascara(form.elements.cpf, cpfBonito);

  // Só para quem mora na capital (09/11/2026): o voluntariado é presencial, na sede, no Centro do Rio. Quando a cidade ou
  // o estado são outros, um aviso aparece embaixo dos campos. Não barra o envio. A mesma regra de
  // mcp_voluntario_fora_da_capital() em api/lib/voluntarios.php.
  var foraAviso = document.getElementById('vc-fora');
  function foraDaCapital(cidade, estado) {
    if (estado && estado.toUpperCase() !== 'RJ') return true;
    var c = String(cidade || '').toLowerCase().replace(/[\s.,;\/()\-–]+/g, ' ').trim();
    return c !== '' && !/^(rio( de janeiro)?|rj)( (rj|capital))*$/.test(c);
  }
  function avisarFora() {
    if (!foraAviso) return;
    var fora = valor('cidade').length >= 2 && foraDaCapital(valor('cidade'), valor('estado'));
    foraAviso.textContent = fora ? 'Atenção: o voluntariado desta filial é só para quem mora na cidade do Rio de Janeiro. É presencial: é preciso ir 24 vezes à sede, no Centro do Rio, em 6 meses. Se você mora em outro município, procure a Cruz Vermelha da sua cidade ou da sua região.' : '';
    foraAviso.hidden = !fora;
  }
  ['cidade', 'estado'].forEach(function (n) { if (form.elements[n]) form.elements[n].addEventListener('change', avisarFora); });
  avisarFora();

  // Contador da motivação: o número visível muda a cada tecla; o leitor de tela ouve só quando a pessoa para de digitar.
  var motivacao = form.elements.motivacao, contador = document.getElementById('vc-motivacao-contador');
  var contadorSr = document.getElementById('vc-motivacao-contador-sr'), contadorTimer = null;
  function contar() {
    if (!motivacao || !contador) return;
    var n = motivacao.value.length;
    var t = n < 20 ? n + ' de 20 caracteres, no mínimo' : n + ' de 1500 caracteres';
    contador.textContent = t;
    if (contadorSr) {
      clearTimeout(contadorTimer);
      contadorTimer = setTimeout(function () { contadorSr.textContent = t; }, 1200);
    }
  }
  if (motivacao) { motivacao.addEventListener('input', contar); contar(); }

  // "Qual formação?" só aparece quando a pessoa diz que tem formação em saúde (sem JavaScript fica sempre visível).
  var qualCaixa = document.getElementById('vc-saude-qual-caixa');
  function alternarSaude() { if (qualCaixa) qualCaixa.hidden = marcados('saude')[0] !== 'sim'; }
  $$('input[name="saude"]', form).forEach(function (r) { r.addEventListener('change', alternarSaude); });
  alternarSaude();

  // A data de nascimento não pode ser no futuro.
  var nasc = form.elements.data_nascimento;
  if (nasc && nasc.type === 'date') {
    var hoje = new Date();
    nasc.max = hoje.getFullYear() + '-' + ('0' + (hoje.getMonth() + 1)).slice(-2) + '-' + ('0' + hoje.getDate()).slice(-2);
  }

  // Campos ocultos (caminho sem JavaScript): a página atual, só o caminho, e a origem da visita (utm_*, fbclid,
  // gclid) apenas com consentimento de estatística; sem ele, os ocultos de UTM seguem vazios.
  if (form.elements.pagina) form.elements.pagina.value = location.pathname.slice(0, 255);
  var o = origem();
  Object.keys(o).forEach(function (k) { var c = form.elements['origem[' + k + ']']; if (c) c.value = o[k]; });

  // ------------------------------------------------------------------ volta da API sem JavaScript (?protocolo= / ?erro=)
  // ?erro= traz um nome de campo do formulário ou um pseudo-campo: duplicada (já há ficha deste e-mail nos últimos
  // 30 dias), limite (muitas tentativas) ou envio (falha genérica: armadilha ou origem de outro site).
  var q = new URLSearchParams(location.search);
  var protocolo = q.get('protocolo');
  var erroUrl = q.get('erro');
  if (protocolo && /^VOL-[0-9A-Za-z-]{1,24}$/.test(protocolo)) {
    mostrarSucesso({ protocolo: protocolo, menor: false });
  } else if (erroUrl) {
    var MENSAGENS = {
      data_nascimento: MSG_MENOR,
      email: 'Confira o e-mail: é por ele que a confirmação chega.',
      telefone: 'Digite o telefone com DDD, por exemplo (21) 99999-9999.',
      cpf: 'Digite um CPF válido.',
      bairro: 'Digite o bairro onde você mora.',
      profissao: 'Digite a sua profissão ou ocupação.',
      saude: 'Diga se você tem formação na área da saúde.',
      saude_qual: 'Conte qual é a sua formação na área da saúde.',
      experiencia: 'Conte a sua experiência com voluntariado. Se ainda não teve, escreva "nenhuma".',
      habilidades: 'Conte as habilidades que você quer colocar à disposição.',
      como_conheceu: 'Escolha como você conheceu a Cruz Vermelha RJ.',
      motivacao: 'A motivação precisa ter de 20 a 1500 caracteres.',
      consentimento: 'Para seguir, você precisa ler e aceitar a Política de Privacidade.',
      veracidade: 'Confirme que as informações são verdadeiras.',
      selfie: 'Envie uma selfie: uma foto do seu rosto, em JPG ou PNG, de até 10 MB.'
    };
    // Só nomes de campo conhecidos viram seletor: qualquer outro valor cai na mensagem genérica abaixo.
    if (/^[a-z_]{1,30}$/.test(erroUrl) && caixa(erroUrl)) {
      var textoErro = MENSAGENS[erroUrl] || 'Confira este campo e envie de novo.';
      marcarErro(erroUrl, textoErro);
      mostrarAviso('<p><b>O cadastro ainda não foi recebido.</b></p>' + resumoErros([{ campo: erroUrl, texto: textoErro }]), false);
      focar(erroUrl);
    } else if (erroUrl === 'duplicada') {
      mostrarAviso(p('Já recebemos a sua ficha nos últimos 30 dias. Não precisa enviar de novo: a equipe do voluntariado entra em contato pelo WhatsApp, no telefone informado.'), true);
    } else if (erroUrl === 'limite') {
      mostrarAviso(p('Recebemos muitos envios em pouco tempo. Aguarde um pouco e tente de novo.'), true);
    } else {
      // "envio" e qualquer outro valor: a ficha não foi gravada.
      mostrarAviso(p('O cadastro ainda não foi recebido. Confira os campos e envie de novo.'), true);
    }
  }
})();
