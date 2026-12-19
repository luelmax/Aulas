(() => {
  'use strict';

  const seletor = document.querySelector('#serie');
  const resumo = document.querySelector('#resumo');
  const painel = document.querySelector('#planejamento');

  function elemento(tag, texto, classe) {
    const item = document.createElement(tag);
    if (texto) item.textContent = texto;
    if (classe) item.className = classe;
    return item;
  }

  function rotular(rotulo, texto, classe) {
    const paragrafo = elemento('p', null, classe);
    paragrafo.append(elemento('strong', rotulo), ' ', texto);
    return paragrafo;
  }

  function montarAula(aula, ordem) {
    const item = elemento('details', null, 'plano-aula');
    const corpo = elemento('div', null, 'desdobramento');
    const topicos = elemento('ul');
    topicos.setAttribute('aria-label', 'Tópicos da aula');
    for (const topico of aula.topicos) topicos.append(elemento('li', topico));
    corpo.append(
      rotular('Abertura', aula.abertura, 'abertura-aula'),
      topicos,
      rotular('Verificação', aula.verificacao),
      rotular('Referência', `${aula.habilidades.join(' · ')} · p. ${aula.paginas.join(', ')}`, 'habilidades'),
    );

    const publicada = (window.PUBLICADAS || {})[aula.titulo];
    if (publicada) {
      const link = elemento('a', 'Abrir aula: ' + aula.titulo);
      link.href = publicada.url;
      const paragrafo = elemento('p');
      paragrafo.append(link);
      corpo.append(paragrafo);
    }

    item.append(elemento('summary', `${ordem}. ${aula.titulo}`), corpo);
    return item;
  }

  function exibirSerie() {
    const dados = window.CONTEUDOS.find(item => item.serie === Number(seletor.value));
    if (!dados) return;
    const fragmento = document.createDocumentFragment();
    let total = 0;
    for (const trimestre of dados.trimestres) {
      const secao = elemento('section', null, 'plano-trimestre');
      secao.id = `trimestre-${trimestre.numero}`;
      secao.append(elemento('h2', `${trimestre.numero}º trimestre`));
      let ordem = 0;
      for (const unidade of trimestre.unidades) {
        const grupo = elemento('div', null, 'plano-unidade');
        grupo.append(elemento('h3', unidade.titulo));
        for (const aula of unidade.aulas) grupo.append(montarAula(aula, ++ordem));
        secao.append(grupo);
      }
      total += ordem;
      fragmento.append(secao);
    }
    painel.replaceChildren(fragmento);
    resumo.textContent = `${total} aulas planejadas para a ${dados.serie}ª série.`;
  }

  seletor.addEventListener('change', exibirSerie);
  exibirSerie();
})();
