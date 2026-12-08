# Aulas interativas de Química

Este projeto atende estudantes do ensino médio da Sedu ES. As aulas devem funcionar em projetor, computador e celular, inclusive com o HTML aberto por `file://`.

## Regras permanentes

- Use HTML, CSS e JavaScript estáticos, com referências relativas. Sirva scripts, fontes e imagens localmente. O aluno não deve instalar ferramentas ou depender de uma etapa de build.
- Projete cada slide para caber em 1280 × 720. A 390 px de largura, permita rolagem vertical e mantenha a área de navegação operável.
- Use controles acessíveis por teclado, contraste, nomes acessíveis e indicação por texto quando houver significado na cor. Dê um título a todo SVG informativo e nome acessível ao canvas.
- Escreva textos, exercícios e ilustrações originais. Preserve as licenças das dependências. Evite fotografias de pessoas reais e dados de alunos.
- Confira fatos, números e códigos curriculares em fontes confiáveis. Registre a referência em `docs/ia/fontes-<unidade>.md`. Calcule exemplos e gabaritos por código, com unidades e notação do português do Brasil.
- Use nomes de arquivo em português, em minúsculas e separados por hífens. Versione as referências a `assets/` com `?v=N`.

## Estrutura

- `aulas/modelo-de-aula.html` demonstra como montar uma aula à mão. As aulas ficam em `aulas/<serie>/` e suas fontes em `aulas/fontes/`.
- `assets/css/`, `assets/js/` e `assets/vendor/` contêm os recursos locais do site. As simulações ficam em `assets/js/sims/`.
- `atividades/<serie>/` recebe materiais e `materiais/fontes/` suas fontes. `ferramentas/` recebe os scripts de autoria e revisão.
- `docs/ia/` registra as decisões didáticas, o visual e as fontes. `planejamento.html` exibe a proposta curricular de `assets/data/conteudos.js`.

## Quando ler cada guia

| Guia | Quando ler |
| --- | --- |
| `docs/ia/03-componentes.md` | Ao editar o modelo ou criar um slide com navegação, pergunta ou fórmula. |
| `docs/ia/01-didatica.md` (Fase 3) | Ao planejar sequência, duração e divisão da aula. |
| `docs/ia/02-identidade-visual.md` | Ao alterar paleta, fontes ou ilustrações. |
| `docs/ia/04-pipeline-aula.md` (Fase 4) | Ao gerar e testar aulas. |
| `docs/ia/05-materiais.md` (Fase 6) | Ao preparar materiais imprimíveis. |
| `docs/ia/06-curriculo.md` | Ao vincular séries, tópicos e habilidades. |
| `docs/ia/07-publicacao.md` e `08-checklist-revisao.md` (Fase 4) | Antes de publicar uma aula. |

## Fluxo de autoria

Localize o tópico e confira as habilidades. Planeje objetivos, tempo e atividades com o professor. Verifique e anote as fontes, escreva a aula e crie figuras ou simulações pertinentes. Produza os materiais, calcule os gabaritos e teste o arquivo offline em projetor e celular. Revise as capturas, registre o tópico e atualize a versão dos recursos antes de publicar.

Mostre ao professor o resultado de cada fase. Confirme com ele mudanças na estrutura, na identidade visual e na ordem dos conteúdos. Explique em uma frase cada decisão pedagógica que possa suscitar dúvidas.

## Publicação de atualizações

Ao criar ou atualizar conteúdo ou código deste site, valide a alteração e faça o commit no clone local de `luelmax/Aulas`. Envie o commit à branch `main` e confirme que o GitHub Pages serviu a nova versão. O professor já autorizou esse fluxo para as próximas atualizações.

Se as regras do repositório exigirem um pull request, abra-o e conclua a integração quando o GitHub permitir e as verificações passarem. Use a autenticação disponível no GitHub CLI e solicite a intervenção do professor apenas quando o GitHub exigir uma etapa de autenticação ou aprovação da conta.
