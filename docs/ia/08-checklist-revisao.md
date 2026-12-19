# 08 · Checklist de revisão

Antes de dar uma aula por pronta, confira cada item.

## Conteúdo
- [ ] Química correta: equações balanceadas, cargas e estados físicos conferidos, fórmulas com `\ce{}`.
- [ ] Toda conta conferida rodando o cálculo; unidades em todas as grandezas; vírgula decimal; notação científica com ×.
- [ ] Fatos, dados de substâncias e informações históricas verificados e registrados em `docs/ia/fontes-<unidade>.md`.
- [ ] Códigos de habilidade da série e do trimestre certos (`06-curriculo.md`).
- [ ] Pelo menos duas concepções alternativas enfrentadas.
- [ ] Texto, questões e ilustrações originais.

## Didática
- [ ] Abre com a pergunta de abertura e uma previsão da turma; volta a ela no fim.
- [ ] Liga os três níveis: observação, partículas e símbolos.
- [ ] Duração estimada realista e explícita; temas extensos com partes ou pausas.
- [ ] Cobre os tópicos da aula em `conteudos.js`, ou diz para onde foi o que ficou de fora.
- [ ] Exemplo resolvido em passos curtos; pergunta conceitual com alternativas que representam erros reais; síntese para o caderno.
- [ ] Experimentos com segurança, quantidades pequenas, descarte e alternativa sem laboratório.

## Visual e acessibilidade
- [ ] Cores semânticas de `02-identidade-visual.md`, sempre com o nome ou a fórmula junto.
- [ ] Nenhum slide rola no projetor; nada cortado no celular.
- [ ] Todo SVG informativo com título; canvas com nome acessível; imagens decorativas escondidas de leitores de tela.
- [ ] Navegação por teclado funcionando; foco visível.
- [ ] Nenhuma foto de pessoa real.

## Técnico
- [ ] `ferramentas/testar_aula.py` com "RESULTADO: tudo certo".
- [ ] Nenhum recurso da internet.
- [ ] Materiais gerados com `ferramentas/gerar_materiais.py` e conferidos no PDF.
- [ ] Aula registrada com `ferramentas/registrar_topico.py`; versões `?v=` atualizadas.

## Recursos essenciais da aula

- [ ] Previsão da turma no começo e retomada dela (e da pergunta de abertura) no fim.
- [ ] Slides de pausa (`.s-pausa`) com perguntas de retomada entre os períodos, e partes linkadas na capa.
- [ ] Pelo menos um "Muita gente pensa que…" para as concepções alternativas do tópico.
- [ ] Exemplo resolvido em passos (`.resolucao` com `.frag`) antes dos exercícios.
- [ ] Figura em passos ou simulação mostrando o nível submicroscópico.
- [ ] Alternativas erradas dos quizzes com `data-explica`, e uma pergunta de saída individual.

## Visual e interatividade (regra 10 do AGENTS.md)

- [ ] Todo conceito tem figura, animação em passos ou simulação; nenhum slide ficou só com texto quando um desenho ajudaria.
- [ ] A aula usa os mecanismos interativos disponíveis: previsão da turma, perguntas com retorno, fragmentos e exemplos resolvidos em passos.
- [ ] Figuras com rótulos legíveis no projetor, título acessível e as cores fixas do site.
- [ ] Passou pela seção "Padrões pedidos pelo professor" do AGENTS.md (definições visuais, desenho nos exemplos, motivação, materiais completos, cabeçalho geral, `?v=`).
