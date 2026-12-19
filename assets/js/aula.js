(() => {
  'use strict';

  window.tex = (element, latex, alternative = latex) => {
    try {
      window.katex.render(latex, element, { throwOnError: true });
    } catch {
      element.textContent = alternative;
    }
  };

  const deck = document.querySelector('.deck');
  const slides = Array.from(deck?.querySelectorAll(':scope > .slide') ?? []);
  if (!slides.length) return;

  const start = document.querySelector('#inicio');
  const previous = document.querySelector('#anterior');
  const forward = document.querySelector('#proximo');
  const count = document.querySelector('#count');
  const progress = document.querySelector('.progress span');
  const fullscreen = document.querySelector('#tela-cheia');
  const fragments = slides.map(slide => Array.from(slide.querySelectorAll('.frag')));
  let index = -1;

  const canFullscreen = Boolean(document.fullscreenEnabled && document.documentElement.requestFullscreen);
  fullscreen.hidden = !canFullscreen;

  function currentHash() {
    const position = /^#(\d+)$/.exec(location.hash);
    const number = position ? Number(position[1]) : 0;
    return number > 0 && number <= slides.length ? number - 1 : 0;
  }

  function updateControls() {
    start.disabled = previous.disabled = index === 0;
    forward.disabled = index === slides.length - 1 && !fragments[index].some(item => item.hidden);
    count.textContent = `${index + 1} / ${slides.length}`;
    progress.style.width = `${((index + 1) / slides.length) * 100}%`;
  }

  function openSlide(target, completed) {
    if (!Number.isInteger(target) || target < 0 || target >= slides.length) return;
    const active = slides[target];
    const replaceFocus = index !== target && slides[index]?.contains(document.activeElement);
    const control = document.activeElement;
    slides.forEach((slide, slideIndex) => {
      const inactive = slideIndex !== target;
      slide.hidden = slide.inert = inactive;
    });
    index = target;
    fragments[index].forEach(fragment => { fragment.hidden = !completed; });
    active.scrollTop = 0;
    updateControls();

    const hash = `#${index + 1}`;
    if (location.hash !== hash) history.replaceState(null, '', hash);

    if (replaceFocus || (control?.disabled && control.closest('.controles'))) {
      active.tabIndex = -1;
      active.focus({ preventScroll: true });
    }
    document.dispatchEvent(new CustomEvent('slidechange', { detail: active }));
  }

  function next() {
    const fragment = fragments[index].find(item => item.hidden);
    if (!fragment) {
      openSlide(index + 1, false);
      return;
    }
    fragment.hidden = false;
    updateControls();
    document.dispatchEvent(new CustomEvent('fragshown', { detail: fragment }));
  }

  function prev() {
    openSlide(index - 1, true);
  }

  const show = position => openSlide(position, true);
  window.deck = { show, next, prev };

  async function toggleFullscreen() {
    if (!canFullscreen) return;
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch {
      fullscreen.hidden = true;
    }
  }

  start.addEventListener('click', () => show(0));
  previous.addEventListener('click', prev);
  forward.addEventListener('click', next);
  fullscreen.addEventListener('click', toggleFullscreen);
  document.addEventListener('fullscreenchange', () => {
    const active = Boolean(document.fullscreenElement);
    fullscreen.setAttribute('aria-pressed', String(active));
    fullscreen.textContent = active ? 'Sair da tela cheia' : 'Tela cheia';
  });
  window.addEventListener('hashchange', () => openSlide(currentHash(), false));

  const shortcuts = new Map([
    ['ArrowRight', next], ['ArrowDown', next], ['PageDown', next], [' ', next],
    ['ArrowLeft', prev], ['ArrowUp', prev], ['PageUp', prev],
    ['Home', () => show(0)], ['End', () => show(slides.length - 1)],
    ['f', toggleFullscreen], ['F', toggleFullscreen],
  ]);

  document.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey) return;
    if (document.querySelector('dialog.indice[open]') && !/^[iI]$/.test(event.key)) return;
    if (event.target.closest?.('input, select, textarea, [contenteditable="true"], [role="slider"]')) return;
    if (event.key === ' ' && event.target.closest?.('button, a, summary')) return;
    const action = shortcuts.get(event.key);
    if (!action) return;
    event.preventDefault();
    action();
  });

  let touchStart;
  deck.addEventListener('touchstart', event => {
    const interactive = event.target.closest('button, input, select, textarea, a, canvas, .formula');
    touchStart = event.touches.length === 1 && !interactive ? event.touches[0] : undefined;
  }, { passive: true });
  deck.addEventListener('touchcancel', () => { touchStart = undefined; }, { passive: true });
  deck.addEventListener('touchend', event => {
    const origin = touchStart;
    touchStart = undefined;
    if (!origin || event.touches.length) return;
    const finger = Array.from(event.changedTouches).find(touch => touch.identifier === origin.identifier);
    if (!finger) return;
    const dx = finger.clientX - origin.clientX;
    const dy = finger.clientY - origin.clientY;
    if (Math.abs(dx) >= 55 && Math.abs(dx) > 1.5 * Math.abs(dy)) {
      if (dx < 0) next();
      else prev();
    }
  }, { passive: true });

  deck.querySelectorAll('.quiz').forEach(quiz => {
    const options = Array.from(quiz.querySelectorAll('.opt'));
    const reveal = quiz.querySelector('.reveal');
    const answer = quiz.querySelector('.answer');
    if (!reveal || !answer) return;
    options.forEach(option => {
      option.addEventListener('click', () => {
        options.forEach(item => item.setAttribute('aria-pressed', String(item === option)));
      });
    });
    /* Ao revelar: marca a correta e, se a escolhida estiver errada, mostra por que (data-explica).
       As marcas usam texto (✓ correta, ✗ sua escolha), não só cor. */
    const explica = document.createElement('p');
    explica.className = 'explica';
    explica.hidden = true;
    answer.after(explica);
    function marcar(mostrar) {
      const escolhida = options.find(item => item.getAttribute('aria-pressed') === 'true');
      options.forEach(item => {
        item.classList.toggle('certa', mostrar && item.hasAttribute('data-correct'));
        item.classList.toggle('errada', mostrar && item === escolhida && !item.hasAttribute('data-correct'));
        item.querySelector('.marca')?.remove();
        if (mostrar && (item.hasAttribute('data-correct') || item === escolhida)) {
          const marca = document.createElement('span');
          marca.className = 'marca';
          marca.textContent = item.hasAttribute('data-correct') ? ' ✓ correta' : ' ✗ sua escolha';
          item.append(marca);
        }
      });
      const motivo = mostrar && escolhida && !escolhida.hasAttribute('data-correct') ? escolhida.dataset.explica : '';
      explica.textContent = motivo ? `Sobre a sua escolha: ${motivo}` : '';
      explica.hidden = !motivo;
    }
    reveal.addEventListener('click', () => {
      answer.hidden = !answer.hidden;
      reveal.setAttribute('aria-expanded', String(!answer.hidden));
      reveal.textContent = answer.hidden ? 'Revelar resposta' : 'Ocultar resposta';
      marcar(!answer.hidden);
    });
    options.forEach(option => option.addEventListener('click', () => { if (!answer.hidden) marcar(true); }));
  });

  /* Links para um slide pelo id (<a href="#s-arrhenius">): continuam certos quando slides entram ou saem. */
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (!link) return;
    const alvo = slides.findIndex(slide => slide.id && `#${slide.id}` === link.getAttribute('href'));
    if (alvo < 0) return;
    event.preventDefault();
    fecharIndice();
    show(alvo);
  });

  /* Índice: lista todos os slides, separados em partes pelos slides de pausa (.s-pausa). Botão ou tecla I. */
  const indice = document.createElement('dialog');
  indice.className = 'indice';
  indice.setAttribute('aria-label', 'Índice dos slides');
  const lista = document.createElement('div');
  let parte = 1;
  let grupo = null;
  const titulo = slide => slide.getAttribute('aria-label') || slide.querySelector('h1, h2')?.textContent.trim() || 'Slide';
  const temPausa = slides.some(slide => slide.classList.contains('s-pausa'));
  slides.forEach((slide, i) => {
    if (!grupo || slide.classList.contains('s-pausa')) {
      const secao = document.createElement('section');
      const h = document.createElement('h2');
      if (slide.classList.contains('s-pausa')) parte++;
      h.textContent = temPausa ? `Parte ${parte}` : 'Slides';
      secao.append(h);
      grupo = document.createElement('ol');
      secao.append(grupo);
      lista.append(secao);
    }
    if (slide.classList.contains('s-pausa')) return;
    const item = document.createElement('li');
    const botao = document.createElement('button');
    botao.type = 'button';
    botao.innerHTML = `<span class="num">${i + 1}</span> `;
    botao.append(titulo(slide));
    botao.addEventListener('click', () => { fecharIndice(); show(i); });
    item.append(botao);
    grupo.append(item);
  });
  const fechar = document.createElement('button');
  fechar.type = 'button';
  fechar.className = 'fechar-indice';
  fechar.textContent = 'Fechar';
  fechar.addEventListener('click', () => fecharIndice());
  const cab = document.createElement('div');
  cab.className = 'indice-topo';
  cab.innerHTML = '<p class="indice-titulo">Índice da aula</p>';
  cab.append(fechar);
  indice.append(cab, lista);
  document.body.append(indice);
  let botaoIndice = document.querySelector('#indice');
  if (!botaoIndice) {
    botaoIndice = document.createElement('button');
    botaoIndice.id = 'indice';
    botaoIndice.type = 'button';
    botaoIndice.textContent = 'Índice';
    botaoIndice.setAttribute('aria-haspopup', 'dialog');
    start.after(botaoIndice);
    const lado = document.createElement('div');
    lado.className = 'controles-lado';
    start.before(lado);
    lado.append(start, botaoIndice);
  }
  function abrirIndice() {
    if (!indice.showModal) return;
    indice.showModal();
    lista.querySelectorAll('button').forEach(b => b.removeAttribute('aria-current'));
    const atual = lista.querySelectorAll('li button')[slides.slice(0, index + 1).filter(s => !s.classList.contains('s-pausa')).length - 1];
    if (slides[index].classList.contains('s-pausa')) { indice.querySelector('.fechar-indice').focus(); return; }
    atual?.setAttribute('aria-current', 'true');
    atual?.focus();
    atual?.scrollIntoView({ block: 'center' });
  }
  function fecharIndice() { if (indice.open) indice.close(); }
  botaoIndice.addEventListener('click', abrirIndice);
  indice.addEventListener('click', event => { if (event.target === indice) fecharIndice(); });
  shortcuts.set('i', () => (indice.open ? fecharIndice() : abrirIndice()));
  shortcuts.set('I', shortcuts.get('i'));

  window.renderMathInElement?.(deck, {
    delimiters: [
      { left: '\\[', right: '\\]', display: true },
      { left: '\\(', right: '\\)', display: false },
    ],
    throwOnError: false,
  });
  openSlide(currentHash(), false);
})();
