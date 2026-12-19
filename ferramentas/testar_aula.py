#!/usr/bin/env python3
"""
Teste automático das aulas, sem servidor (file://), como o estudante abre.

Uso:
  python3 ferramentas/testar_aula.py aulas/1-serie/<aula>.html [--fotos capturas]
  python3 ferramentas/testar_aula.py --todas [--fotos capturas]

Confere, com todos os fragmentos visíveis (window.deck.show):
  - projetor 1280 × 720: nenhum slide rola;
  - celular 390 × 844: nada vaza para os lados e os controles ficam visíveis;
  - nenhum erro de JavaScript, nenhuma fórmula com erro do KaTeX, nenhum pedido para a internet;
  - links locais apontando para arquivos que existem;
  - perguntas .quiz com exatamente uma opção data-correct e uma resposta ligada;
  - SVG informativo com título e canvas com nome acessível;
  - duração estimada: acima de 60 min, ou mais de 14 slides, exige data-duracao-min e data-periodos no .deck.
Precisa de: python3 -m pip install playwright && python3 -m playwright install chromium
"""
import pathlib, sys
from urllib.parse import urlparse, unquote

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TELAS = {'projetor': (1280, 720), 'celular': (390, 844)}

ESTIMA = """(() => {
  const min = s => {
    const r = (s.getAttribute('aria-label') || '').toLowerCase();
    if (s.classList.contains('s-cover')) return 1;
    if (s.classList.contains('s-pausa')) return 0;
    if (s.querySelector('canvas, [data-particulas], [data-sim]')) return 9;
    if (/grupo|experimento|atividade/.test(r)) return 15;
    if (s.querySelector('.quiz')) return 5;
    if (/exemplo|resolvid/.test(r)) return 7;
    if (/síntese|sintese|resumo/.test(r)) return 2;
    return 4;
  };
  return [...document.querySelectorAll('.deck > .slide')].map(min);
})()"""


def testar(arq, fotos, pw):
    prob, avisos = [], []
    rel = arq.relative_to(RAIZ)
    b = pw.chromium.launch()
    for nome, (w, h) in TELAS.items():
        pg = b.new_page(viewport={'width': w, 'height': h})
        erros, externos = [], []
        pg.on('pageerror', lambda e: erros.append(str(e)))
        pg.on('console', lambda m: erros.append(m.text) if m.type == 'error' else None)
        pg.on('request', lambda r: externos.append(r.url) if not r.url.startswith(('file:', 'data:', 'blob:', 'about:')) else None)
        pg.goto(arq.as_uri()); pg.wait_for_timeout(600)
        n = pg.evaluate("document.querySelectorAll('.deck > .slide').length")
        if not n:
            prob.append('nenhum <section class="slide"> dentro de <main class="deck">'); pg.close(); break
        for i in range(n):
            pg.evaluate(f'window.deck && window.deck.show({i})'); pg.wait_for_timeout(120)
            info = pg.evaluate("""() => { const s = document.querySelector('.deck > .slide:not([hidden])');
              return {rot: s.getAttribute('aria-label') || '', alto: s.scrollHeight - s.clientHeight, largo: s.scrollWidth - s.clientWidth,
                      pagina: document.documentElement.scrollWidth - innerWidth,
                      ctr: (() => { const c = document.querySelector('.controles'); if (!c) return false; const r = c.getBoundingClientRect(); return r.bottom <= innerHeight + 1 && r.top >= 0; })()}; }""")
            nomeS = f'slide {i + 1} ({info["rot"]})'
            if nome == 'projetor' and info['alto'] > 2:
                prob.append(f'{nomeS} rola no projetor ({info["alto"]} px a mais)')
            if nome == 'celular':
                if info['largo'] > 2 or info['pagina'] > 2:
                    prob.append(f'{nomeS} vaza para os lados no celular')
                if not info['ctr']:
                    prob.append(f'{nomeS}: controles fora da tela no celular')
            if fotos:
                fotos.mkdir(parents=True, exist_ok=True)
                pg.screenshot(path=str(fotos / f'{arq.stem}-{nome}-{i + 1:02d}.png'))
        if erros: prob.append(f'erro de JavaScript ({nome}): {erros[0][:160]}')
        if externos: prob.append(f'pedido para a internet: {externos[0]}')
        if nome == 'projetor':
            k = pg.evaluate("document.querySelectorAll('.katex-error').length")
            if k: prob.append(f'{k} fórmula(s) com erro do KaTeX')
            for href in pg.eval_on_selector_all('a[href]', 'e => e.map(a => a.href)'):
                u = urlparse(href)
                if u.scheme == 'file' and not pathlib.Path(unquote(u.path)).exists():
                    prob.append('link quebrado: ' + unquote(u.path).replace(str(RAIZ) + '/', ''))
            for q in pg.evaluate("""[...document.querySelectorAll('.quiz')].map((q, i) => ({i: i + 1,
                c: q.querySelectorAll('.opt[data-correct]').length, r: !!q.querySelector('.reveal[aria-controls]') && !!q.querySelector('.answer')}))"""):
                if q['c'] != 1: prob.append(f'pergunta {q["i"]}: {q["c"]} opções com data-correct (precisa de 1)')
                if not q['r']: prob.append(f'pergunta {q["i"]}: falta botão .reveal com aria-controls ou a .answer')
            semt = pg.evaluate("""[...document.querySelectorAll('.deck svg')].filter(s => s.getAttribute('aria-hidden') !== 'true'
                && !s.closest('[aria-hidden="true"]') && !s.querySelector(':scope > title') && !s.getAttribute('aria-label') && !s.getAttribute('aria-labelledby')
                && s.getAttribute('role') !== 'presentation' && !s.closest('.katex')).length""")
            if semt: avisos.append(f'{semt} SVG sem <title> ou aria-label (se for decorativo, use aria-hidden="true")')
            semc = pg.evaluate("[...document.querySelectorAll('canvas')].filter(c => !c.getAttribute('aria-label') && !c.getAttribute('aria-labelledby')).length")
            if semc: prob.append(f'{semc} canvas sem nome acessível')
            est = pg.evaluate(ESTIMA); total = sum(est)
            dur = pg.evaluate("(() => { const d = document.querySelector('.deck'); return [d.dataset.duracaoMin || null, d.dataset.periodos || null]; })()")
            if dur[0] and dur[1]:
                print(f'  duração declarada: {dur[0]} min em {dur[1]} período(s); estimativa pelos slides: {total} min, {n} slides')
            else:
                print(f'  duração estimada: {total} min, {n} slides')
                if total > 60 or n > 14:
                    prob.append(f'aula longa ({total} min, {n} slides) sem data-duracao-min e data-periodos no .deck')
                elif total > 50:
                    avisos.append(f'estimativa de {total} min: confira se cabe em um período')
        pg.close()
    b.close()
    print(f'\n{rel}')
    for x in avisos: print('  aviso:', x)
    for x in prob: print('  PROBLEMA:', x)
    return not prob


def main():
    from playwright.sync_api import sync_playwright
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    fotos = None
    if '--fotos' in sys.argv:
        fotos = pathlib.Path(sys.argv[sys.argv.index('--fotos') + 1]).resolve()
        args = [a for a in args if pathlib.Path(a).resolve() != fotos]
    arqs = sorted((RAIZ / 'aulas').glob('*/*.html')) + [RAIZ / 'aulas/modelo-de-aula.html'] if '--todas' in sys.argv \
        else [pathlib.Path(a).resolve() for a in args]
    arqs = [a for a in arqs if a.parent.name != 'fontes']
    if not arqs:
        sys.exit(__doc__)
    ok = True
    with sync_playwright() as pw:
        for a in arqs:
            ok = testar(a, fotos, pw) and ok
    print('\nRESULTADO:', 'tudo certo' if ok else 'há problemas a corrigir')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
