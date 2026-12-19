# Guia para IAs e colaboradores

Este é o guia principal do repositório de **Aulas interativas de Química**. Os arquivos `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` e `.cursor/rules/` apenas apontam para cá. Vale para qualquer assistente de IA (Claude, ChatGPT/Codex, Gemini, Copilot, Cursor e outros) e para pessoas. Leia este arquivo inteiro antes de criar ou mudar qualquer coisa, e consulte os guias de `docs/ia/` indicados em cada etapa.

## O projeto

Site de aulas de Química do ensino médio do **Prof. Luel Maximiano**, da rede estadual do Espírito Santo (Sedu ES), publicado no GitHub Pages.

- **Público:** estudantes da 1ª, 2ª e 3ª série (14 a 18 anos), em escola pública. Muitos usam só o celular.
- **Uso em sala:** o professor projeta as aulas com projetor comum, às vezes sem internet.
- **Currículo:** Orientações Curriculares 2026 da Sedu ES, Química, Ensino Médio Diurno. Veja `docs/ia/06-curriculo.md`.
- **Idioma:** tudo em **português do Brasil**: textos, nomes de arquivos de conteúdo, comentários de código e mensagens de commit.

## Regras que nunca mudam

1. **Site estático puro:** HTML, CSS e JavaScript sem frameworks, sem build e sem instalação. Uma aula abre com dois cliques no arquivo, inclusive por `file://` e de um pendrive. Use só referências relativas.
2. **Tudo local:** nada de CDN, fontes ou scripts da internet nas páginas. KaTeX, mhchem e as fontes ficam em `assets/vendor/`. O teste reprova qualquer pedido externo.
3. **Três telas:** cada aula funciona no projetor (1280 × 720), no computador e no celular (390 px). No projetor, todo slide cabe sem rolar; no celular, a rolagem vertical é permitida e a navegação continua operável.
4. **Acessibilidade:** controles acessíveis por teclado, contraste, nomes acessíveis e indicação por texto sempre que a cor tiver significado (ácido e base, por exemplo). Todo SVG informativo tem título, e todo canvas tem nome acessível.
5. **Direitos autorais:** o repositório é público. Escreva textos, exercícios e ilustrações originais. Livros e apostilas servem só para conferir conteúdo e nível. Preserve as licenças das dependências.
6. **Nada de fotos de pessoas reais** e **nada de dados de alunos** (nomes, notas, informações pessoais) em lugar nenhum do repositório.
7. **Fatos conferidos:** fatos, números, dados de substâncias e códigos curriculares são verificados em fonte confiável e registrados em `docs/ia/fontes-<unidade>.md`. Em dúvida, escreva de forma mais geral ou deixe de fora.
8. **Química correta:** equações balanceadas, estados físicos quando importarem, fórmulas com `\ce{}` (mhchem). Confira toda conta rodando o cálculo, com unidades e vírgula decimal (`6,02 × 10^23`).
9. **Nomes de arquivo** em português, minúsculas, separados por hífens. Referências a `assets/` levam `?v=N` (veja `ferramentas/atualizar_versao.py`).
10. **Sempre visual e interativa (pedido do professor):** toda aula tem ilustrações, animações e mecanismos que melhorem o aprendizado. Cada conceito ganha pelo menos uma representação visual (figura SVG com setas e rótulos, animação em passos ou simulação), e a aula usa os recursos interativos disponíveis (previsão, perguntas com retorno, fragmentos, exemplos resolvidos em passos). Slide só com texto é exceção, quando nenhum desenho ajudaria. Toda figura segue as regras de cópia, de acessibilidade e de conteúdo correto.

## Padrões pedidos pelo professor

Condensam os pedidos feitos ao longo do projeto. Valem para tudo o que for criado ou alterado.

**Visual e animações**
- Toda definição tem uma demonstração visual, não só uma frase: a projeção de um vetor, as partículas de uma reação, a área sob um gráfico. Use setas, marcações (ângulos, tracejados, rótulos) e, quando ajudar, controles para o aluno mexer.
- Todo exemplo resolvido começa com um desenho da situação.
- As animações precisam parecer naturais e coerentes com o fenômeno (um disco de medidor gira mais rápido com mais potência, por exemplo). Nada de pulos, piscadas ou números tremendo: leituras com largura fixa, atualizadas só quando mudam.
- Textos coloridos dentro dos SVG devem aparecer com a própria cor; o CSS geral não pode sobrescrever o `fill` deles.

**Conteúdo**
- Todo tema mostra para que serve: aplicação, motivação ou problema real. Se a motivação não estiver clara, não publique; proponha ao professor primeiro.
- Confira a aplicabilidade dos exemplos: a situação precisa ser real e o modelo precisa valer nela.
- Nada de placeholders. Guia ou roteiro do professor, quadro e listas saem completos. O quadro para o caderno precisa bastar para estudar sem os slides: definições, fórmulas, desenho, exemplo resolvido, erros comuns e aplicações. Quando o tema permitir, inclua uma atividade experimental investigativa.
- Quando o pedido for "todos", faça o escopo inteiro e confira item por item antes de dizer que acabou.

**Materiais impressos**
- O cabeçalho das listas é geral, para qualquer escola e professor: Escola, Professor(a), Disciplina, Turma, Aluno(a), Data e Nota, em branco. Não traz nome de escola nem de professor, nem "Nº". Os códigos de habilidade não aparecem na lista; ficam no material do professor.
- O título da atividade cabe em uma linha.

**Site e navegação**
- O site público mostra só o nome do professor, sem o nome da escola, e sem etiquetas desnecessárias no topo.
- As escolhas são fáceis: cartões em grade, uma cor por tema ou área e o cartão inteiro clicável, não só o botão.
- O que ainda está em construção não ganha link público.
- Todo link para arquivo comum ou PDF leva `?v=N`. Depois de regerar materiais ou mudar CSS e JS, rode `ferramentas/atualizar_versao.py`, para o aluno não ver uma versão antiga guardada no navegador.
- Depois de mudar algo visual, confira nas capturas de tela (projetor e celular) antes de publicar.

## Estrutura

```
index.html                    página inicial: aulas e materiais por série (lê assets/data/)
planejamento.html             proposta curricular por série e trimestre
aulas/
  modelo-de-aula.html         modelo comentado para copiar
  1-serie/ 2-serie/ 3-serie/  as aulas (um arquivo .html por tema)
  fontes/                     anotações ou fontes de aulas montadas por script
atividades/<serie>/           PDFs dos materiais (ficha, roteiro com gabarito, lista)
materiais/fontes/             um script .py por aula que gera os PDFs (ReportLab)
assets/
  css/tema.css                paleta e tipografia (fonte única de cores)
  css/aula.css                visual comum das aulas
  css/<aula>.css              ajustes de uma aula específica
  css/site.css                página inicial; css/planejamento.css: planejamento
  js/aula.js                  motor dos slides, fragmentos, perguntas e fórmulas
  js/inicio.js                página inicial (abas por série, aulas e materiais)
  js/planejamento.js          página de planejamento
  js/sims/                    simulações reutilizáveis
  data/conteudos.js           currículo: série → trimestre → unidade → aula
  data/publicadas.js          aulas publicadas: endereço, duração e materiais
  img/ilustracoes/            ilustrações SVG no estilo do site
  vendor/katex/               KaTeX, mhchem e fontes (locais)
ferramentas/
  nova_aula.py                cria uma aula a partir do modelo, com caminhos certos
  testar_aula.py              teste automático das aulas (projetor, celular, offline)
  gerar_materiais.py          roda os scripts de materiais/fontes/ e gera os PDFs
  registrar_topico.py         liga aula e PDFs a uma aula do planejamento
  atualizar_versao.py         aumenta o ?v= dos links (evita cache antigo)
docs/ia/                      guias detalhados (leia conforme a tarefa)
```

## Pipeline para criar uma aula nova

Siga as etapas em ordem. O detalhe de cada uma está em `docs/ia/04-pipeline-aula.md`.

1. **Localizar o tema:** ache a aula em `assets/data/conteudos.js` e a abordagem sugerida em `docs/ia/planejamento-por-topico.md`. Pegue os códigos de habilidade em `docs/ia/06-curriculo.md` (nunca invente códigos).
2. **Planejar e dimensionar:** objetivo, pergunta de abertura, concepções alternativas a enfrentar e a figura ou simulação principal. Estime quantos períodos de 50 minutos são necessários (`docs/ia/01-didatica.md`, seção "Dimensionar"). Combine o plano com o professor.
3. **Criar o arquivo:** `python3 ferramentas/nova_aula.py <serie> <slug> "<Título>"` e escreva os slides usando os componentes de `docs/ia/03-componentes.md`.
4. **Ilustrar:** figuras em SVG e cores semânticas de `docs/ia/02-identidade-visual.md`.
5. **Produzir os materiais:** ficha do estudante e roteiro com gabarito (`docs/ia/05-materiais.md`), gerados com `python3 ferramentas/gerar_materiais.py <slug>`.
6. **Testar:** `python3 ferramentas/testar_aula.py aulas/<serie>/<slug>.html --fotos capturas` e olhe as capturas. Só siga com "RESULTADO: tudo certo".
7. **Revisar:** passe pela lista de `docs/ia/08-checklist-revisao.md` e registre as fontes em `docs/ia/fontes-<unidade>.md`.
8. **Publicar:** `python3 ferramentas/registrar_topico.py "<título da aula>" <serie> <slug>`, depois `python3 ferramentas/atualizar_versao.py` e o commit (`docs/ia/07-publicacao.md`).

## Duração e extensão dos temas

Uma aula não precisa caber em um único período de 50 minutos. Estime o tempo para observar, discutir, formalizar e praticar; não corte conceitos para atingir uma quantidade fixa de slides. Escolha entre uma sequência longa com pausas sugeridas e partes separadas quando houver objetivos ou pré-requisitos distintos. Indique a decisão na capa (`data-duracao-min` e `data-periodos` no `<main class="deck">`), no planejamento e nos materiais. O professor decide o ritmo e onde interromper. Cada slide continua obrigado a caber no projetor.

## Guias detalhados

| Arquivo | Quando ler |
| --- | --- |
| `docs/ia/01-didatica.md` | Antes de planejar qualquer aula |
| `docs/ia/02-identidade-visual.md` | Antes de desenhar, mudar cores ou criar ilustrações |
| `docs/ia/03-componentes.md` | Ao escrever slides, perguntas, fórmulas e simulações |
| `docs/ia/04-pipeline-aula.md` | Passo a passo completo de uma aula |
| `docs/ia/05-materiais.md` | Ao fazer fichas, roteiros, gabaritos e listas |
| `docs/ia/06-curriculo.md` | Para códigos de habilidade, textos, objetos de conhecimento, expectativas e ordem dos conteúdos |
| `docs/ia/07-publicacao.md` | Antes de publicar (cache, versões, commit) |
| `docs/ia/08-checklist-revisao.md` | Antes de dar uma tarefa por concluída |
| `docs/ia/planejamento-por-topico.md` | Abordagem, concepções alternativas e visual de cada unidade |

## Como trabalhar com o professor

- Mostre o resultado, não o processo. Ao terminar, diga em poucas linhas o que foi feito e onde está.
- Mostre ao professor o resultado de cada fase. Confirme com ele mudanças na estrutura do site, na identidade visual e na ordem dos conteúdos.
- Quando uma escolha for pedagógica e não óbvia, proponha e explique em uma frase.
- Com o professor, a conversa pode ser técnica; os slides e materiais são para estudantes do ensino médio.

## Publicação

O site é publicado pela branch `main` (GitHub Pages, raiz do repositório, com `.nojekyll`). Depois de validar a alteração, faça o commit e envie à `main` do repositório em que você está trabalhando; confirme que o GitHub Pages serviu a nova versão. Este repositório pode ser o original (`luelmax/Aulas`) ou um fork: num fork, para levar as mudanças ao original, abra um pull request. Use a autenticação disponível no GitHub CLI e só peça ajuda ao professor quando o GitHub exigir uma etapa de autenticação ou aprovação da conta. Detalhes em `docs/ia/07-publicacao.md`.
