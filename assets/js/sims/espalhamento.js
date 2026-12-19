/*
 * Espalhamento de partículas alfa por uma folha fina, comparando dois modelos.
 * Modelo qualitativo e SEM ESCALA: o núcleo está muito aumentado e a folha tem uma só
 * camada de átomos, para que os desvios grandes apareçam em poucos segundos. No
 * experimento real, cerca de 1 em cada 8 000 partículas era desviada mais de 90°.
 *
 * Thomson: carga positiva espalhada pela esfera do átomo; o empurrão é fraco e
 * nenhum desvio passa de poucos graus. Rutherford: carga positiva concentrada num
 * núcleo; força de Coulomb (1/r²) integrada passo a passo.
 *
 * Marcação: <div data-espalhamento> com <canvas aria-label>, botões
 * [data-modelo="thomson|rutherford"], [data-esp-pausar], [data-esp-zerar],
 * contadores [data-conta="reto|desvio|volta|total"] e [data-esp-leitura].
 */
(() => {
  'use strict';
  const L = 600, A = 300;           // mundo lógico
  const R = 36;                     // raio do átomo
  const NUCLEOS = [42, 114, 186, 258].map(y => ({ x: 330, y }));
  const V0 = 2.2;                   // velocidade inicial (unidades por quadro)
  const K = V0 * V0 * 0.6;          // desvio de 90° com parâmetro de impacto 0,6
  const KT = 0.00003;               // empurrão fraco dentro da esfera de Thomson
  const SUB = 24;                   // subpassos por quadro
  const MAX = 36;                   // partículas ao mesmo tempo

  document.querySelectorAll('[data-espalhamento]').forEach(caixa => {
    const canvas = caixa.querySelector('canvas');
    const ctx = canvas.getContext('2d');
    const slide = caixa.closest('.slide');
    const botoesModelo = caixa.querySelectorAll('[data-modelo]');
    const pausar = caixa.querySelector('[data-esp-pausar]');
    const zerar = caixa.querySelector('[data-esp-zerar]');
    const leitura = caixa.querySelector('[data-esp-leitura]');
    const saidas = {};
    caixa.querySelectorAll('[data-conta]').forEach(el => { saidas[el.dataset.conta] = el; });
    const reduzir = matchMedia('(prefers-reduced-motion: reduce)').matches;

    let modelo = 'thomson';
    let rodando = !reduzir;
    let particulas = [];
    let flashes = [];
    let conta = { reto: 0, desvio: 0, volta: 0, total: 0 };
    const mostrado = {};
    let quadro = 0;
    let escala = 1, ox = 0, oy = 0, dpr = 1;

    const textos = {
      thomson: 'Modelo de Thomson: a carga positiva está espalhada pelo átomo. O empurrão sobre cada partícula é fraco, e todas atravessam quase em linha reta.',
      rutherford: 'Modelo de Rutherford: a carga positiva está concentrada num núcleo minúsculo. Quem passa longe segue reto; quem passa muito perto é desviado com força, e algumas voltam.',
    };

    function medir() {
      dpr = window.devicePixelRatio || 1;
      const w = canvas.clientWidth, h = canvas.clientHeight;
      if (!w || !h) return;
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
      escala = Math.min(w / L, h / A);
      ox = (w - L * escala) / 2;
      oy = (h - A * escala) / 2;
    }
    new ResizeObserver(medir).observe(canvas);

    function atualizarContagem() {
      for (const chave of Object.keys(conta)) {
        if (saidas[chave] && mostrado[chave] !== conta[chave]) {
          saidas[chave].textContent = conta[chave].toLocaleString('pt-BR');
          mostrado[chave] = conta[chave];
        }
      }
    }

    function zerarTudo() {
      particulas = [];
      flashes = [];
      conta = { reto: 0, desvio: 0, volta: 0, total: 0 };
      atualizarContagem();
    }

    function escolher(novo) {
      modelo = novo;
      botoesModelo.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.modelo === novo)));
      if (leitura) leitura.textContent = textos[novo];
      zerarTudo();
      desenhar();
    }

    function nova() {
      return { x: 6, y: 8 + Math.random() * (A - 16), vx: V0, vy: 0, rastro: [] };
    }

    function acelerar(p) {
      let ax = 0, ay = 0;
      for (const n of NUCLEOS) {
        const dx = p.x - n.x, dy = p.y - n.y;
        const r2 = dx * dx + dy * dy;
        if (modelo === 'rutherford') {
          const r3 = Math.pow(r2 + 0.02, 1.5);
          ax += K * dx / r3;
          ay += K * dy / r3;
        } else if (r2 < R * R) {
          ax += KT * dx;
          ay += KT * dy;
        }
      }
      return [ax, ay];
    }

    function classificar(p) {
      const angulo = Math.atan2(Math.abs(p.vy), p.vx) * 180 / Math.PI;
      const tipo = angulo < 10 ? 'reto' : angulo <= 90 ? 'desvio' : 'volta';
      conta[tipo] += 1;
      conta.total += 1;
      flashes.push({ x: Math.min(Math.max(p.x, 3), L - 3), y: Math.min(Math.max(p.y, 3), A - 3), vida: 1, volta: tipo === 'volta' });
    }

    function passo() {
      quadro += 1;
      if (particulas.length < MAX && quadro % 6 === 0) particulas.push(nova());
      const dt = 1 / SUB;
      for (const p of particulas) {
        for (let i = 0; i < SUB; i += 1) {
          const [ax, ay] = acelerar(p);
          p.vx += ax * dt; p.vy += ay * dt;
          p.x += p.vx * dt; p.y += p.vy * dt;
        }
        p.rastro.push([p.x, p.y]);
        if (p.rastro.length > 70) p.rastro.shift();
      }
      particulas = particulas.filter(p => {
        const fora = p.x < 0 || p.x > L || p.y < 0 || p.y > A;
        if (fora) classificar(p);
        return !fora;
      });
      flashes.forEach(f => { f.vida -= 0.02; });
      flashes = flashes.filter(f => f.vida > 0);
      atualizarContagem();
    }

    function X(x) { return (ox + x * escala) * dpr; }
    function Y(y) { return (oy + y * escala) * dpr; }

    function desenhar() {
      const w = canvas.width, h = canvas.height;
      ctx.clearRect(0, 0, w, h);
      const s = escala * dpr;
      // fonte
      ctx.fillStyle = '#3c5550';
      ctx.fillRect(X(-4), Y(A / 2 - 30), 10 * s, 60 * s);
      ctx.fillStyle = '#cfe3da';
      ctx.font = `${Math.max(11, 13 * s)}px system-ui, sans-serif`;
      ctx.fillText('fonte α', X(10), Y(A / 2 - 36));
      // folha e átomos
      ctx.fillStyle = 'rgba(232, 196, 92, 0.12)';
      ctx.fillRect(X(330 - R), Y(0), 2 * R * s, A * s);
      for (const n of NUCLEOS) {
        if (modelo === 'thomson') {
          ctx.fillStyle = 'rgba(214, 120, 90, 0.38)';
          ctx.beginPath(); ctx.arc(X(n.x), Y(n.y), R * s, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = '#7fc1ff';
          for (let k = 0; k < 6; k += 1) {
            const a = k * Math.PI / 3 + 0.4;
            ctx.beginPath(); ctx.arc(X(n.x + 20 * Math.cos(a)), Y(n.y + 20 * Math.sin(a)), 2.6 * s, 0, Math.PI * 2); ctx.fill();
          }
        } else {
          ctx.strokeStyle = 'rgba(207, 227, 218, 0.35)';
          ctx.setLineDash([4 * dpr, 5 * dpr]);
          ctx.beginPath(); ctx.arc(X(n.x), Y(n.y), R * s, 0, Math.PI * 2); ctx.stroke();
          ctx.setLineDash([]);
          ctx.fillStyle = '#ff6a4d';
          ctx.beginPath(); ctx.arc(X(n.x), Y(n.y), 3 * s, 0, Math.PI * 2); ctx.fill();
        }
      }
      ctx.fillStyle = '#cfe3da';
      ctx.fillText('folha de ouro (sem escala)', X(250), Y(A - 4));
      // rastros e partículas
      for (const p of particulas) {
        ctx.strokeStyle = 'rgba(255, 214, 90, 0.45)';
        ctx.lineWidth = 1.5 * dpr;
        ctx.beginPath();
        p.rastro.forEach(([x, y], i) => (i ? ctx.lineTo(X(x), Y(y)) : ctx.moveTo(X(x), Y(y))));
        ctx.stroke();
        ctx.fillStyle = '#ffd65a';
        ctx.beginPath(); ctx.arc(X(p.x), Y(p.y), 3 * dpr, 0, Math.PI * 2); ctx.fill();
      }
      // cintilações na tela detectora
      for (const f of flashes) {
        ctx.fillStyle = f.volta ? `rgba(255, 106, 77, ${f.vida})` : `rgba(160, 255, 200, ${f.vida * 0.8})`;
        ctx.beginPath(); ctx.arc(X(f.x), Y(f.y), (4 + 6 * (1 - f.vida)) * dpr, 0, Math.PI * 2); ctx.fill();
      }
    }

    function laco() {
      if (!slide || !slide.hidden) {
        if (rodando) passo();
        desenhar();
      }
      requestAnimationFrame(laco);
    }

    botoesModelo.forEach(b => b.addEventListener('click', () => escolher(b.dataset.modelo)));
    pausar?.addEventListener('click', () => {
      rodando = !rodando;
      pausar.textContent = rodando ? 'Pausar' : 'Continuar';
    });
    zerar?.addEventListener('click', zerarTudo);
    if (pausar) pausar.textContent = rodando ? 'Pausar' : 'Continuar';
    medir();
    escolher('thomson');
    requestAnimationFrame(laco);
  });
})();
