/*
 * Modelo de Bohr do hidrogênio: o elétron desce de um nível para o nível 2 e emite
 * luz de uma cor definida; a linha aparece no espectro.
 * Energias: E(n) = −13,6 eV / n². Comprimento de onda: λ(nm) = 1239,84 / ΔE(eV).
 * Órbitas desenhadas SEM ESCALA (no modelo, o raio cresce com n²).
 *
 * Marcação: <div data-bohr> com <svg data-bohr-atomo> (círculos .orbita gerados aqui),
 * <svg data-bohr-espectro>, botões [data-salto="n"], [data-bohr-limpar] e
 * <p data-bohr-leitura aria-live="polite">.
 */
(() => {
  'use strict';
  const NS = 'http://www.w3.org/2000/svg';
  const C = 150;                         // centro do átomo no viewBox 300×300
  const raio = n => 14 + 21 * n;         // sem escala
  const energia = n => -13.6 / (n * n);
  const CORES = { 3: ['#ff2a1a', 'vermelha'], 4: ['#00c2ff', 'azul-esverdeada'], 5: ['#4a3dff', 'azul-violeta'], 6: ['#8b2be2', 'violeta'] };
  const num = (x, casas) => x.toLocaleString('pt-BR', { minimumFractionDigits: casas, maximumFractionDigits: casas });
  const el = (nome, attrs) => {
    const e = document.createElementNS(NS, nome);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
    return e;
  };

  document.querySelectorAll('[data-bohr]').forEach(caixa => {
    const atomo = caixa.querySelector('[data-bohr-atomo]');
    const espectro = caixa.querySelector('[data-bohr-espectro]');
    const leitura = caixa.querySelector('[data-bohr-leitura]');
    const botoes = caixa.querySelectorAll('[data-salto]');
    const reduzir = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const angulo = -Math.PI / 4;

    const camada = el('g', {});
    for (let n = 1; n <= 6; n += 1) {
      camada.append(el('circle', { class: 'orbita', cx: C, cy: C, r: raio(n) }));
      const t = el('text', { x: C + raio(n) * Math.cos(Math.PI * 0.62) , y: C + raio(n) * Math.sin(Math.PI * 0.62) + 5, class: 't-p', 'text-anchor': 'middle' });
      t.textContent = `n=${n}`;
      t.setAttribute('font-size', '12');
      t.setAttribute('fill', '#3c5550');
      camada.append(t);
    }
    camada.append(el('circle', { class: 'nucleo', cx: C, cy: C, r: 9 }));
    const p = el('text', { x: C, y: C + 4.5, 'text-anchor': 'middle', 'font-size': '13', 'font-weight': '800', fill: '#ffffff' });
    p.textContent = '+';
    camada.append(p);
    const foton = el('polyline', { class: 'foton', fill: 'none', 'stroke-width': 3.5, 'stroke-linecap': 'round', opacity: 0 });
    const eletron = el('circle', { class: 'el', cx: 0, cy: 0, r: 8 });
    camada.append(foton, eletron);
    atomo.append(camada);

    const pos = n => [C + raio(n) * Math.cos(angulo), C + raio(n) * Math.sin(angulo)];
    function colocar(n, animar) {
      const [x, y] = pos(n);
      eletron.style.transition = animar && !reduzir ? '' : 'none';
      eletron.style.transform = `translate(${x}px, ${y}px)`;
    }

    // espectro: 380 a 700 nm em 600 unidades
    const xDe = lambda => ((lambda - 380) / 320) * 600;
    const linhas = el('g', {});
    espectro.append(linhas);

    let temporizador;
    function saltar(ni) {
      clearTimeout(temporizador);
      const dE = energia(ni) - energia(2);
      const lambda = 1239.84 / dE;
      const [cor, nome] = CORES[ni];
      botoes.forEach(b => b.setAttribute('aria-pressed', String(Number(b.dataset.salto) === ni)));
      colocar(ni, false);
      eletron.getBoundingClientRect();
      requestAnimationFrame(() => {
        colocar(2, true);
        // fóton ondulado saindo do nível 2 para fora
        const [x0, y0] = pos(2);
        const pts = [];
        for (let i = 0; i <= 40; i += 1) {
          const s = i / 40 * 120;
          const onda = 7 * Math.sin(i / 40 * Math.PI * 8);
          const dx = Math.cos(angulo), dy = Math.sin(angulo);
          pts.push(`${(x0 + dx * (14 + s) - dy * onda).toFixed(1)},${(y0 + dy * (14 + s) + dx * onda).toFixed(1)}`);
        }
        foton.setAttribute('points', pts.join(' '));
        foton.setAttribute('stroke', cor);
        foton.setAttribute('opacity', '1');
        temporizador = setTimeout(() => foton.setAttribute('opacity', '0'), 1600);
      });
      if (!linhas.querySelector(`[data-n="${ni}"]`)) {
        const r = el('rect', { 'data-n': ni, x: xDe(lambda) - 2.5, y: 6, width: 5, height: 38, fill: cor });
        const t = el('text', { x: xDe(lambda), y: 60, 'text-anchor': 'middle', 'font-size': '13', fill: '#192d2a', 'font-weight': '700' });
        t.textContent = String(Math.round(lambda));
        linhas.append(r, t);
      }
      leitura.textContent = `O elétron desce do nível ${ni} para o nível 2. Ele perde ${num(dE, 2)} eV de energia, `
        + `que sai como luz ${nome} de ${Math.round(lambda)} nm. Só existem essas diferenças de energia, por isso o espectro tem linhas e não um arco-íris contínuo.`;
    }

    botoes.forEach(b => b.addEventListener('click', () => saltar(Number(b.dataset.salto))));
    caixa.querySelector('[data-bohr-limpar]')?.addEventListener('click', () => {
      linhas.replaceChildren();
      botoes.forEach(b => b.setAttribute('aria-pressed', 'false'));
      colocar(2, false);
      leitura.textContent = 'Espectro limpo. Escolha um salto para ver a linha que ele produz.';
    });
    colocar(2, false);
  });
})();
