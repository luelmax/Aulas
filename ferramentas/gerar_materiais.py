#!/usr/bin/env python3
"""
Gera os PDFs dos materiais rodando os scripts de materiais/fontes/.

Uso:
  python3 ferramentas/gerar_materiais.py            todos os scripts
  python3 ferramentas/gerar_materiais.py <slug> ...  só os dessas aulas

Cada script materiais/fontes/<slug>.py gera seus PDFs em atividades/<serie>/
(veja docs/ia/05-materiais.md). Precisa de: python3 -m pip install reportlab
"""
import pathlib, subprocess, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main():
    fontes = sorted((RAIZ / 'materiais/fontes').glob('*.py'))
    pedidos = sys.argv[1:]
    if pedidos:
        nomes = {f.stem for f in fontes}
        faltam = [p for p in pedidos if p not in nomes]
        if faltam:
            sys.exit('sem script em materiais/fontes/ para: ' + ', '.join(faltam))
        fontes = [f for f in fontes if f.stem in pedidos]
    ok = True
    for f in fontes:
        r = subprocess.run([sys.executable, str(f)], cwd=RAIZ, capture_output=True, text=True)
        print(('ok    ' if r.returncode == 0 else 'ERRO  ') + str(f.relative_to(RAIZ)))
        if r.returncode:
            ok = False; print(r.stderr.strip()[-1500:])
        elif r.stdout.strip():
            print('      ' + r.stdout.strip().replace('\n', '\n      '))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
