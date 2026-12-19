# 07 · Publicação

O GitHub Pages publica a raiz da branch `main`. O arquivo `.nojekyll` mantém tudo como arquivos estáticos.

## Antes do commit

1. `python3 ferramentas/testar_aula.py <aula>` com "RESULTADO: tudo certo" (ou `--todas` se mudou algo comum, como `aula.css`, `tema.css` ou `aula.js`).
2. `python3 ferramentas/registrar_topico.py ...` se a aula é nova ou ganhou materiais.
3. `python3 ferramentas/atualizar_versao.py` se mudou qualquer arquivo de `assets/` ou os dados de `assets/data/`.

## Cache e versões

Os links para `assets/` levam `?v=N`. O navegador guarda CSS, JS e dados por algum tempo; sem trocar o número, quem já abriu o site continua vendo a versão antiga. `ferramentas/atualizar_versao.py` troca todos os `?v=` das páginas pelo maior número em uso mais um. A página inicial também acrescenta esse número aos links dos PDFs, para que um material regerado não fique preso no cache.

## Commit

- Mensagem em português, no imperativo ou no presente, dizendo o que mudou e por quê, por exemplo: "Publica aula de ligações iônicas com ficha e roteiro".
- Um commit por mudança coerente (uma aula, uma correção). Não misture materiais regerados de aulas diferentes sem motivo.
- Nunca inclua capturas de tela, arquivos temporários ou dados de estudantes.

## Envio

Envie à `main` do repositório em que você trabalha e confira, em alguns minutos, se o GitHub Pages serviu a nova versão (abra a página e veja o número `?v=` no código-fonte). Num fork, para levar as mudanças ao repositório original, abra um pull request com a descrição do que foi feito e de como foi testado.
