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
    reveal.addEventListener('click', () => {
      answer.hidden = !answer.hidden;
      reveal.setAttribute('aria-expanded', String(!answer.hidden));
      reveal.textContent = answer.hidden ? 'Revelar resposta' : 'Ocultar resposta';
    });
  });

  window.renderMathInElement?.(deck, {
    delimiters: [
      { left: '\\[', right: '\\]', display: true },
      { left: '\\(', right: '\\)', display: false },
    ],
    throwOnError: false,
  });
  openSlide(currentHash(), false);
})();
