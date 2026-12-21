/* Via Simbólica · portal: menu do celular, sumário dos verbetes, inscrição nas Correspondências e player do YouTube. */
(function () {
  var botao = document.querySelector('.menu-botao'), menu = document.getElementById('menu-portal');
  if (botao && menu) botao.addEventListener('click', function () {
    var aberto = botao.getAttribute('aria-expanded') !== 'true';
    botao.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    menu.classList.toggle('aberto', aberto);
  });
  if (window.matchMedia && matchMedia('(max-width: 900px)').matches)
    document.querySelectorAll('.lado-sumario[open]').forEach(function (d) { d.removeAttribute('open'); });
})();
(function () {
  var PLANILHA = 'https://script.google.com/macros/s/AKfycbzlSehDlHXqCe-Wgx02_WAEtPvBhAuPBYfOpXM03Th8-OWeOS0ZXRS2SvNGPxpQSDgd/exec';
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function lembrar(k, v) {
    try { if (v === undefined) return localStorage.getItem(k) || ''; localStorage.setItem(k, v); } catch (e) { return ''; }
  }
  function origem() {
    var q = new URLSearchParams(location.search), partes = [];
    ['utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) { if (q.get(k)) partes.push(q.get(k)); });
    if (partes.length) return partes.join(' / ');
    if (q.get('origem')) return q.get('origem');
    try {
      if (document.referrer) {
        var h = new URL(document.referrer).hostname.replace(/^www\./, '');
        if (h && h !== location.hostname.replace(/^www\./, '')) return h;
      }
    } catch (e) {}
    return 'portal';
  }
  var ORIGEM = lembrar('vs-origem-portal') || origem();
  lembrar('vs-origem-portal', ORIGEM);

  document.querySelectorAll('.inscricao form').forEach(function (form) {
    var caixa = form.closest('.inscricao');
    var erro = form.querySelector('.erro');
    var botao = form.querySelector('button[type=submit]');
    var texto = botao.textContent;
    var previa = form.getAttribute('data-previa') === '1';
    if (!form.elements.nome.value) form.elements.nome.value = lembrar('vs-nome');

    function pronto(nome, email) {
      caixa.querySelector('[data-nome]').textContent = nome.split(' ')[0];
      caixa.querySelector('[data-email]').textContent = email;
      caixa.classList.add('ok');
      try { if (window.fbq) window.fbq('track', 'Lead', { content_name: 'Correspondências' }); } catch (e) {}
    }
    function falhou() {
      botao.disabled = false;
      botao.textContent = texto;
      erro.textContent = 'Não consegui registrar agora. Confira a sua conexão e tente de novo.';
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var nome = form.elements.nome.value.trim().replace(/\s+/g, ' ');
      var email = form.elements.email.value.trim().toLowerCase();
      if (nome.length < 2) { erro.textContent = 'Escreva o seu nome.'; form.elements.nome.focus(); return; }
      if (!EMAIL.test(email)) { erro.textContent = 'Confira o e-mail.'; form.elements.email.focus(); return; }
      if (!form.elements.promessa.checked) { erro.textContent = 'As cartas são diárias. Marque a caixa para seguir.'; return; }
      erro.textContent = '';
      botao.disabled = true;
      botao.textContent = 'Enviando…';
      lembrar('vs-nome', nome);
      if (previa || form.elements.site.value) { setTimeout(function () { pronto(nome, email); }, 500); return; }
      var dados = new URLSearchParams({
        nome: nome, email: email, produto: 'Correspondências',
        origem: 'e-mail: ' + email + ' · origem: ' + ORIGEM, pagina: location.pathname
      });
      var limite = new Promise(function (_, rej) { setTimeout(function () { rej(new Error('tempo')); }, 15000); });
      Promise.race([fetch(PLANILHA, { method: 'POST', mode: 'no-cors', body: dados }), limite])
        .then(function () { pronto(nome, email); }, falhou);
    });
  });

  // Player leve: a miniatura vira o vídeo só quando a pessoa clica.
  document.querySelectorAll('a.video[data-yt]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + a.getAttribute('data-yt') + '?autoplay=1&rel=0';
      f.title = 'Vídeo';
      f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      f.allowFullscreen = true;
      var caixa = document.createElement('div');
      caixa.className = 'video';
      caixa.appendChild(f);
      a.replaceWith(caixa);
    });
  });
})();

// busca: lê o índice e procura em título, seção, resumo e texto, sem acento e sem caixa
(function () {
  var raiz = document.querySelector('.busca[data-indice]');
  if (!raiz) return;
  var campo = raiz.querySelector('#q'), lista = raiz.querySelector('.resultados'),
      estado = raiz.querySelector('.busca-estado'), form = raiz.querySelector('form'), dados = null, espera;
  function norm(s) { return (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
  function carregar() {
    if (dados) return Promise.resolve(dados);
    return fetch(raiz.getAttribute('data-indice')).then(function (r) { return r.json(); }).then(function (j) {
      dados = j.map(function (e) { e._t = norm(e.t); e._s = norm(e.s); e._r = norm(e.r); e._x = norm(e.x); return e; });
      return dados;
    });
  }
  function buscar(q) {
    var termos = norm(q).split(/[\s,.;:]+/).filter(function (w) { return w.length > 1; });
    if (!termos.length) { lista.innerHTML = ''; estado.textContent = ''; return; }
    carregar().then(function (d) {
      var res = [], frase = norm(q).trim();
      d.forEach(function (e) {
        var pontos = 0, todos = true;
        termos.forEach(function (w) {
          var p = 0;
          if (e._t.indexOf(w) > -1) p += 10;
          if (e._s.indexOf(w) > -1) p += 2;
          if (e._r.indexOf(w) > -1) p += 3;
          if (e._x.indexOf(w) > -1) p += 1;
          if (!p) todos = false;
          pontos += p;
        });
        if (todos && pontos) {
          if (e._t === frase) pontos += 60; else if (e._t.indexOf(frase) > -1) pontos += 20;
          if (e.e) pontos -= 3;
          res.push([pontos, e]);
        }
      });
      res.sort(function (a, b) { return b[0] - a[0]; });
      estado.textContent = res.length ? (res.length === 1 ? '1 resultado' : res.length + ' resultados') : 'Nada encontrado. Tente outra palavra.';
      lista.innerHTML = '';
      res.slice(0, 40).forEach(function (r) {
        var e = r[1], li = document.createElement('li'), a = document.createElement('a');
        a.href = e.h;
        var s = document.createElement('span'); s.className = 'rotulo'; s.textContent = e.s;
        var b = document.createElement('b'); b.textContent = e.t;
        var p = document.createElement('p'); p.textContent = e.r;
        a.appendChild(s); a.appendChild(b); a.appendChild(p);
        if (e.e) { var m = document.createElement('i'); m.textContent = 'Em preparo'; a.appendChild(m); }
        li.appendChild(a); lista.appendChild(li);
      });
    }).catch(function () { estado.textContent = 'Não foi possível carregar o índice da busca.'; });
  }
  form.addEventListener('submit', function (ev) {
    ev.preventDefault(); buscar(campo.value);
    try { history.replaceState(null, '', '?q=' + encodeURIComponent(campo.value)); } catch (_) {}
  });
  campo.addEventListener('input', function () { clearTimeout(espera); espera = setTimeout(function () { buscar(campo.value); }, 180); });
  var q = null;
  try { q = new URLSearchParams(location.search).get('q'); } catch (_) {}
  if (q) { campo.value = q; buscar(q); }
})();
