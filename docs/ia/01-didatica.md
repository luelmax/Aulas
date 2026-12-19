# 01 · Didática

Cada aula parte de um fenômeno ou de uma pergunta que a turma tenta responder, e só depois chega ao modelo, à fórmula ou à equação química. A representação simbólica fecha a ideia, não a abre.

## Três níveis da Química

Toda explicação circula entre três níveis, e a aula deixa claro em qual deles está:

| Nível | O que mostra | Exemplo |
| --- | --- | --- |
| Macroscópico | O que se vê, mede ou sente | O papel de tornassol fica vermelho; a solução conduz corrente |
| Submicroscópico | Partículas, íons, moléculas, ligações | Íons \(\ce{H3O+}\) e \(\ce{Cl-}\) separados em água |
| Simbólico | Fórmulas, equações, gráficos | \(\ce{HCl + H2O -> H3O+ + Cl-}\) |

Sempre que uma equação aparecer, ligue-a a uma observação (macro) e a um desenho de partículas (submicro), com as mesmas cores para as mesmas espécies.

## Roteiro de uma aula de 50 minutos

| Etapa | Tempo | O que acontece | Slide típico |
| --- | --- | --- | --- |
| 1. Pergunta de abertura | 3 min | Situação real que gera dúvida (a "abertura" da aula em `conteudos.js`) | Capa + `.s-investigacao` com `.pista` |
| 2. Previsão da turma | 5 min | Cada estudante se compromete com uma resposta antes de ver | Pergunta (`.quiz`) |
| 3. Observação | 10 min | Experimento demonstrativo, simulação ou dados que confirmam ou derrubam a previsão | Simulação ou figura |
| 4. Modelo | 10 min | O porquê no nível das partículas, antes do símbolo | Cartões de comparação, figura de partículas |
| 5. Representação | 7 min | Fórmula ou equação como resumo do que já foi visto, cada símbolo ligado à figura | Equação com `\ce{}` |
| 6. Exemplo resolvido | 8 min | Passo a passo revelado por partes (`.frag`), unidades em cada linha | Exemplo |
| 7. Pergunta conceitual | 5 min | Votação, conversa em duplas e nova votação | Pergunta para a turma |
| 8. Síntese | 2 min | Uma frase e um esquema para o caderno | Síntese |

Um período tem em geral de 8 a 13 slides. Isso é referência de planejamento, não limite para o tema.

## Dimensionar: uma aula ou mais?

Antes de escrever, e de novo antes de publicar, estime quantos períodos o tema exige e confira se está **completo**.

**Pode exigir mais de um período se** qualquer um destes for verdade:

- a soma dos tempos abaixo passa de 50 minutos;
- tem mais de 13 slides;
- apresenta mais de duas ideias novas com representação simbólica (por exemplo, nomenclatura de ácidos e de bases já são duas);
- precisa de uma simulação longa e de uma atividade em grupo.

| Tipo de slide | Tempo de referência |
| --- | --- |
| Capa | 1 min |
| Pergunta de abertura, conceito simples, "muita gente pensa que" | 3 a 5 min |
| Simulação, demonstração ou análise de dados | 8 a 10 min |
| Exemplo resolvido | 6 a 8 min |
| Pergunta para a turma (votar, discutir, votar de novo) | 5 min |
| Atividade em grupo ou experimento | 15 min |
| Síntese | 2 min |

`ferramentas/testar_aula.py` mostra uma estimativa de duração. Acima de 60 minutos, ou com mais de 14 slides, o teste exige planejamento explícito: `data-duracao-min="150" data-periodos="3"` no `<main class="deck">` e, de preferência, slides de pausa (`.s-pausa`) entre os blocos. A estimativa é uma referência automática, não o tempo real da turma.

**Está completo se** cobre os tópicos da aula em `conteudos.js` e o que está na unidade em `planejamento-por-topico.md`. O que ficar de fora precisa ter destino (outra aula ou os materiais). Anote a cobertura num comentário no topo do HTML da aula.

**Quando dividir:** cada parte tem objetivos, retomada, previsão, síntese e pergunta próprias. Use `<slug>-parte-1.html`, `<slug>-parte-2.html` ou um HTML único com duração explícita e pausas. Reunir ou reordenar aulas do planejamento depende de autorização do professor.

## Princípios

- **Prever, observar, explicar:** a previsão errada é o melhor momento da aula. Volte à pergunta de abertura no fim e responda-a com o modelo.
- **Concepções alternativas na frente:** cada aula enfrenta de propósito os erros mais comuns da unidade (lista em `planejamento-por-topico.md`), com um slide "Muita gente pensa que…".
- **Representações ligadas:** a mesma espécie tem a mesma cor e o mesmo rótulo na figura, no texto e na equação (veja `02-identidade-visual.md`).
- **Uma ideia por slide:** texto curto na tela; a explicação longa é a fala do professor. Detalhes aparecem por partes.
- **Química do cotidiano capixaba** quando encaixar sem forçar: siderurgia e mineração, porto, celulose, tratamento de água, mangue, café e alimentos.
- **Segurança em primeiro lugar:** qualquer experimento indica equipamentos de proteção, quantidades pequenas e descarte; nunca proponha manipular substâncias perigosas fora do laboratório.
- **Diversidade:** ao contar a história da ciência, inclua contribuições de vários povos, de mulheres e de cientistas brasileiros, com fatos verificados.

## Linguagem dos slides

- Frases curtas, voz ativa, palavras do dia a dia. Termo técnico novo vem explicado na primeira vez.
- Títulos em forma de pergunta ou afirmação clara.
- Números com unidade e vírgula decimal; notação científica com ×.
- Nomes de substâncias acompanhados da fórmula na primeira vez (ácido clorídrico, \(\ce{HCl}\)).
- Nada de "como vimos", "é fácil ver que" ou "obviamente".

## Perguntas para a turma

- Alternativas plausíveis: cada errada representa um erro real de raciocínio, e a explicação diz qual erro leva a ela.
- Uma só correta, marcada com `data-correct`.
- A resposta revelada repete o texto da opção correta, para não depender da cor.
- Prefira perguntas conceituais a contas longas.

## Avaliação e materiais

Toda aula tem, no mínimo, ficha do estudante e roteiro com gabarito. Veja `05-materiais.md`.
