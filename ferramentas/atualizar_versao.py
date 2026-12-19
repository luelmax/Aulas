#!/usr/bin/env python3
"""
Aumenta o número ?v=N dos links locais (CSS, JS e dados) em todas as páginas.

Uso: python3 ferramentas/atualizar_versao.py

Troca todo ?v=N de index.html, planejamento.html e aulas/**/*.html pelo maior N em uso + 1,
para que o navegador busque os arquivos novos em vez dos guardados em cache.
A página inicial acrescenta esse mesmo número aos links dos PDFs (assets/js/inicio.js).
"""
import pathlib, re

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main():
    arqs = [RAIZ / 'index.html', RAIZ / 'planejamento.html'] + sorted((RAIZ / 'aulas').rglob('*.html'))
    arqs = [a for a in arqs if a.exists()]
    usados = [int(n) for a in arqs for n in re.findall(r'\?v=(\d+)', a.read_text(encoding='utf-8'))]
    novo = (max(usados) if usados else 0) + 1
    for a in arqs:
        t = a.read_text(encoding='utf-8')
        n = re.sub(r'\?v=\d+', f'?v={novo}', t)
        if n != t:
            a.write_text(n, encoding='utf-8')
    print(f'versão: {max(usados) if usados else 0} -> {novo} ({len(arqs)} páginas)')


if __name__ == '__main__':
    main()
