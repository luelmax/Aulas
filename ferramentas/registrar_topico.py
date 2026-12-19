#!/usr/bin/env python3
"""
Registra uma aula publicada em assets/data/publicadas.js.

Uso:
  python3 ferramentas/registrar_topico.py "<título da aula>" <serie> <slug>
  ex.: python3 ferramentas/registrar_topico.py "Ácidos e bases em água" 1 acidos-e-bases-em-agua

- O título precisa ser exatamente o de uma aula em assets/data/conteudos.js.
- Lê do HTML a duração (data-duracao-min e data-periodos do .deck).
- Encontra os materiais em atividades/<serie>-serie/<slug>-*.pdf e nomeia pelo final do arquivo.
A página inicial e o planejamento passam a mostrar "Abrir aula" e os materiais.
"""
import json, pathlib, re, subprocess, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DADOS = RAIZ / 'assets/data/publicadas.js'
NOMES = {'ficha': 'Ficha do estudante', 'roteiro-gabarito': 'Roteiro com gabarito', 'roteiro': 'Roteiro do professor',
         'gabarito': 'Gabarito', 'lista': 'Lista de exercícios', 'ficha-grupos': 'Ficha de grupo'}
ORDEM = ['ficha', 'lista', 'ficha-grupos', 'roteiro-gabarito', 'roteiro', 'gabarito']
CABECALHO = """/* publicadas.js: aulas publicadas, mantido por ferramentas/registrar_topico.py.
   Chave: título da aula exatamente como em conteudos.js. */
window.PUBLICADAS = """


def ler_js(caminho, var):
    js = caminho.read_text(encoding='utf-8')
    out = subprocess.run(['node', '-e', f'global.window={{}};eval(require("fs").readFileSync(0,"utf8"));process.stdout.write(JSON.stringify(window.{var}))'],
                         input=js, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    titulo, serie, slug = sys.argv[1:]
    cont = ler_js(RAIZ / 'assets/data/conteudos.js', 'CONTEUDOS')
    titulos = {a['titulo']: s['serie'] for s in cont for t in s['trimestres'] for u in t['unidades'] for a in u['aulas']}
    if titulo not in titulos:
        sys.exit(f'"{titulo}" não é o título de nenhuma aula em conteudos.js.')
    if str(titulos[titulo]) != serie:
        sys.exit(f'"{titulo}" é da {titulos[titulo]}ª série, não da {serie}ª.')
    aula = RAIZ / 'aulas' / f'{serie}-serie' / f'{slug}.html'
    if not aula.exists():
        sys.exit(f'não existe {aula.relative_to(RAIZ)}')
    h = aula.read_text(encoding='utf-8')
    dur = re.search(r'data-duracao-min="(\d+)"', h); per = re.search(r'data-periodos="(\d+)"', h)
    mats = []
    for pdf in sorted((RAIZ / 'atividades' / f'{serie}-serie').glob(f'{slug}-*.pdf')):
        tipo = pdf.stem[len(slug) + 1:]
        mats.append({'tipo': tipo, 'titulo': NOMES.get(tipo, tipo.replace('-', ' ').capitalize()), 'url': str(pdf.relative_to(RAIZ))})
    mats.sort(key=lambda m: ORDEM.index(m['tipo']) if m['tipo'] in ORDEM else 99)
    pub = ler_js(DADOS, 'PUBLICADAS') if DADOS.exists() else {}
    pub[titulo] = {'url': str(aula.relative_to(RAIZ)), 'duracaoMin': int(dur.group(1)) if dur else None,
                   'periodos': int(per.group(1)) if per else None, 'materiais': [{k: m[k] for k in ('titulo', 'url')} for m in mats]}
    DADOS.write_text(CABECALHO + json.dumps(pub, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
    print(f'registrada "{titulo}": {aula.relative_to(RAIZ)}, {len(mats)} material(is)')
    print('agora rode: python3 ferramentas/atualizar_versao.py')


if __name__ == '__main__':
    main()
