/* Eventos de medição do site principal (02/11/2026).
 *
 * Carregado pelo /consentimento/consentimento.js em todas as páginas que têm o bloco de medição do
 * <head> (window.gtag). Mede o que o visitante faz, para o Google Analytics (e, por importação, o
 * Google Ads): nada aqui identifica a pessoa — vai só o nome do evento, a página, o texto e o destino
 * do link clicado. O consentimento continua decidindo o resto: sem "sim" para estatística o gtag.js
 * manda os eventos sem cookie (modo de consentimento avançado), e com "sim" como antes.
 *
 * Eventos:
 *   newsletter_signup       - formulário "Receba novidades" da home enviado com sucesso (ainda falta a
 *                             confirmação pelo e-mail, que acontece na Redação).
 *   guia_lido               - 75% de uma matéria (<article class="news-article">) rolada: a pessoa leu o
 *                             guia que o anúncio prometia.
 *   cbfi_interesse          - clique em link para /cbfi/.
 *   curso_interesse         - clique em link para /matricula-cursos-presenciais/ (o curso, quando o link
 *                             aponta para um, vai no parâmetro "curso").
 *   voluntariado_interesse  - clique em link para /voluntariado/ ou para o cadastro de voluntário.
 *   email_click             - clique em link mailto:.
 *   maps_click              - clique em link do Google Maps (a sede).
 *   whatsapp_click          - clique em link wa.me / whatsapp.com (hoje o site não tem; fica pronto).
 *   phone_click             - clique em link tel: (idem).
 *
 * Os eventos que outras partes do site já mandam continuam onde estão: sign_up (cadastro de
 * voluntário), generate_lead e purchase (escola e doação), begin_checkout (doação), contato_enviado e
 * contato_aberto (chat).
 */
(function () {
  'use strict';
  if (window.cvrjEventos) return;

  function ga(evento, dados) {
    try { if (typeof window.gtag === 'function') window.gtag('event', evento, dados || {}); } catch (e) { /* GA4 ausente */ }
  }
  function pagina() { return location.pathname; }
  function textoDe(el) { return (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60); }

  // ------------------------------------------------------------------ cliques em links (delegação)
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var url;
    try { url = new URL(a.href, location.href); } catch (err) { return; }
    var texto = textoDe(a);
    var base = { pagina: pagina(), link_text: texto, link_url: url.href.slice(0, 255) };

    if (/^tel:/i.test(href)) { ga('phone_click', { pagina: pagina(), link_text: texto }); return; }
    if (/^mailto:/i.test(href)) { ga('email_click', { pagina: pagina(), link_text: texto }); return; }

    var host = url.hostname.toLowerCase();
    if (/(^|\.)wa\.me$|(^|\.)whatsapp\.com$/.test(host)) { ga('whatsapp_click', base); return; }
    if (/(^|\.)google\.[a-z.]+$/.test(host) && /^\/maps/.test(url.pathname) || /(^|\.)maps\.app\.goo\.gl$/.test(host) || (host === 'goo.gl' && /^\/maps/.test(url.pathname))) {
      ga('maps_click', base);
      return;
    }

    var interno = host === location.hostname.toLowerCase() || /(^|\.)cruzvermelhariodejaneiro\.org$/.test(host);
    if (!interno) return;
    var p = url.pathname;
    if (/^\/cbfi\/?$/.test(p)) {
      ga('cbfi_interesse', base);
    } else if (/^\/matricula-cursos-presenciais\/?/.test(p)) {
      ga('curso_interesse', { pagina: pagina(), link_text: texto, curso: (url.hash || '').replace(/^#/, '').slice(0, 80) });
    } else if (/^\/voluntariado(\/cadastro)?\/?$/.test(p)) {
      ga('voluntariado_interesse', { pagina: pagina(), link_text: texto, destino: /cadastro/.test(p) ? 'cadastro' : 'pagina' });
    }
  }, true);

  // ------------------------------------------------------------------ newsletter (home)
  // O formulário envia por fetch e escreve o resultado em #newsletter-recado: texto sem data-erro é
  // sucesso. Observa-se o recado em vez de mexer no script da home.
  var nf = document.getElementById('newsletter-form');
  var nr = document.getElementById('newsletter-recado');
  if (nf && nr && 'MutationObserver' in window) {
    var enviado = false;
    nf.addEventListener('submit', function () { enviado = true; });
    new MutationObserver(function () {
      if (!enviado) return;
      var t = (nr.textContent || '').trim();
      if (!t) return;
      enviado = false;
      if (!nr.hasAttribute('data-erro')) ga('newsletter_signup', { method: 'site', form_id: 'newsletter', pagina: pagina() });
    }).observe(nr, { childList: true, characterData: true, subtree: true, attributes: true });
  }

  // ------------------------------------------------------------------ matéria lida (75%)
  var art = document.querySelector('article.news-article');
  if (art) {
    var lido = false;
    function conferir() {
      if (lido) return;
      var r = art.getBoundingClientRect();
      var topo = r.top + (window.pageYOffset || document.documentElement.scrollTop || 0);
      var altura = r.height || art.offsetHeight || 0;
      if (altura < 200) return;
      var visto = (window.pageYOffset || document.documentElement.scrollTop || 0) + window.innerHeight - topo;
      if (visto / altura >= 0.75) {
        lido = true;
        window.removeEventListener('scroll', agendar);
        ga('guia_lido', { pagina: pagina(), titulo: (document.title || '').slice(0, 100) });
      }
    }
    var marcado = false;
    function agendar() {
      if (marcado) return;
      marcado = true;
      (window.requestAnimationFrame || setTimeout)(function () { marcado = false; conferir(); });
    }
    window.addEventListener('scroll', agendar, { passive: true });
    window.addEventListener('resize', agendar, { passive: true });
    setTimeout(conferir, 1500);
  }

  window.cvrjEventos = { versao: '2026-11-02' };
})();
