# 05 · Materiais

Cada aula publicada tem materiais em PDF em `atividades/<serie>/`, gerados por um script em `materiais/fontes/<slug>.py` (ReportLab). O PDF é o que se imprime e se envia; o script é o que se edita.

## Quais materiais

| Material | Arquivo | Para quem | Conteúdo |
| --- | --- | --- | --- |
| Ficha do estudante | `<slug>-ficha.pdf` | estudante | Pergunta de abertura, registro da previsão, espaços para observação, exercícios em ordem crescente |
| Roteiro com gabarito | `<slug>-roteiro-gabarito.pdf` | professor | Sequência dos slides com tempo, condução sugerida, respostas e critérios |
| Lista de exercícios (opcional) | `<slug>-lista.pdf` | estudante | Questões contextualizadas, de objetivas a discursivas |

O nome do arquivo termina sempre com o tipo do material, porque `ferramentas/registrar_topico.py` encontra os PDFs por `atividades/<serie>/<slug>-*.pdf` e usa esse final como nome do link ("ficha" → "Ficha do estudante", "roteiro-gabarito" → "Roteiro com gabarito", "lista" → "Lista de exercícios", "gabarito" → "Gabarito").

## Como escrever o script

Copie `materiais/fontes/acidos-e-bases-em-agua.py`, troque `TITULO`, `SLUG` e `DESTINO` e reescreva as funções de conteúdo. Mantenha:

- as cores de `assets/css/tema.css` (verde de navegação, violeta de investigação, terracota para ácido e azul para base);
- fórmulas químicas com subscritos e sobrescritos (`H<sub>2</sub>O`, `OH<super>−</super>`), usando o sinal de menos verdadeiro (−) e a seta (→);
- espaço suficiente para a resposta à mão;
- o rodapé com o nome da aula e a página.

Rode `python3 ferramentas/gerar_materiais.py <slug>` (ou sem argumentos, para todos) e abra os PDFs para conferir.

## Regras

- **Cabeçalho geral:** campos em branco para nome, turma e data; nenhum dado de estudante no repositório.
- **Questões originais**, contextualizadas e em ordem crescente de dificuldade. Nada copiado de livros, apostilas, vestibulares ou sites.
- **Gabarito calculado por código:** toda conta (massa molar, mol, concentração, rendimento) é feita no script ou conferida rodando o cálculo, com unidades e vírgula decimal.
- **Experimentos** com lista de materiais simples, cuidados de segurança, descarte e alternativa sem laboratório.
- **Coerência com a aula:** mesma notação, mesmas cores para as mesmas espécies, mesmo vocabulário.
