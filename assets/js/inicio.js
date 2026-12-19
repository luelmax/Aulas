/* inicio.js: página inicial. Mostra, por série, as aulas do planejamento (conteudos.js)
   com o botão "Abrir aula" e os materiais das que já foram publicadas (publicadas.js). */
(() => {
  'use strict';

  const DADOS = window.CONTEUDOS || [];
  const PUB = window.PUBLICADAS || {};
  const painel = document.querySelector('#painel');
  const resumo = document.querySelector('#resumo');
  const abas = Array.from(document.querySelectorAll('.series [role="tab"]'));
  const botoesSecao = Array.from(document.querySelectorAll('.secoes button'));
  /* O número ?v= desta página vai também nos links de PDF, para não abrir um material antigo guardado em cache. */
  const versao = (/[?&]v=(\d+)/.exec(document.querySelector('script[src*="inicio.js"]')?.src || '') || [])[1];
  const comVersao = url => (versao && /\.pdf$/i.test(url) ? `${url}?v=${versao}` : url);

  let estado = { serie: 1, secao: 'aulas' };
  const lido = /^#(\d)(?:-(aulas|materiais))?$/.exec(location.hash);
  if (lido) estado = { serie: Number(lido[1]), secao: lido[2] || 'aulas' };

  function el(tag, classe, texto) {
    const e = document.createElement(tag);
    if (classe) e.className = classe;
    if (texto) e.textContent = texto;
    return e;
  }

  function periodos(p) {
    if (!p?.periodos) return '';
    return p.periodos === 1 ? '1 período de 50 min' : `${p.periodos} períodos de 50 min`;
  }

  function cartaoAula(aula) {
    const p = PUB[aula.titulo];
    const cartao = el('article', 'cartao-aula' + (p ? ' publicada' : ''));
    const texto = el('div', 'conteudo');
    texto.append(el('h4', null, aula.titulo), el('p', 'topicos', aula.topicos.join(' · ')));
    cartao.append(texto);
    const lado = el('div', 'lado');
    if (p) {
      const a = el('a', 'abrir', 'Abrir aula');
      a.href = p.url;
      a.setAttribute('aria-label', `Abrir aula: ${aula.titulo}`);
      lado.append(a);
      const d = periodos(p);
      if (d) lado.append(el('span', 'duracao', d));
    } else {
      lado.append(el('span', 'em-preparo', 'Em preparação'));
    }
    cartao.append(lado);
    return cartao;
  }

  function mostrarAulas(dados) {
    const frag = document.createDocumentFragment();
    let total = 0, prontas = 0;
    for (const t of dados.trimestres) {
      const sec = el('section', 'bloco-trimestre');
      sec.append(el('h2', null, `${t.numero}º trimestre`));
      for (const u of t.unidades) {
        const grupo = el('div', 'bloco-unidade');
        grupo.append(el('h3', null, u.titulo));
        for (const a of u.aulas) {
          grupo.append(cartaoAula(a));
          total++;
          if (PUB[a.titulo]) prontas++;
        }
        sec.append(grupo);
      }
      frag.append(sec);
    }
    resumo.textContent = `${total} aulas planejadas para a ${dados.serie}ª série · ${prontas} ${prontas === 1 ? 'publicada' : 'publicadas'}.`;
    return frag;
  }

  function mostrarMateriais(dados) {
    const frag = document.createDocumentFragment();
    let n = 0;
    for (const t of dados.trimestres) for (const u of t.unidades) for (const a of u.aulas) {
      const p = PUB[a.titulo];
      if (!p?.materiais?.length) continue;
      const cartao = el('article', 'cartao-aula publicada');
      const texto = el('div', 'conteudo');
      texto.append(el('p', 'tipo', `${u.titulo} · ${t.numero}º trimestre`), el('h4', null, a.titulo));
      const lista = el('ul', 'materiais');
      for (const m of p.materiais) {
        const li = el('li');
        const link = el('a', null, m.titulo);
        link.href = comVersao(m.url);
        li.append(link, el('span', 'formato', ' (PDF)'));
        lista.append(li);
      }
      texto.append(lista);
      cartao.append(texto);
      const lado = el('div', 'lado');
      const ab = el('a', 'abrir secundario', 'Abrir aula');
      ab.href = p.url;
      ab.setAttribute('aria-label', `Abrir aula: ${a.titulo}`);
      lado.append(ab);
      cartao.append(lado);
      frag.append(cartao);
      n++;
    }
    if (!n) frag.append(el('p', 'vazio', 'Ainda não há materiais publicados para esta série.'));
    resumo.textContent = `${n} ${n === 1 ? 'aula com materiais' : 'aulas com materiais'} na ${dados.serie}ª série.`;
    return frag;
  }

  function mostrar() {
    const dados = DADOS.find(d => d.serie === estado.serie) || DADOS[0];
    if (!dados) return;
    abas.forEach(b => {
      const sel = Number(b.dataset.serie) === dados.serie;
      b.setAttribute('aria-selected', String(sel));
      b.tabIndex = sel ? 0 : -1;
      if (sel) painel.setAttribute('aria-labelledby', b.id);
    });
    botoesSecao.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.secao === estado.secao)));
    painel.replaceChildren(estado.secao === 'materiais' ? mostrarMateriais(dados) : mostrarAulas(dados));
    try { history.replaceState(null, '', `#${dados.serie}-${estado.secao}`); } catch { /* file:// em alguns navegadores */ }
  }

  abas.forEach((b, i) => {
    b.addEventListener('click', () => { estado.serie = Number(b.dataset.serie); mostrar(); });
    b.addEventListener('keydown', e => {
      const passo = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!passo) return;
      e.preventDefault();
      const alvo = abas[(i + passo + abas.length) % abas.length];
      estado.serie = Number(alvo.dataset.serie);
      mostrar();
      alvo.focus();
    });
  });
  botoesSecao.forEach(b => b.addEventListener('click', () => { estado.secao = b.dataset.secao; mostrar(); }));
  mostrar();
})();
