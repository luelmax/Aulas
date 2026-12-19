# 04 · Pipeline de uma aula

O caminho completo, do planejamento à publicação. Rode os comandos na raiz do repositório.

## Ferramentas necessárias (só para quem produz, nunca para o estudante)

```
python3 -m pip install reportlab playwright
python3 -m playwright install chromium
```

As aulas em si continuam sem nenhuma instalação: abrem com dois cliques.

## 1. Localizar o tema

- Ache a aula em `assets/data/conteudos.js` (série → trimestre → unidade → aula). O título dela é a chave usada no resto do processo.
- Leia a linha da unidade em `docs/ia/planejamento-por-topico.md` (abordagem, concepções alternativas, visual).
- Copie os códigos de habilidade de `docs/ia/06-curriculo.md` e de `conteudos.js`. Nunca invente códigos.

## 2. Planejar e dimensionar

Escreva, num comentário no topo do HTML: objetivos, pergunta de abertura, concepções alternativas enfrentadas, figura ou simulação principal, duração estimada e cobertura. Use as regras de `01-didatica.md`. Combine o plano com o professor antes de produzir slides em quantidade.

## 3. Criar o arquivo

```
python3 ferramentas/nova_aula.py 1 ligacoes-ionicas "Ligações iônicas"
```

Cria `aulas/1-serie/ligacoes-ionicas.html` a partir de `aulas/modelo-de-aula.html`, com os caminhos `../../assets/` corrigidos e o título trocado. Se a aula precisar de estilos próprios, crie `assets/css/<slug>.css` e ligue no `<head>`; não altere `tema.css` ou `aula.css` sem combinar com o professor.

Escreva os slides com os componentes de `03-componentes.md`: `<section class="slide">` dentro de `<main class="deck">`, `.frag` para revelar por partes, `.quiz` para perguntas, `\ce{}` para fórmulas.

## 4. Ilustrar

Figuras em SVG desenhadas para a aula, com as cores semânticas de `02-identidade-visual.md` e título (`<title>`) em toda figura informativa. Ícones repetidos vão num `<symbol>` no topo da página (veja a aula de ácidos e bases). Simulações reutilizáveis ficam em `assets/js/sims/` e são descritas na tabela de `03-componentes.md`.

## 5. Materiais

Crie `materiais/fontes/<slug>.py` copiando o script de uma aula existente e rode:

```
python3 ferramentas/gerar_materiais.py <slug>
```

Os PDFs vão para `atividades/<serie>/`. Detalhes em `05-materiais.md`.

## 6. Testar

```
python3 ferramentas/testar_aula.py aulas/1-serie/<slug>.html --fotos capturas
```

O teste abre a aula sem servidor (`file://`) e confere, com todos os fragmentos visíveis:

- no projetor (1280 × 720): nenhum slide rola;
- no celular (390 px): nada vaza para os lados e a navegação fica visível;
- nenhum erro de JavaScript, nenhuma fórmula com erro do KaTeX, nenhum pedido para a internet, nenhum link quebrado;
- toda pergunta `.quiz` tem exatamente uma `data-correct` e uma resposta ligada;
- duração estimada; acima de 60 minutos exige `data-duracao-min` e `data-periodos`.

Olhe as capturas em `capturas/` (a pasta é ignorada pelo git). Só siga com "RESULTADO: tudo certo". Para testar todas as aulas: `python3 ferramentas/testar_aula.py --todas`.

## 7. Revisar

Passe pela lista de `08-checklist-revisao.md` e registre as fontes em `docs/ia/fontes-<unidade>.md`.

## 8. Publicar

```
python3 ferramentas/registrar_topico.py "Ligações iônicas" 1 ligacoes-ionicas
python3 ferramentas/atualizar_versao.py
```

O primeiro comando registra a aula em `assets/data/publicadas.js`: endereço, duração lida do HTML e os PDFs encontrados em `atividades/<serie>/<slug>-*.pdf`. A página inicial e o planejamento passam a mostrar o botão "Abrir aula" e os materiais. Depois, commit e envio conforme `07-publicacao.md`.
