#!/usr/bin/env python3
"""
Cria uma aula nova a partir de aulas/modelo-de-aula.html.

Uso:
  python3 ferramentas/nova_aula.py <serie> <slug> "<Título>"
  ex.: python3 ferramentas/nova_aula.py 1 ligacoes-ionicas "Ligações iônicas"

Cria aulas/<serie>-serie/<slug>.html com os caminhos ../../assets/ corrigidos, o título,
a série na capa e um comentário de planejamento no topo para preencher.
Não sobrescreve um arquivo que já existe.
"""
import pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ('1', '2', '3') or not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', sys.argv[2]):
        sys.exit(__doc__)
    serie, slug, titulo = sys.argv[1:]
    destino = RAIZ / 'aulas' / f'{serie}-serie' / f'{slug}.html'
    if destino.exists():
        sys.exit(f'{destino.relative_to(RAIZ)} já existe; nada foi alterado.')
    h = (RAIZ / 'aulas/modelo-de-aula.html').read_text(encoding='utf-8')
    h = h.replace('href="../assets/', 'href="../../assets/').replace('src="../assets/', 'src="../../assets/')
    h = re.sub(r'<title>.*?</title>', f'<title>{titulo} · Aulas de Química</title>', h, count=1)
    h = h.replace('  <!-- Ao mover uma cópia para aulas/<serie>/, ajuste os caminhos dos recursos. -->\n', '')
    plano = f'''  <!--
    PLANEJAMENTO ({titulo}) · preencha antes de escrever os slides (docs/ia/04-pipeline-aula.md)
    Aula em conteudos.js:
    Habilidades:
    Objetivos:
    Pergunta de abertura:
    Concepções alternativas enfrentadas:
    Figura ou simulação principal:
    Duração estimada e períodos:
    Cobertura (o que ficou para outra aula):
  -->
'''
    h = h.replace('<body>\n', '<body>\n' + plano, 1)
    h = re.sub(r'(<p class="contexto">)Química · 1ª série do ensino médio(</p>)', rf'\g<1>Química · {serie}ª série\g<2>', h, count=1)
    h = re.sub(r'(<section class="slide s-cover"[^>]*>\s*<div class="slide-inner">.*?<h1>).*?(</h1>)', rf'\g<1>{titulo}\g<2>', h, count=1, flags=re.S)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(h, encoding='utf-8')
    print(f'criada {destino.relative_to(RAIZ)}')
    print('próximos passos: escreva os slides, depois python3 ferramentas/testar_aula.py', destino.relative_to(RAIZ))


if __name__ == '__main__':
    main()
