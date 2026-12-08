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
