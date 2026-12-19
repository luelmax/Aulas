/*
 * Figura em passos: mostra um processo etapa por etapa, com leitura em texto.
 * Marcação:
 *   <div class="anim" data-passos>
 *     <svg data-passos-figura role="img">…</svg>   (o CSS usa svg[data-passo="n"])
 *     <div class="anim-ctr">
 *       <button data-passos-anterior>…</button> <span data-passos-contador></span>
 *       <button data-passos-proximo>…</button> <button data-passos-reiniciar>…</button>
 *     </div>
 *     <p class="anim-leitura" data-passos-leitura aria-live="polite"></p>
 *     <ol hidden data-passos-textos><li>texto do passo 1</li>…</ol>
 *   </div>
 * As transições respeitam prefers-reduced-motion (pelo CSS).
 */
(() => {
  'use strict';
  document.querySelectorAll('[data-passos]').forEach(caixa => {
    const figura = caixa.querySelector('[data-passos-figura]');
    const textos = Array.from(caixa.querySelectorAll('[data-passos-textos] > li')).map(li => li.innerHTML);
    const leitura = caixa.querySelector('[data-passos-leitura]');
    const contador = caixa.querySelector('[data-passos-contador]');
    const anterior = caixa.querySelector('[data-passos-anterior]');
    const proximo = caixa.querySelector('[data-passos-proximo]');
    const reiniciar = caixa.querySelector('[data-passos-reiniciar]');
    let passo = 0;
    function mostrar(n) {
      passo = Math.max(0, Math.min(textos.length - 1, n));
      figura.dataset.passo = String(passo);
      leitura.innerHTML = textos[passo];
      window.renderMathInElement?.(leitura, {
        delimiters: [{ left: '\\(', right: '\\)', display: false }],
        throwOnError: false,
      });
      if (contador) contador.textContent = `Passo ${passo + 1} de ${textos.length}`;
      if (anterior) anterior.disabled = passo === 0;
      if (proximo) proximo.disabled = passo === textos.length - 1;
    }
    anterior?.addEventListener('click', () => mostrar(passo - 1));
    proximo?.addEventListener('click', () => mostrar(passo + 1));
    reiniciar?.addEventListener('click', () => mostrar(0));
    mostrar(0);
  });
})();
