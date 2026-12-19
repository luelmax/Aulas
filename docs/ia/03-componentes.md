# Componentes do modelo offline

Copie `aulas/modelo-de-aula.html` e ajuste os caminhos relativos quando mudar o nível da pasta. Mantenha cada tela em um `<section class="slide">` dentro de `<main class="deck">`. Use `aria-label` para identificar o assunto e um título visível. A capa pode usar a classe `s-cover`.

## Navegação e fragmentos

Adicione `.frag` a cada elemento que deve aparecer em uma etapa. O botão **Avançar** revela primeiro os fragmentos; **Voltar** abre o slide anterior completo. A URL usa uma numeração que começa em 1. `window.deck.show(i)` usa índices a partir de zero e abre o slide com todos os fragmentos visíveis, para revisão. As simulações podem escutar `slidechange` e `fragshown` em `document`. O `detail` contém o slide ativo ou o fragmento revelado, respectivamente.

## Perguntas

Use `.quiz` com botões `.opt` dentro de um grupo identificado por `aria-label` ou `aria-labelledby`. Marque a única alternativa certa com `data-correct`. Crie um botão `.reveal` ligado via `aria-controls` à `.answer`, inicialmente com `hidden`. Escreva a explicação incluindo o texto da opção correta, para que ela possa ser entendida sem depender da cor.

## Fórmulas

Use `\( … \)` para fórmulas no texto e `\[ … \]` para fórmulas destacadas. `\ce{Ca(OH)2}` usa a extensão mhchem para notação química. Em uma simulação, `window.tex(elemento, latex, alternativo)` aceita um texto alternativo para falhas do renderizador.

O KaTeX 0.19.1 veio da [distribuição oficial no npm](https://www.npmjs.com/package/katex/v/0.19.1), com sua [licença](../../assets/vendor/katex/LICENSE) e as [licenças e os créditos das fontes](../../assets/vendor/katex/FONTS-LICENSE). O pacote inclui os arquivos CSS, JS, auto-render, mhchem e as fontes usados pelo modelo. Preserve os avisos existentes ao atualizar.

## Simulações

| Arquivo | Ativação e controles | Modelo |
| --- | --- | --- |
| assets/js/sims/particulas-em-agua.js | Contêiner [data-particulas]; canvas [data-particulas-cena]; controles de amostra, quantidade e estado antes/em água. | Compara ionização de HCl, dissociação de NaOH e NaCl e dissolução molecular da sacarose. A leitura textual acompanha o canvas. |

## Recursos comuns das aulas

Todos estão em `assets/css/aula.css` e `assets/js/aula.js` (ou `assets/js/sims/passos.js`), prontos para qualquer aula.

- **Índice de slides:** criado automaticamente pelo motor (botão "Índice" e tecla `I`). Lista os slides pelo `aria-label` e separa as partes pelos slides de pausa.
- **Links por id:** dê `id="s-..."` ao slide e use `<a href="#s-...">`. O link continua certo quando slides entram ou saem; prefira isso a `#12`.
- **Partes na capa:** `<nav class="acoes-aula"><ol class="partes"><li><a href="#s-...">1 · Título <small>50 min</small></a></li>…</ol></nav>`.
- **Pausa entre períodos:** `<section class="slide s-pausa">` com `.retomada` (cartões de perguntas para abrir o próximo período). Não conta na estimativa de duração.
- **Previsão e retomada:** no começo, frases para a turma marcar C ou D; no fim, um slide que volta a elas com o veredito (`.previsoes`, na CSS da aula de ácidos e bases como exemplo).
- **"Muita gente pensa que…":** `<div class="mito"><div class="pensa"><span class="rotulo">Muita gente pensa que…</span>…</div><div class="verdade"><span class="rotulo">Na verdade</span>…</div></div>`.
- **Exemplo resolvido:** `<ol class="resolucao">` com cada passo em `<li class="frag"><span>…</span></li>`; o último pode usar `<span class="resultado">`.
- **Retorno do quiz:** ao revelar, a opção correta ganha "✓ correta" e a escolhida errada "✗ sua escolha" (texto, não só cor). Coloque `data-explica="…"` nas alternativas erradas para comentar o engano.
- **Figura em passos:** `<div class="anim" data-passos>` com um SVG `data-passos-figura` (o CSS reage a `svg[data-passo="n"]`), botões `data-passos-anterior/proximo/reiniciar`, contador, leitura `aria-live` e `<ol hidden data-passos-textos>` com o texto de cada passo. Inclua `assets/js/sims/passos.js`. Veja a ionização do HCl em `aulas/1-serie/acidos-e-bases-em-agua.html`.
- **Pergunta de saída:** um último `.quiz` individual, curto, que verifica o objetivo principal.

## Página inicial e dados

`index.html` (com `assets/js/inicio.js`) e `planejamento.html` leem `assets/data/conteudos.js` (o planejamento) e `assets/data/publicadas.js` (o que já foi publicado: endereço, duração e materiais). Não edite `publicadas.js` à mão: use `ferramentas/registrar_topico.py`. A chave de cada aula é o título exatamente como em `conteudos.js`.
