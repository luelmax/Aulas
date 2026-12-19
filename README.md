# Aulas interativas de Química

Projeto para o ensino médio da Sedu ES. Repositório de destino: [luelmax/Aulas](https://github.com/luelmax/Aulas).

## Página inicial

No navegador, acesse [Aulas de Química](https://luelmax.github.io/Aulas/). Para abrir a página inicial offline, baixe o repositório inteiro, extraia o ZIP e abra `index.html`.

O GitHub Pages serve a raiz da branch `main`. O arquivo `.nojekyll` mantém a publicação como arquivos estáticos.

A página inicial lista as aulas de cada série por trimestre e unidade, com o botão **Abrir aula** nas que já foram publicadas, e reúne os materiais em PDF na aba **Materiais**.

O planejamento curricular fica em `planejamento.html`, com tópicos das três séries organizados por trimestre. Edite os planos em `assets/data/conteudos.js`. Para ver a correspondência com o PDF da Sedu ES e os critérios de divisão, consulte [a referência curricular](docs/ia/06-curriculo.md).

## Primeira aula de Funções inorgânicas

Abra **Funções inorgânicas — Ácidos e bases** pelo catálogo ou pelo arquivo [aulas/1-serie/acidos-e-bases-em-agua.html](aulas/1-serie/acidos-e-bases-em-agua.html). A versão de 36 slides segue a Aula 5 do professor, com três períodos sugeridos, exemplos ilustrados, simulação, exercícios e síntese final. Em [atividades/1-serie/](atividades/1-serie/), estão a ficha do estudante e o roteiro com gabarito. A fonte dos materiais é [materiais/fontes/acidos-e-bases-em-agua.py](materiais/fontes/acidos-e-bases-em-agua.py), que gera os PDFs com ReportLab.

## Modelo offline

Extraia o pacote inteiro e abra `aulas/modelo-de-aula.html` com dois cliques. Mantenha as pastas `aulas` e `assets` juntas. Nenhum servidor, instalação ou acesso à internet é necessário.

- Use os botões, as setas do teclado, Espaço ou Page Up/Page Down para avançar e voltar. No celular, deslize horizontalmente.
- Use Home e End para saltar ao início e ao fim. Use **F** ou o botão **Tela cheia** para apresentar, quando o navegador oferecer esse recurso.
- O endereço termina com o número do slide. Por exemplo, `modelo-de-aula.html#3` abre a terceira tela.
- Nos exercícios, selecionar uma alternativa registra a escolha. **Revelar resposta** exibe a correção.

O modelo contém exemplos curtos de notação química para verificar a navegação e a renderização. A sequência da aula piloto, o visual definitivo, o catálogo completo e os materiais em PDF serão tratados nas fases indicadas no roteiro.

O KaTeX 0.19.1, o módulo de química mhchem e suas fontes são distribuídos junto com o modelo. Consulte [o guia dos componentes](docs/ia/03-componentes.md) para os créditos.

## Para quem produz as aulas (professores e IAs)

O guia principal é o [AGENTS.md](AGENTS.md): regras, estrutura e o passo a passo de uma aula nova, com os guias detalhados em [docs/ia/](docs/ia/). `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` e `.cursor/rules/` apontam para ele, para que qualquer assistente siga as mesmas regras.

Ferramentas (precisam de Python 3; nunca do estudante):

```
python3 -m pip install reportlab playwright
python3 -m playwright install chromium

python3 ferramentas/nova_aula.py 1 ligacoes-ionicas "Ligações iônicas"   # cria a aula a partir do modelo
python3 ferramentas/testar_aula.py --todas --fotos capturas                # projetor, celular, offline
python3 ferramentas/gerar_materiais.py                                     # PDFs de materiais/fontes/
python3 ferramentas/registrar_topico.py "Ligações iônicas" 1 ligacoes-ionicas
python3 ferramentas/atualizar_versao.py                                    # evita cache antigo
```
