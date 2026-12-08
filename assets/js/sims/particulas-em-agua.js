/*
 * Modelo qualitativo, sem escala ou cinética. Cada unidade de HCl reage
 * com uma H2O e forma dois íons. Cada unidade de NaOH/NaCl representa um
 * par de íons no cristal; em água eles ficam separados. Sacarose continua
 * molecular. A água do solvente e os equilíbrios de fundo são omitidos.
 * Use um contêiner [data-particulas] com os controles data-particulas-*
 * e um canvas com aria-label. A leitura em texto acompanha a figura.
 */
(() => {
  'use strict';

  const amostras = {
    hcl: {
      antes: [['HCl', '--ink'], ['H₂O', '--ink']],
      agua: [['H₃O⁺', '--acido'], ['Cl⁻', '--ink']],
      descreverAntes: n => quantidadeDe(n, 'molécula de HCl e uma de água', 'moléculas de HCl e outras tantas de água'),
      descreverAgua: n => quantidadeDe(n, 'íon hidrônio e um íon cloreto', 'íons hidrônio e outros tantos íons cloreto'),
      processo: 'A ionização formou novos íons.',
    },
    naoh: {
      antes: [['Na⁺ · OH⁻', '--ink']],
      agua: [['Na⁺', '--ink'], ['OH⁻', '--base']],
      descreverAntes: n => quantidadeDe(n, 'unidade de NaOH representada no cristal', 'unidades de NaOH representadas no cristal'),
      descreverAgua: n => quantidadeDe(n, 'íon sódio e um íon hidróxido', 'íons sódio e outros tantos íons hidróxido'),
      processo: 'A dissociação separou os íons.',
    },
    nacl: {
      antes: [['Na⁺ · Cl⁻', '--ink']],
      agua: [['Na⁺', '--ink'], ['Cl⁻', '--ink']],
      descreverAntes: n => quantidadeDe(n, 'unidade de NaCl representada no cristal', 'unidades de NaCl representadas no cristal'),
      descreverAgua: n => quantidadeDe(n, 'íon sódio e um íon cloreto', 'íons sódio e outros tantos íons cloreto'),
      processo: 'A dissociação fornece íons móveis de um sal.',
    },
    sacarose: {
      antes: [['Sacarose', '--ink']],
      agua: [['Sacarose', '--ink']],
      descreverAntes: n => quantidadeDe(n, 'molécula de sacarose', 'moléculas de sacarose'),
      descreverAgua: n => quantidadeDe(n, 'molécula de sacarose', 'moléculas de sacarose'),
      processo: 'A sacarose se dissolve como moléculas neutras.',
    },
  };

  function quantidadeDe(n, singular, plural) {
    return n + ' ' + (n === 1 ? singular : plural);
  }

  document.querySelectorAll('[data-particulas]').forEach(raiz => {
    const canvas = raiz.querySelector('[data-particulas-cena]');
    const amostra = raiz.querySelector('[data-particulas-amostra]');
    const quantidade = raiz.querySelector('[data-particulas-quantidade]');
    const contador = raiz.querySelector('[data-particulas-quantidade-leitura]');
    const alternar = raiz.querySelector('[data-particulas-mostrar]');
    const leitura = raiz.querySelector('[data-particulas-leitura]');
    const ctx = canvas.getContext('2d');
    let emAgua = false;

    function desenhar(particulas, titulo) {
      const caixa = canvas.getBoundingClientRect();
      if (!ctx || !caixa.width) return;
      const largura = caixa.width - 2 * canvas.clientLeft;
      const altura = caixa.height - 2 * canvas.clientTop;
      const dpr = window.devicePixelRatio || 1;
      canvas.width = Math.round(largura * dpr);
      canvas.height = Math.round(altura * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const cores = getComputedStyle(raiz);
      const cor = nome => cores.getPropertyValue(nome).trim();
      const fonte = cor('--font-body');
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillStyle = cor('--secundaria');
      ctx.font = '650 13px ' + fonte;
      ctx.fillText(titulo, largura / 2, 22);

      const colunas = Math.min(particulas.length, largura >= 490 ? 4 : 3);
      const linhas = Math.ceil(particulas.length / colunas);
      const celula = largura / colunas;
      const faixa = (altura - 40) / linhas;
      const larguraRotulo = Math.min(106, celula - 12);
      const alturaRotulo = Math.min(38, faixa - 9);
      ctx.font = '700 ' + (largura < 325 ? 13 : 16) + 'px ' + fonte;

      particulas.forEach(([rotulo, tinta], indice) => {
        const linha = Math.floor(indice / colunas);
        const itens = Math.min(colunas, particulas.length - linha * colunas);
        const x = (largura - itens * celula) / 2 + (indice % colunas + .5) * celula;
        const y = 38 + (linha + .5) * faixa;
        ctx.beginPath();
        ctx.roundRect(x - larguraRotulo / 2, y - alturaRotulo / 2, larguraRotulo, alturaRotulo, 9);
        ctx.fillStyle = cor(emAgua ? '--destaque' : '--bg');
        ctx.fill();
        ctx.strokeStyle = cor(tinta);
        ctx.stroke();
        ctx.fillStyle = cor(tinta);
        ctx.fillText(rotulo, x, y, larguraRotulo - 8);
      });
    }

    function atualizar() {
      const modelo = amostras[amostra.value];
      const n = Number(quantidade.value);
      const titulo = emAgua ? 'Em água' : 'Antes da dissolução ou reação';
      const grupo = emAgua ? modelo.agua : modelo.antes;
      const descricao = emAgua ? modelo.descreverAgua(n) + '. ' + modelo.processo : modelo.descreverAntes(n) + '.';
      contador.value = String(n);
      alternar.setAttribute('aria-pressed', String(emAgua));
      alternar.textContent = emAgua ? 'Ver antes do contato' : 'Mostrar em água';
      const mensagem = titulo + ' — ' + descricao;
      if (leitura.textContent !== mensagem) leitura.textContent = mensagem;
      desenhar(Array.from({ length: n }, () => grupo).flat(), titulo);
    }

    amostra.addEventListener('change', atualizar);
    quantidade.addEventListener('input', atualizar);
    alternar.addEventListener('click', () => {
      emAgua = !emAgua;
      atualizar();
    });
    new ResizeObserver(atualizar).observe(canvas);
    atualizar();
  });
})();
