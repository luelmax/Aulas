#!/usr/bin/env python3
"""Monta aulas/1-serie/modelos-atomicos-e-evidencias.html.

As figuras que dependem de cálculo (espiral, nuvem eletrônica, níveis de energia,
espectro) são geradas aqui; o resto é HTML escrito à mão. Rode:
  python3 aulas/fontes/modelos-atomicos-e-evidencias.py
"""
import math
import pathlib
import random

RAIZ = pathlib.Path(__file__).resolve().parents[2]
DESTINO = RAIZ / 'aulas' / '1-serie' / 'modelos-atomicos-e-evidencias.html'
import re
V = int(re.search(r'\?v=(\d+)', (RAIZ / 'index.html').read_text(encoding='utf-8')).group(1))  # mesma versão do site


def num(x, casas=2):
    return f'{x:.{casas}f}'.replace('.', ',')


# ---------- figuras calculadas ----------

def espiral(cx=230, cy=110, voltas=3, r0=100, r1=9, pontos=90):
    pts = []
    for i in range(pontos + 1):
        t = i / pontos
        a = t * voltas * 2 * math.pi
        r = r0 * (1 - t) + r1 * t
        pts.append(f'{cx + r * math.cos(a):.1f} {cy + 0.8 * r * math.sin(a):.1f}')
    return 'M' + ' L'.join(pts)


def nuvem(cx=50, cy=50, n=70, sigma=15, raio=38, semente=4):
    random.seed(semente)
    pts = []
    while len(pts) < n:
        x, y = random.gauss(0, sigma), random.gauss(0, sigma)
        if x * x + y * y < raio * raio:
            pts.append(f'<circle cx="{cx + x:.1f}" cy="{cy + y:.1f}" r="1.7"/>')
    return ''.join(pts)


ARCOIRIS = [(380, '#6a00a8'), (420, '#3b2bff'), (460, '#0062ff'), (490, '#00b8ff'),
            (515, '#00d860'), (555, '#b8f000'), (580, '#ffe000'), (605, '#ff8a00'),
            (640, '#ff2a00'), (700, '#a00000')]
LINHAS_H = [(410, '#8b2be2'), (434, '#4a3dff'), (486, '#00c2ff'), (656, '#ff2a1a')]


def x_lambda(l, largura=520, x0=60):
    return x0 + (l - 380) / 320 * largura


def espectros():
    stops = ''.join(f'<stop offset="{(l - 380) / 320:.3f}" stop-color="{c}"/>' for l, c in ARCOIRIS)
    linhas = ''.join(f'<rect x="{x_lambda(l) - 2.5:.1f}" y="118" width="5" height="42" fill="{c}"/>' for l, c in LINHAS_H)
    rotulos = ''.join(f'<text class="t-p t-c" x="{x_lambda(l):.1f}" y="178">{l} nm</text>' for l, _ in LINHAS_H if l != 434)
    rotulos += f'<text class="t-p t-c" x="{x_lambda(434):.1f}" y="196">434 nm</text>'
    marcas = ''.join(f'<text class="t-p t-c" x="{x_lambda(l):.1f}" y="84">{l} nm</text>' for l in (400, 500, 600, 700))
    return f'''<svg class="fig" viewBox="0 0 640 200" role="img" aria-labelledby="esp-t" style="max-height: 34vh">
            <title id="esp-t">Espectro contínuo de uma lâmpada incandescente, com todas as cores, e espectro de linhas do hidrogênio, com quatro linhas visíveis em 410, 434, 486 e 656 nanômetros</title>
            <defs><linearGradient id="arco" x1="0" x2="1">{stops}</linearGradient></defs>
            <text class="t" x="60" y="18">Lâmpada incandescente: espectro contínuo</text>
            <rect x="60" y="26" width="520" height="38" rx="4" fill="url(#arco)"/>
            {marcas}
            <text class="t" x="60" y="110">Hidrogênio excitado: espectro de linhas</text>
            <rect x="60" y="118" width="520" height="42" rx="4" fill="#0f1514"/>
            {linhas}{rotulos}
          </svg>'''


def niveis():
    # Escada de níveis SEM ESCALA (posições escolhidas para leitura); energias reais no rótulo.
    ys = {1: 300, 2: 190, 3: 120, 4: 70}
    partes = []
    for n, y in ys.items():
        e = -13.6 / n ** 2
        partes.append(f'<line class="nivel" x1="30" x2="170" y1="{y}" y2="{y}"/>'
                      f'<text class="t-p" x="178" y="{y + 5}">n = {n} · {num(e)} eV</text>')
    onda = ' '.join(f'{86 + i * 2:.1f},{155 + 7 * math.sin(i / 2.5):.1f}' for i in range(0, 46))
    return f'''<svg class="fig niveis fig-quadro" viewBox="0 0 330 330" role="img" aria-labelledby="niv-t">
              <title id="niv-t">Níveis de energia do hidrogênio, sem escala. O elétron desce do nível 4 para o nível 2 e sai uma onda de luz azul-esverdeada</title>
              <text class="t-p" x="30" y="40">níveis 5, 6… mais acima</text>
              {''.join(partes)}
              <circle cx="80" cy="70" r="8" class="eletron"/>
              <line x1="80" x2="80" y1="80" y2="180" stroke="#192d2a" stroke-width="3" marker-end="url(#seta)"/>
              <polyline points="{onda}" fill="none" stroke="#00b4e6" stroke-width="3.5" stroke-linecap="round" marker-end="url(#seta)"/>
              <text class="t" x="186" y="160" fill="#006f8f">luz 486 nm</text>
              <text class="t-p" x="30" y="322">nível fundamental</text>
            </svg>'''


ESP = espiral()
NUVEM = nuvem()

# ---------- símbolos dos modelos ----------
SIMBOLOS = f'''
    <symbol id="m-dalton" viewBox="0 0 100 100"><defs><radialGradient id="g-dalton" cx=".35" cy=".35"><stop offset="0" stop-color="#e9dcc8"/><stop offset="1" stop-color="#9c8467"/></radialGradient></defs><circle cx="50" cy="50" r="40" fill="url(#g-dalton)" stroke="#4a3d2e" stroke-width="2.5"/></symbol>
    <symbol id="m-thomson" viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" fill="#f6cfae" stroke="#8a5a00" stroke-width="2.5"/><g fill="#174d7a">{''.join(f'<circle cx="{50 + r * math.cos(a):.1f}" cy="{50 + r * math.sin(a):.1f}" r="5"/>' for r, a in [(22, 0.3), (22, 1.9), (22, 3.4), (22, 5.0), (8, 4.2), (30, 2.7), (30, 5.8), (27, 1.1)])}</g><g fill="#fff" font-size="9" font-weight="800" text-anchor="middle" font-family="system-ui">{''.join(f'<text x="{50 + r * math.cos(a):.1f}" y="{50 + r * math.sin(a) + 3:.1f}">−</text>' for r, a in [(22, 0.3), (22, 1.9), (22, 3.4), (22, 5.0), (8, 4.2), (30, 2.7), (30, 5.8), (27, 1.1)])}</g></symbol>
    <symbol id="m-rutherford" viewBox="0 0 100 100"><g fill="none" stroke="#833829" stroke-width="1.8"><ellipse cx="50" cy="50" rx="42" ry="16"/><ellipse cx="50" cy="50" rx="42" ry="16" transform="rotate(60 50 50)"/><ellipse cx="50" cy="50" rx="42" ry="16" transform="rotate(-60 50 50)"/></g><circle cx="50" cy="50" r="5" fill="#b5442c"/><g fill="#174d7a"><circle cx="92" cy="50" r="4.5"/><circle cx="29" cy="14" r="4.5"/><circle cx="29" cy="86" r="4.5"/></g></symbol>
    <symbol id="m-bohr" viewBox="0 0 100 100"><g fill="none" stroke="#174d7a" stroke-width="1.8"><circle cx="50" cy="50" r="18"/><circle cx="50" cy="50" r="30"/><circle cx="50" cy="50" r="42"/></g><circle cx="50" cy="50" r="6" fill="#b5442c"/><g fill="#174d7a"><circle cx="68" cy="50" r="4.5"/><circle cx="50" cy="20" r="4.5"/><circle cx="20.3" cy="56" r="4.5"/><circle cx="80" cy="80" r="0"/><circle cx="79.7" cy="56" r="4.5"/></g></symbol>
    <symbol id="m-atual" viewBox="0 0 100 100"><g fill="#563293" opacity=".75">{NUVEM}</g><circle cx="50" cy="50" r="4.5" fill="#b5442c"/></symbol>'''

HTML = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Modelos atômicos e evidências · Aulas de Química</title>
  <!--
    PLANEJAMENTO (Modelos atômicos e evidências)
    Aula em conteudos.js: 1ª série, 1º trimestre, Estrutura atômica e tabela periódica.
    Habilidade: EM13CNT201QUI/ES (OC 2026, p. 15).
    Objetivos: relacionar cada modelo (Dalton, Thomson, Rutherford, Bohr) à evidência que o motivou;
      interpretar raios catódicos, gota de óleo, espalhamento alfa e espectro do hidrogênio.
    Pergunta de abertura: como saber o que há numa caixa que não pode ser aberta?
    Concepções alternativas: átomo = sistema solar real; modelo substituído = errado e descartado;
      modelos vieram de "fotos" do átomo.
    Figuras e simulações: rearranjo de átomos (passos), ampola de Crookes (passos), Millikan, simulação de
      espalhamento (Thomson × Rutherford), colapso clássico, simulação de Bohr com espectro.
    Duração: 3 períodos de 50 min com duas pausas.
    Cobertura: Z, A, isótopos e distribuição eletrônica ficam para as aulas seguintes da unidade.
  -->
  <link rel="stylesheet" href="../../assets/vendor/katex/katex.min.css?v={V}">
  <link rel="stylesheet" href="../../assets/css/tema.css?v={V}">
  <link rel="stylesheet" href="../../assets/css/aula.css?v={V}">
  <link rel="stylesheet" href="../../assets/css/modelos-atomicos-e-evidencias.css?v={V}">
  <script defer src="../../assets/vendor/katex/katex.min.js?v={V}"></script>
  <script defer src="../../assets/vendor/katex/mhchem.min.js?v={V}"></script>
  <script defer src="../../assets/vendor/katex/auto-render.min.js?v={V}"></script>
  <script defer src="../../assets/js/aula.js?v={V}"></script>
  <script defer src="../../assets/js/sims/passos.js?v={V}"></script>
  <script defer src="../../assets/js/sims/espalhamento.js?v={V}"></script>
  <script defer src="../../assets/js/sims/bohr.js?v={V}"></script>
</head>
<body>
  <svg class="figuras-definicoes" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" width="0" height="0"><defs>{SIMBOLOS}
    <marker id="seta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#192d2a"/></marker>
    <marker id="seta-v" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#563293"/></marker>
    <marker id="seta-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#b5442c"/></marker>
  </defs></svg>

  <main class="deck deck-modelos" aria-label="Aula Modelos atômicos e evidências" data-duracao-min="150" data-periodos="3">

    <section class="slide s-cover" aria-label="Capa">
      <div class="slide-inner capa-modelos">
        <div>
          <p class="contexto">Química · 1ª série · 1º trimestre</p>
          <h1>Modelos atômicos</h1>
          <p class="subtitulo">Como enxergar o que ninguém consegue ver?</p>
          <p class="credito">Prof. Luel Maximiano · Sedu ES</p>
          <p class="nota">3 períodos sugeridos de 50 min · EM13CNT201QUI/ES</p>
        </div>
        <svg viewBox="0 0 320 210" role="img" aria-labelledby="capa-t">
          <title id="capa-t">Quatro desenhos de modelos atômicos lado a lado: esfera maciça, esfera com elétrons espalhados, núcleo com órbitas e núcleo com níveis</title>
          <use href="#m-dalton" x="0" y="0" width="150" height="100"/>
          <use href="#m-thomson" x="160" y="0" width="150" height="100"/>
          <use href="#m-rutherford" x="0" y="108" width="150" height="100"/>
          <use href="#m-bohr" x="160" y="108" width="150" height="100"/>
        </svg>
        <nav class="acoes-aula" aria-label="Partes da aula">
          <ol class="partes">
            <li><a href="#s-pergunta">1 · Dalton e Thomson <small>50 min</small></a></li>
            <li><a href="#s-parte-2">2 · Rutherford <small>50 min</small></a></li>
            <li><a href="#s-parte-3">3 · Bohr e espectros <small>50 min</small></a></li>
            <li><a href="#s-exercicios">Exercícios</a></li>
            <li><a href="#s-sintese">Síntese</a></li>
          </ol>
        </nav>
      </div>
    </section>

    <section class="slide s-investigacao" id="s-pergunta" aria-label="Pergunta investigativa">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <p class="contexto">Para começar</p>
          <h2>O que há dentro desta caixa?</h2>
          <p>A caixa está lacrada e não pode ser aberta. Vocês podem sacudir, inclinar, pesar e ouvir.</p>
          <p class="pista">Que pistas vocês usariam? Que conclusão dá para tirar, e qual nunca dá para ter certeza?</p>
        </div>
        <svg class="fig fig-caixa" viewBox="0 0 320 240" role="img" aria-labelledby="caixa-t">
          <title id="caixa-t">Caixa fechada com um ponto de interrogação. Setas indicam sacudir, inclinar, ouvir e pesar</title>
          <path d="M70 90 160 60 250 90 160 120Z" fill="#dcefe6" stroke="#192d2a" stroke-width="3"/>
          <path d="M70 90v90l90 30V120Z" fill="#c4dccf" stroke="#192d2a" stroke-width="3"/>
          <path d="M250 90v90l-90 30V120Z" fill="#a9c8b9" stroke="#192d2a" stroke-width="3"/>
          <text x="113" y="172" font-size="46" font-weight="800" fill="#563293" text-anchor="middle">?</text>
          <path d="M40 60q-14 20 0 40M28 52q-22 28 0 56" fill="none" stroke="#563293" stroke-width="3" stroke-linecap="round"/>
          <path d="M280 60q14 20 0 40M292 52q22 28 0 56" fill="none" stroke="#563293" stroke-width="3" stroke-linecap="round"/>
          <text class="t-p t-c" x="34" y="138">ouvir</text><text class="t-p t-c" x="286" y="138">sacudir</text>
          <text class="t-p t-c" x="160" y="22">inclinar · pesar · rolar bolinhas</text>
        </svg>
      </div>
    </section>

    <section class="slide s-investigacao" id="s-previsao" aria-label="Previsão da turma">
      <div class="slide-inner">
        <p class="contexto">Antes de começar · 3 min</p>
        <h2>Concorda ou discorda?</h2>
        <ol class="previsoes">
          <li><strong>1.</strong> O átomo é um Sistema Solar em miniatura, de verdade.</li>
          <li><strong>2.</strong> Quando um modelo atômico é substituído, é porque estava todo errado.</li>
          <li><strong>3.</strong> Os modelos atômicos foram desenhados a partir de fotos do átomo.</li>
        </ol>
        <p class="pista">Anote no caderno <strong>C</strong> (concordo) ou <strong>D</strong> (discordo) para cada frase. Vamos voltar a elas no fim da aula.</p>
      </div>
    </section>

    <section class="slide" aria-label="Objetivos da aula">
      <div class="slide-inner">
        <h2>O que vamos aprender?</h2>
        <div class="modelos-grade">
          <article class="cartao modelo modelo-dalton"><svg class="fig" viewBox="0 0 100 70" role="img"><title>Modelo de Dalton</title><use href="#m-dalton" x="15" y="0" width="70" height="70"/></svg><h3>Dalton</h3><p>Massas nas reações</p></article>
          <article class="cartao modelo modelo-thomson"><svg class="fig" viewBox="0 0 100 70" role="img"><title>Modelo de Thomson</title><use href="#m-thomson" x="15" y="0" width="70" height="70"/></svg><h3>Thomson</h3><p>Raios catódicos</p></article>
          <article class="cartao modelo modelo-rutherford"><svg class="fig" viewBox="0 0 100 70" role="img"><title>Modelo de Rutherford</title><use href="#m-rutherford" x="15" y="0" width="70" height="70"/></svg><h3>Rutherford</h3><p>Partículas alfa</p></article>
          <article class="cartao modelo modelo-bohr"><svg class="fig" viewBox="0 0 100 70" role="img"><title>Modelo de Bohr</title><use href="#m-bohr" x="15" y="0" width="70" height="70"/></svg><h3>Bohr</h3><p>Cores da luz</p></article>
        </div>
        <p>Para cada modelo: <strong>que evidência</strong> o motivou, <strong>o que ele explica</strong> e <strong>o que deixou sem explicação</strong>.</p>
      </div>
    </section>

    <section class="slide" aria-label="O que é um modelo">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <h2>O que é um modelo científico?</h2>
          <p>É uma representação simplificada que <strong>explica as evidências</strong> conhecidas e permite <strong>fazer previsões</strong>.</p>
          <p class="frag">Quando uma evidência nova não cabe no modelo, ele é <strong>ajustado ou substituído</strong>. O que ele explicava bem continua valendo.</p>
          <p class="frag nota-curta">Ninguém viu o interior do átomo como vemos uma maçã: tudo o que sabemos vem de experimentos indiretos, como sacudir a caixa.</p>
        </div>
        <svg class="fig fig-quadro" viewBox="0 0 320 260" role="img" aria-labelledby="ciclo-t">
          <title id="ciclo-t">Ciclo: evidências levam a um modelo, o modelo faz previsões, as previsões são testadas e o teste gera novas evidências</title>
          <g font-family="system-ui" font-size="16" font-weight="700" text-anchor="middle">
            <rect x="105" y="14" width="110" height="40" rx="10" fill="#dcefe6" stroke="#1b5d50" stroke-width="2"/><text x="160" y="39" fill="#1b5d50">Evidências</text>
            <rect x="215" y="110" width="96" height="40" rx="10" fill="#fff" stroke="#192d2a" stroke-width="2"/><text x="263" y="135" fill="#192d2a">Modelo</text>
            <rect x="105" y="206" width="110" height="40" rx="10" fill="#f2edff" stroke="#563293" stroke-width="2"/><text x="160" y="231" fill="#563293">Previsão</text>
            <rect x="9" y="110" width="96" height="40" rx="10" fill="#fff" stroke="#192d2a" stroke-width="2"/><text x="57" y="135" fill="#192d2a">Teste</text>
          </g>
          <g fill="none" stroke="#192d2a" stroke-width="2.5" marker-end="url(#seta)">
            <path d="M218 44q40 20 46 60"/><path d="M262 156q-6 40 -42 56"/><path d="M102 216q-40 -16 -46 -58"/><path d="M58 104q6 -40 44 -58"/>
          </g>
        </svg>
      </div>
    </section>

    <section class="slide" aria-label="Ideias antigas sobre o átomo">
      <div class="slide-inner">
        <h2>Uma ideia muito antiga: dá para dividir para sempre?</h2>
        <svg class="fig" viewBox="0 0 640 110" role="img" aria-labelledby="corte-t">
          <title id="corte-t">Uma barra é cortada ao meio várias vezes, ficando cada vez menor, até sobrar um pedaço que não se divide mais</title>
          <g fill="#c4dccf" stroke="#192d2a" stroke-width="2">
            <rect x="10" y="40" width="200" height="34" rx="4"/><rect x="250" y="40" width="98" height="34" rx="4"/><rect x="388" y="40" width="48" height="34" rx="4"/><rect x="476" y="40" width="23" height="34" rx="4"/><rect x="540" y="44" width="11" height="26" rx="3"/>
          </g>
          <g stroke="#563293" stroke-width="2.5" stroke-dasharray="5 4"><path d="M110 30v54M299 30v54M412 30v54M487 30v54"/></g>
          <g fill="none" stroke="#192d2a" stroke-width="2" marker-end="url(#seta)"><path d="M214 57h30M352 57h30M440 57h30M503 57h31"/></g>
          <circle cx="610" cy="57" r="8" fill="#9c8467" stroke="#192d2a" stroke-width="2"/><path d="M558 57h40" stroke="#192d2a" stroke-width="2" stroke-dasharray="3 4"/>
          <text class="t-p t-c" x="610" y="98">indivisível?</text>
        </svg>
        <div class="comparacao">
          <article class="cartao"><h3>Grécia antiga</h3><p>Leucipo e Demócrito (século V a.C.) imaginaram partículas indivisíveis, os <strong>átomos</strong>, movendo-se no vazio.</p></article>
          <article class="cartao"><h3>Índia antiga</h3><p>A escola Vaisheshika, atribuída a Kanada (data incerta, entre os séculos VI e II a.C.), propôs partículas eternas e indivisíveis, os <strong>paramanu</strong>.</p></article>
        </div>
        <p class="pista frag">Eram ideias <strong>filosóficas</strong>, sem experimentos. O modelo científico só aparece quando há medidas para explicar.</p>
      </div>
    </section>

    <section class="slide" aria-label="Evidências de Dalton">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <p class="contexto">Evidência · séculos XVIII e XIX</p>
          <h2>As massas nas reações seguem regras</h2>
          <p><strong>Conservação da massa</strong> (Lavoisier): num sistema fechado, a massa total antes e depois da reação é a mesma.</p>
          <p class="frag"><strong>Proporções definidas</strong> (Proust): uma substância tem sempre a mesma proporção em massa. Na água, cerca de <strong>1 g de hidrogênio para 8 g de oxigênio</strong>, de qualquer origem.</p>
          <p class="frag pista">Por que a natureza seria tão "certinha"? Dalton propôs: porque a matéria é feita de átomos que só se <strong>rearranjam</strong>.</p>
        </div>
        <svg class="fig fig-quadro" viewBox="0 0 320 230" role="img" aria-labelledby="bal-t">
          <title id="bal-t">Balança em equilíbrio: frasco fechado antes da reação com 120 gramas e o mesmo frasco depois da reação também com 120 gramas</title>
          <path d="M160 40v150M100 200h120" stroke="#192d2a" stroke-width="5" stroke-linecap="round"/>
          <path d="M40 60h240" stroke="#192d2a" stroke-width="5" stroke-linecap="round"/>
          <path d="M60 60 40 120h60ZM260 60l-20 60h60Z" fill="none" stroke="#192d2a" stroke-width="2"/>
          <path d="M30 120h80M230 120h80" stroke="#192d2a" stroke-width="4" stroke-linecap="round"/>
          <g stroke="#192d2a" stroke-width="2.5"><path d="M58 117V95c0-8-8-10-8-18V70h20v7c0 8-8 10-8 18v22" fill="#cfe7ff"/><path d="M258 117V95c0-8-8-10-8-18V70h20v7c0 8-8 10-8 18v22" fill="#cfe7ff"/></g>
          <circle cx="54" cy="104" r="3" fill="#b5442c"/><circle cx="62" cy="108" r="3" fill="#b5442c"/><circle cx="258" cy="106" r="4" fill="#563293"/>
          <text class="t t-c" x="70" y="148">antes</text><text class="t t-c" x="270" y="148">depois</text>
          <text class="t-p t-c" x="70" y="168">120 g</text><text class="t-p t-c" x="270" y="168">120 g</text>
          <text class="t-p t-c" x="160" y="222">sistema fechado: nada entra, nada sai</text>
        </svg>
      </div>
    </section>

    <section class="slide" aria-label="Reação como rearranjo de átomos">
      <div class="slide-inner">
        <h2>Na reação, os átomos só trocam de parceiro</h2>
        <div class="anim" data-passos>
          <svg class="fig rearranjo" data-passos-figura viewBox="0 0 640 220" role="img" aria-labelledby="rea-t">
            <title id="rea-t">Formação de água em três passos: duas moléculas de hidrogênio e uma de oxigênio se separam em átomos, que se recombinam em duas moléculas de água. Antes e depois há 4 átomos de hidrogênio e 2 de oxigênio</title>
            <g class="lig antes"><line x1="90" y1="70" x2="130" y2="70"/><line x1="90" y1="150" x2="130" y2="150"/><line x1="230" y1="104" x2="280" y2="104"/><line x1="230" y1="116" x2="280" y2="116"/></g>
            <g class="lig depois"><line x1="450" y1="90" x2="422" y2="124"/><line x1="450" y1="90" x2="478" y2="124"/><line x1="565" y1="90" x2="537" y2="124"/><line x1="565" y1="90" x2="593" y2="124"/></g>
            <text x="338" y="122" font-size="34" text-anchor="middle" fill="#192d2a">→</text>
            <g class="at H" style="--p0: translate(90px, 70px); --p1: translate(60px, 50px); --p2: translate(422px, 124px)"><circle r="17"/><text>H</text></g>
            <g class="at H" style="--p0: translate(130px, 70px); --p1: translate(140px, 50px); --p2: translate(478px, 124px)"><circle r="17"/><text>H</text></g>
            <g class="at H" style="--p0: translate(90px, 150px); --p1: translate(60px, 170px); --p2: translate(537px, 124px)"><circle r="17"/><text>H</text></g>
            <g class="at H" style="--p0: translate(130px, 150px); --p1: translate(140px, 170px); --p2: translate(593px, 124px)"><circle r="17"/><text>H</text></g>
            <g class="at O" style="--p0: translate(230px, 110px); --p1: translate(220px, 60px); --p2: translate(450px, 90px)"><circle r="24"/><text>O</text></g>
            <g class="at O" style="--p0: translate(280px, 110px); --p1: translate(240px, 160px); --p2: translate(565px, 90px)"><circle r="24"/><text>O</text></g>
            <text class="t t-c rot rot-0" x="320" y="208">2 H₂ + O₂ → antes: 4 H e 2 O</text>
            <text class="t t-c rot rot-1" x="320" y="208">As ligações se rompem: os mesmos 6 átomos</text>
            <text class="t t-c rot rot-2" x="320" y="208">2 H₂O → depois: 4 H e 2 O, em novos arranjos</text>
          </svg>
          <div class="anim-ctr">
            <button type="button" data-passos-anterior>← Passo anterior</button>
            <span data-passos-contador></span>
            <button type="button" class="reveal" data-passos-proximo>Próximo passo →</button>
            <button type="button" data-passos-reiniciar>Recomeçar</button>
          </div>
          <p class="anim-leitura" data-passos-leitura aria-live="polite"></p>
          <ol hidden data-passos-textos>
            <li>Reagentes: duas moléculas de hidrogênio e uma de oxigênio. Contem os átomos: 4 H e 2 O.</li>
            <li>As ligações se rompem. Nenhum átomo some e nenhum aparece.</li>
            <li>Os átomos se recombinam em duas moléculas de água: ainda 4 H e 2 O. <strong>Mesmos átomos, mesma massa</strong>: é a conservação da massa explicada.</li>
          </ol>
        </div>
      </div>
    </section>

    <section class="slide" aria-label="Modelo de Dalton">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <p class="contexto">Modelo de Dalton · 1808</p>
          <h2>Átomo: uma esfera maciça e indivisível</h2>
          <p>Átomos de um mesmo elemento são iguais entre si; de elementos diferentes, têm massas diferentes. Nas reações, combinam-se em proporções de números inteiros.</p>
          <div class="explica-nao">
            <div class="sim"><strong>Explica</strong>conservação da massa e proporções fixas.</div>
            <div class="nao frag"><strong>Não explica</strong>a eletricidade da matéria: atritar um pente atrai papel. De onde vem a carga?</div>
          </div>
        </div>
        <svg class="fig" viewBox="0 0 260 200" role="img" aria-labelledby="dal-t">
          <title id="dal-t">Átomos como bolas maciças: bolas de um elemento todas iguais e bolas de outro elemento maiores</title>
          <use href="#m-dalton" x="20" y="20" width="70" height="70"/><use href="#m-dalton" x="95" y="20" width="70" height="70"/><use href="#m-dalton" x="170" y="20" width="70" height="70"/>
          <g><circle cx="65" cy="150" r="22" fill="#fff" stroke="#192d2a" stroke-width="2.5"/><circle cx="130" cy="150" r="22" fill="#fff" stroke="#192d2a" stroke-width="2.5"/><circle cx="195" cy="150" r="22" fill="#fff" stroke="#192d2a" stroke-width="2.5"/></g>
          <text class="t-p t-c" x="130" y="110">elemento A: todos iguais</text>
          <text class="t-p t-c" x="130" y="195">elemento B: outra massa</text>
        </svg>
      </div>
    </section>

    <section class="slide" aria-label="Ampola de Crookes passo a passo">
      <div class="slide-inner">
        <p class="contexto">Evidência · fim do século XIX</p>
        <h2>O que sai do polo negativo de um tubo de gás?</h2>
        <div class="anim" data-passos>
          <svg class="fig crookes" data-passos-figura viewBox="0 0 640 250" role="img" aria-labelledby="cro-t">
            <title id="cro-t">Ampola de Crookes em quatro passos: o feixe sai do cátodo e vai reto até o fundo; um obstáculo projeta sombra; entre placas elétricas o feixe se curva para a placa positiva; com outros metais e gases o resultado é o mesmo</title>
            <rect class="vidro" x="50" y="60" width="540" height="130" rx="65"/>
            <rect class="eletrodo" x="84" y="88" width="12" height="74" rx="3"/>
            <text class="t t-c" x="90" y="215">cátodo (−)</text>
            <path d="M96 125h-70M26 125v-100h120" fill="none" stroke="#192d2a" stroke-width="2"/><text class="t-p" x="152" y="30">alta tensão</text>
            <rect class="eletrodo" x="170" y="95" width="10" height="22" rx="2"/><rect class="eletrodo" x="170" y="133" width="10" height="22" rx="2"/>
            <text class="t t-c" x="175" y="80">ânodo (+)</text>
            <rect x="572" y="85" width="10" height="80" rx="3" fill="#cfeedd" stroke="#192d2a" stroke-width="1.5"/>
            <text class="t-p t-c" x="580" y="215">fundo brilha</text>
            <g class="s s0 s1"><path class="feixe" d="M96 125H570"/></g>
            <ellipse class="s s0" cx="577" cy="125" rx="8" ry="22" fill="#6dff9e" opacity=".9"/>
            <g class="s s1"><path d="M380 104v42M359 125h42" stroke="#22302c" stroke-width="10" stroke-linecap="round"/><ellipse cx="577" cy="125" rx="8" ry="28" fill="#6dff9e"/><path d="M577 102v46M570 125h14" stroke="#22302c" stroke-width="6"/><text class="t-p t-c" x="380" y="92">obstáculo</text></g>
            <g class="s s2 s3"><rect x="300" y="72" width="120" height="10" fill="#b5442c"/><rect x="300" y="168" width="120" height="10" fill="#174d7a"/><text class="t t-c" x="360" y="64" fill="#b5442c">placa +</text><text class="t t-c" x="360" y="238" fill="#174d7a">placa −</text><path class="feixe" d="M96 125H300Q380 122 430 98T570 80"/><ellipse cx="577" cy="96" rx="7" ry="14" fill="#6dff9e"/></g>
            <g class="s s3"><g font-family="system-ui" font-size="14" font-weight="700"><rect x="222" y="138" width="34" height="22" rx="5" fill="#fff" stroke="#192d2a"/><text x="239" y="154" text-anchor="middle">Cu</text><rect x="222" y="164" width="34" height="22" rx="5" fill="#fff" stroke="#192d2a"/><text x="239" y="180" text-anchor="middle">Fe</text><rect x="262" y="164" width="34" height="22" rx="5" fill="#fff" stroke="#192d2a"/><text x="279" y="180" text-anchor="middle">Al</text></g><text class="t" x="440" y="150" fill="#174d7a">sempre igual:</text><text class="t" x="440" y="170" fill="#174d7a">o elétron</text></g>
          </svg>
          <div class="anim-ctr">
            <button type="button" data-passos-anterior>← Passo anterior</button>
            <span data-passos-contador></span>
            <button type="button" class="reveal" data-passos-proximo>Próximo passo →</button>
            <button type="button" data-passos-reiniciar>Recomeçar</button>
          </div>
          <p class="anim-leitura" data-passos-leitura aria-live="polite"></p>
          <ol hidden data-passos-textos>
            <li>Um tubo com gás a pressão muito baixa e alta tensão nos eletrodos. Algo sai do <strong>cátodo (−)</strong>, atravessa o tubo e faz o fundo brilhar.</li>
            <li>Um obstáculo no caminho projeta uma <strong>sombra nítida</strong> no fundo: o raio sai do cátodo e anda em linha reta.</li>
            <li>Entre duas placas eletrizadas, o feixe se curva para a <strong>placa positiva</strong>: ele é formado por partículas de <strong>carga negativa</strong>.</li>
            <li>Trocando o metal do cátodo ou o gás, o resultado é o mesmo. Thomson (1897) concluiu: essa partícula negativa existe em <strong>toda a matéria</strong>. Hoje a chamamos de <strong>elétron</strong>.</li>
          </ol>
        </div>
      </div>
    </section>

    <section class="slide" aria-label="Modelo de Thomson">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <p class="contexto">Modelo de Thomson · 1904</p>
          <h2>Uma esfera positiva com elétrons espalhados</h2>
          <p>Se o átomo tem elétrons, que são negativos, e a matéria é neutra, deve haver carga positiva compensando. Thomson imaginou a carga positiva espalhada pela esfera, com os elétrons distribuídos nela.</p>
          <div class="explica-nao">
            <div class="sim"><strong>Explica</strong>a eletrização: o átomo pode perder ou ganhar elétrons.</div>
            <div class="nao frag"><strong>Ainda não sabia</strong>o valor da carga do elétron, nem como a massa se distribui no átomo.</div>
          </div>
        </div>
        <svg class="fig" viewBox="0 0 260 230" role="img" aria-labelledby="tho-t">
          <title id="tho-t">Esfera de carga positiva, em laranja, com elétrons negativos espalhados. Ao lado, a soma das cargas é zero</title>
          <use href="#m-thomson" x="20" y="10" width="170" height="170"/>
          <text x="105" y="108" font-size="40" font-weight="800" fill="#b5442c" text-anchor="middle" opacity=".55">+</text>
          <text class="t-p" x="10" y="208">carga + espalhada</text>
          <text class="t-p" x="150" y="208" fill="#174d7a">elétrons (−)</text>
          <text class="t" x="196" y="100">soma</text><text class="t" x="200" y="122">= 0</text>
        </svg>
      </div>
    </section>

    <section class="slide" aria-label="Experimento de Millikan">
      <div class="slide-inner com-figura figura-larga">
        <svg class="fig fig-quadro" viewBox="0 0 400 260" role="img" aria-labelledby="mil-t">
          <title id="mil-t">Gotas de óleo entre duas placas eletrizadas, a de cima positiva. Numa gota parada, a força elétrica para cima equilibra o peso para baixo. Um microscópio observa a gota</title>
          <rect x="60" y="40" width="240" height="12" fill="#b5442c"/><text class="t" x="310" y="52" fill="#b5442c">placa +</text>
          <rect x="60" y="200" width="240" height="12" fill="#174d7a"/><text class="t" x="310" y="212" fill="#174d7a">placa −</text>
          <path d="M170 10v26M160 10h20" stroke="#192d2a" stroke-width="3"/><text class="t-p" x="186" y="22">borrifador de óleo</text>
          <g fill="#f0c95a" stroke="#8a5a00" stroke-width="1.5"><circle cx="110" cy="90" r="5"/><circle cx="230" cy="150" r="4"/><circle cx="250" cy="80" r="4"/><circle cx="170" cy="125" r="8"/></g>
          <text x="170" y="129" font-size="11" font-weight="800" text-anchor="middle" fill="#192d2a">−</text>
          <path d="M170 113V72" stroke="#563293" stroke-width="3.5" marker-end="url(#seta-v)"/><text class="t" x="184" y="92" fill="#563293">força elétrica</text>
          <path d="M170 137v41" stroke="#192d2a" stroke-width="3.5" marker-end="url(#seta)"/><text class="t" x="184" y="166">peso</text>
          <path d="M20 125h60" stroke="#192d2a" stroke-width="10" stroke-linecap="round"/><path d="M80 125h10" stroke="#192d2a" stroke-width="16"/><text class="t-p" x="6" y="150">microscópio</text>
          <text class="t-p t-c" x="180" y="245">gota parada: as duas forças se equilibram</text>
        </svg>
        <div class="texto-lista">
          <p class="contexto">Evidência · 1909 a 1913</p>
          <h2>Quanto vale a carga do elétron?</h2>
          <p>Millikan e Fletcher equilibraram gotinhas de óleo eletrizadas entre placas e calcularam a carga de cada gota.</p>
          <div class="tabela-rolagem frag" tabindex="0" aria-label="Cargas de gotas didáticas"><table class="tabela-aula"><caption>Gotas de um exemplo didático</caption><thead><tr><th scope="col">Gota</th><th scope="col">Carga (×10⁻¹⁹ C)</th><th scope="col">÷ 1,60</th></tr></thead>
            <tbody><tr><td>A</td><td class="num">3,20</td><td class="num">2</td></tr><tr><td>B</td><td class="num">4,81</td><td class="num">3</td></tr><tr><td>C</td><td class="num">8,01</td><td class="num">5</td></tr><tr><td>D</td><td class="num">6,41</td><td class="num">4</td></tr></tbody></table></div>
          <p class="frag pista">Toda carga é um número <strong>inteiro</strong> de vezes \\(e \\approx 1{{,}}60 \\times 10^{{-19}}\\ \\text{{C}}\\): a carga de um elétron.</p>
        </div>
      </div>
    </section>

    <section class="slide" aria-label="Exemplo resolvido: elétrons numa gota">
      <div class="slide-inner com-figura">
        <svg class="fig fig-quadro" viewBox="0 0 260 220" role="img" aria-labelledby="ex1-t">
          <title id="ex1-t">Uma gota de óleo com carga negativa de 8,01 vezes 10 elevado a menos 19 coulombs, com cinco sinais de menos desenhados nela</title>
          <rect x="30" y="20" width="200" height="10" fill="#b5442c"/><rect x="30" y="180" width="200" height="10" fill="#174d7a"/>
          <circle cx="130" cy="105" r="46" fill="#f0c95a" stroke="#8a5a00" stroke-width="2.5"/>
          <circle cx="108" cy="86" r="10" fill="#174d7a"/><text x="108" y="91" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">−</text><circle cx="152" cy="86" r="10" fill="#174d7a"/><text x="152" y="91" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">−</text><circle cx="130" cy="106" r="10" fill="#174d7a"/><text x="130" y="111" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">−</text><circle cx="108" cy="126" r="10" fill="#174d7a"/><text x="108" y="131" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">−</text><circle cx="152" cy="126" r="10" fill="#174d7a"/><text x="152" y="131" font-size="16" font-weight="800" fill="#fff" text-anchor="middle">−</text>
          <text class="t-p t-c" x="130" y="212">q = −8,01 × 10⁻¹⁹ C</text>
        </svg>
        <div>
          <p class="contexto">Exemplo resolvido</p>
          <h2>Quantos elétrons a mais tem a gota?</h2>
          <ol class="resolucao">
            <li class="frag"><span>Cada elétron tem carga de módulo \\(e = 1{{,}}60 \\times 10^{{-19}}\\ \\text{{C}}\\).</span></li>
            <li class="frag"><span>Número de elétrons = carga da gota ÷ carga de um elétron: \\(n = 8{{,}}01 \\div 1{{,}}60 \\approx 5{{,}}0\\) (as potências \\(10^{{-19}}\\) se cancelam).</span></li>
            <li class="frag"><span>O resultado é inteiro, como Millikan observou: a carga vem em "pacotes".</span></li>
            <li class="frag"><span class="resultado">A gota tem 5 elétrons a mais.</span></li>
          </ol>
        </div>
      </div>
    </section>

    <section class="slide" aria-label="Modelo substituído não é jogado fora">
      <div class="slide-inner">
        <h2>Se Thomson mudou o modelo de Dalton, Dalton estava errado?</h2>
        <div class="mito">
          <div class="pensa"><span class="rotulo">Muita gente pensa que…</span><p>Um modelo substituído estava todo errado e foi jogado fora.</p></div>
          <div class="verdade"><span class="rotulo">Na verdade</span><p>O modelo novo <strong>mantém</strong> o que o antigo explicava e <strong>acrescenta</strong> o que faltava. Para balancear uma equação, o átomo de Dalton (bolinha que se rearranja) ainda é o mais prático.</p></div>
        </div>
        <svg class="fig" viewBox="0 0 640 70" role="img" aria-labelledby="acum-t">
          <title id="acum-t">Setas mostrando que cada modelo herda o que o anterior explicava: massas nas reações, depois elétrons</title>
          <use href="#m-dalton" x="40" y="5" width="60" height="60"/><use href="#m-thomson" x="290" y="5" width="60" height="60"/>
          <path d="M110 35h170" stroke="#1b5d50" stroke-width="3" marker-end="url(#seta)"/>
          <text class="t-p" x="130" y="26">massas nas reações</text>
          <text class="t-p" x="370" y="30">+ massas nas reações</text><text class="t-p" x="370" y="52">+ elétrons e eletrização</text>
        </svg>
      </div>
    </section>

    <section class="slide s-pausa" aria-label="Fim do 1º período">
      <div class="slide-inner">
        <p class="contexto">Pausa sugerida · fim do 1º período</p>
        <h2>Para retomar no próximo período</h2>
        <div class="retomada">
          <div class="cartao">1. Que regularidade das reações levou Dalton a propor o átomo?</div>
          <div class="cartao">2. Que observação mostrou que o raio catódico é negativo?</div>
          <div class="cartao">3. Uma gota tem carga de 4,8 × 10⁻¹⁹ C. Quantas cargas elementares ela tem?</div>
        </div>
        <p>Ficha do estudante: questões 1 a 3.</p>
      </div>
    </section>

    <section class="slide" id="s-parte-2" aria-label="Experimento de Rutherford">
      <div class="slide-inner com-figura figura-larga">
        <svg class="fig fig-quadro" viewBox="0 0 520 300" role="img" aria-labelledby="rut-t">
          <title id="rut-t">Experimento de Rutherford: uma fonte radioativa dentro de um bloco de chumbo lança partículas alfa contra uma folha fina de ouro, cercada por uma tela que brilha onde cada partícula bate. A maioria dos brilhos está atrás da folha, alguns estão de lado e raros voltam</title>
          <circle cx="300" cy="150" r="120" fill="none" stroke="#1b5d50" stroke-width="8" stroke-dasharray="2 0" opacity=".25"/>
          <rect x="20" y="120" width="70" height="60" rx="4" fill="#6b7c78" stroke="#192d2a" stroke-width="2"/><circle cx="70" cy="150" r="7" fill="#ffd65a"/>
          <text class="t-p" x="20" y="200">fonte α</text><text class="t-p" x="20" y="218">no chumbo</text>
          <path d="M90 150h205" stroke="#e0a800" stroke-width="5" stroke-dasharray="10 6"/>
          <rect x="296" y="100" width="8" height="100" fill="#e8c45c" stroke="#8a5a00"/>
          <text class="t-p t-c" x="300" y="94">folha de ouro</text>
          <g fill="#2fd07a"><circle cx="420" cy="150" r="6"/><circle cx="419" cy="140" r="5"/><circle cx="419" cy="160" r="5"/><circle cx="418" cy="130" r="4"/><circle cx="418" cy="170" r="4"/><circle cx="415" cy="120" r="3.5"/></g>
          <g fill="#2fd07a"><circle cx="385" cy="65" r="4"/><circle cx="360" cy="254" r="4"/></g>
          <circle cx="193" cy="96" r="5" fill="#ff6a4d"/>
          <path d="M304 150 Q 250 120 200 99" fill="none" stroke="#ff6a4d" stroke-width="2.5" marker-end="url(#seta-a)"/>
          <text class="t-p" x="430" y="146">quase todas</text><text class="t-p" x="400" y="48">algumas desviam</text><text class="t-p" x="100" y="76" fill="#b5442c">raras voltam!</text>
          <text class="t-p t-c" x="300" y="292">tela de sulfeto de zinco em volta</text>
        </svg>
        <div class="texto-lista">
          <p class="contexto">Evidência · 1909 a 1911</p>
          <h2>Atirando partículas alfa numa folha de ouro</h2>
          <p>Geiger e Marsden, orientados por Rutherford, lançaram <strong>partículas alfa</strong> (positivas e milhares de vezes mais pesadas que o elétron) contra uma folha de ouro muito fina.</p>
          <p class="nota-curta">Cada partícula que batia na tela produzia um pequeno brilho, contado no escuro, a olho, com um microscópio.</p>
        </div>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Previsão pelo modelo de Thomson">
      <div class="slide-inner">
        <p class="contexto">Previsão · em duplas</p>
        <h2>Se o átomo for como o de Thomson, o que deve acontecer?</h2>
        <div class="quiz">
          <div class="opcoes" role="group" aria-label="Alternativas da previsão">
            <button class="opt" type="button" aria-pressed="false" data-correct>Quase todas atravessam com desvios pequenos</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="na esfera de Thomson a carga positiva está espalhada e o empurrão é fraco; não há nada capaz de devolver uma partícula tão pesada.">Muitas voltam para trás</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="a folha tem pouquíssimos átomos de espessura e as alfas são rápidas e pesadas: elas não ficam presas.">Todas ficam presas na folha</button>
          </div>
          <button class="reveal" type="button" aria-controls="resp-prev" aria-expanded="false">Revelar resposta</button>
          <div class="resposta" aria-live="polite"><p class="answer" id="resp-prev" hidden><strong>Quase todas atravessam com desvios pequenos.</strong> Com a carga positiva espalhada, nenhuma região do átomo empurra forte o suficiente. Vamos testar na simulação.</p></div>
        </div>
      </div>
    </section>

    <section class="slide" aria-label="Simulação de espalhamento">
      <div class="slide-inner">
        <h2>Teste os dois modelos</h2>
        <div class="sim-espalhamento" data-espalhamento>
          <canvas role="img" aria-label="Simulação: partículas alfa amarelas saem da fonte à esquerda e atravessam uma coluna de átomos. No modelo de Thomson seguem quase retas; no de Rutherford algumas desviam e poucas voltam."></canvas>
          <div class="sim-painel">
            <div class="opcoes-modelo" role="group" aria-label="Modelo de átomo">
              <button type="button" data-modelo="thomson" aria-pressed="true">Thomson</button>
              <button type="button" data-modelo="rutherford" aria-pressed="false">Rutherford</button>
            </div>
            <dl class="contagem">
              <div><dt>Quase reto (&lt; 10°)</dt><dd data-conta="reto">0</dd></div>
              <div><dt>Desviou (10° a 90°)</dt><dd data-conta="desvio">0</dd></div>
              <div class="volta"><dt>Voltou (&gt; 90°)</dt><dd data-conta="volta">0</dd></div>
              <div><dt>Total</dt><dd data-conta="total">0</dd></div>
            </dl>
            <div class="opcoes-modelo"><button type="button" data-esp-pausar>Pausar</button><button type="button" data-esp-zerar>Zerar</button></div>
            <p class="nota-curta" data-esp-leitura></p>
          </div>
        </div>
        <p class="nota-curta">Sem escala: o núcleo foi muito aumentado para os desvios aparecerem logo. No experimento real, cerca de 1 em cada 8 000 partículas voltava.</p>
      </div>
    </section>

    <section class="slide" aria-label="Interpretação dos resultados">
      <div class="slide-inner">
        <h2>Três observações, três conclusões</h2>
        <div class="modelos-grade tres">
          <article class="cartao">
            <svg class="fig" viewBox="0 0 160 80" role="img"><title>Partículas passando retas pelos átomos</title><circle cx="80" cy="40" r="30" fill="none" stroke="#8dac9f" stroke-dasharray="4 4"/><circle cx="80" cy="40" r="3" fill="#b5442c"/><g stroke="#e0a800" stroke-width="2.5" marker-end="url(#seta)"><path d="M5 18h145"/><path d="M5 62h145"/></g></svg>
            <h3>A maioria atravessa reto</h3><p class="frag">O átomo é quase todo <strong>espaço vazio</strong>.</p>
          </article>
          <article class="cartao">
            <svg class="fig" viewBox="0 0 160 80" role="img"><title>Partícula desviada ao passar perto do núcleo</title><circle cx="80" cy="40" r="30" fill="none" stroke="#8dac9f" stroke-dasharray="4 4"/><circle cx="80" cy="40" r="3" fill="#b5442c"/><path d="M5 30h60q15 -2 30 -18l35 -10" fill="none" stroke="#e0a800" stroke-width="2.5" marker-end="url(#seta)"/></svg>
            <h3>Algumas desviam</h3><p class="frag">Há uma região <strong>positiva</strong> que repele as alfas.</p>
          </article>
          <article class="cartao">
            <svg class="fig" viewBox="0 0 160 80" role="img"><title>Partícula que volta ao quase bater no núcleo</title><circle cx="80" cy="40" r="30" fill="none" stroke="#8dac9f" stroke-dasharray="4 4"/><circle cx="80" cy="40" r="3" fill="#b5442c"/><path d="M5 41h66q4 -2 0 -4H10" fill="none" stroke="#ff6a4d" stroke-width="2.5" marker-end="url(#seta-a)"/></svg>
            <h3>Raras voltam</h3><p class="frag">Essa região é <strong>minúscula</strong> e concentra quase toda a massa: o <strong>núcleo</strong>.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="slide" aria-label="Escala do núcleo">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <h2>Quão pequeno é o núcleo?</h2>
          <p>O átomo é cerca de <strong>10 mil a 100 mil vezes</strong> maior que o seu núcleo.</p>
          <p class="frag">Se o núcleo fosse uma bolinha de gude de 1 cm, o átomo teria entre <strong>100 m e 1 km</strong>: um estádio de futebol inteiro, ou mais.</p>
          <p class="frag nota-curta">Conta: 1 cm × 10 000 = 100 m; 1 cm × 100 000 = 1 km.</p>
        </div>
        <svg class="fig fig-quadro" viewBox="0 0 320 230" role="img" aria-labelledby="est-t">
          <title id="est-t">Estádio de futebol visto de cima representando o átomo, com uma bolinha minúscula no centro representando o núcleo, ampliada num detalhe</title>
          <ellipse cx="160" cy="110" rx="150" ry="100" fill="#dcefe6" stroke="#192d2a" stroke-width="3"/>
          <rect x="60" y="50" width="200" height="120" fill="#7fc79a" stroke="#fff" stroke-width="2"/>
          <path d="M160 50v120" stroke="#fff" stroke-width="2"/><circle cx="160" cy="110" r="18" fill="none" stroke="#fff" stroke-width="2"/>
          <circle cx="160" cy="110" r="1.6" fill="#b5442c"/>
          <circle cx="160" cy="110" r="8" fill="none" stroke="#563293" stroke-width="2"/>
          <path d="M166 104 250 30" stroke="#563293" stroke-width="2"/>
          <circle cx="270" cy="26" r="20" fill="#fff" stroke="#563293" stroke-width="2"/><circle cx="270" cy="26" r="6" fill="#b5442c"/>
          <text class="t-p t-c" x="160" y="226">átomo ≈ estádio · núcleo ≈ bolinha de gude</text>
        </svg>
      </div>
    </section>

    <section class="slide" aria-label="Modelo de Rutherford e seu problema">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <p class="contexto">Modelo de Rutherford · 1911</p>
          <h2>Um núcleo pequeno e elétrons girando em volta</h2>
          <p>Núcleo positivo, pequeno e denso; elétrons na <strong>eletrosfera</strong>, girando ao redor, como planetas.</p>
          <div class="explica-nao">
            <div class="sim"><strong>Explica</strong>o espalhamento das alfas e o átomo quase vazio.</div>
            <div class="nao frag"><strong>Problema</strong>pela física da época, uma carga girando perde energia emitindo luz: o elétron cairia em espiral no núcleo, como na figura. Mas os átomos são estáveis!</div>
          </div>
        </div>
        <svg class="fig colapso" viewBox="120 0 230 220" role="img" aria-labelledby="col-t">
          <title id="col-t">Previsão da física clássica, que não acontece: o elétron perderia energia e cairia em espiral até o núcleo</title>
          <path d="{ESP}" fill="none" stroke="#8dac9f" stroke-width="1.5" stroke-dasharray="4 4"/>
          <circle cx="230" cy="110" r="8" fill="#b5442c"/><text x="230" y="114.5" font-size="12" font-weight="800" fill="#fff" text-anchor="middle">+</text>
          <circle r="7" class="eletron"><animateMotion dur="6s" repeatCount="indefinite" path="{ESP}"/></circle>
          <text class="t-p t-c" x="235" y="206">previsão clássica · não acontece</text>
        </svg>
      </div>
    </section>

    <section class="slide" aria-label="O átomo não é um sistema solar">
      <div class="slide-inner">
        <h2>Então o átomo é um Sistema Solar em miniatura?</h2>
        <div class="mito">
          <div class="pensa"><span class="rotulo">Muita gente pensa que…</span><p>Os elétrons giram em órbitas como planetas, e o desenho do átomo é uma "foto" dele.</p></div>
          <div class="verdade"><span class="rotulo">Na verdade</span><p>O "planetário" é uma <strong>analogia</strong>. Quem prende o elétron é a atração <strong>elétrica</strong>, não a gravidade, e o próprio modelo planetário não explica por que o átomo é estável. Nenhum desses modelos veio de uma foto: todos foram deduzidos de experimentos.</p></div>
        </div>
      </div>
    </section>

    <section class="slide s-pausa" aria-label="Fim do 2º período">
      <div class="slide-inner">
        <p class="contexto">Pausa sugerida · fim do 2º período</p>
        <h2>Para retomar no próximo período</h2>
        <div class="retomada">
          <div class="cartao">1. Por que a maioria das partículas alfa atravessou a folha?</div>
          <div class="cartao">2. O que as raras partículas que voltaram revelaram sobre o átomo?</div>
          <div class="cartao">3. Que problema o modelo de Rutherford não conseguia resolver?</div>
        </div>
        <p>Ficha do estudante: questões 4 a 6.</p>
      </div>
    </section>

    <section class="slide" id="s-parte-3" aria-label="Espectros contínuo e de linhas">
      <div class="slide-inner">
        <p class="contexto">Evidência · século XIX</p>
        <h2>A luz de um gás tem cores "escolhidas"</h2>
        {espectros()}
        <p class="frag">Um filamento quente emite <strong>todas</strong> as cores. O hidrogênio excitado emite só <strong>algumas cores, sempre as mesmas</strong>. Cada elemento tem as suas: é uma impressão digital.</p>
        <p class="frag pista">Por que só essas cores? Nem Thomson nem Rutherford conseguiam explicar.</p>
      </div>
    </section>

    <section class="slide" aria-label="Modelo de Bohr: escada de energia">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <p class="contexto">Modelo de Bohr · 1913</p>
          <h2>A energia do elétron é uma escada, não uma rampa</h2>
          <p>O elétron só pode estar em certos <strong>níveis de energia</strong> (camadas). Parado num nível, ele <strong>não emite</strong> energia.</p>
          <p class="frag">Ao <strong>absorver</strong> energia (calor, eletricidade), sobe de nível. Ao <strong>voltar</strong>, emite luz com energia igual à diferença entre os níveis.</p>
        </div>
        <svg class="fig fig-quadro" viewBox="0 0 400 220" role="img" aria-labelledby="esc-t">
          <title id="esc-t">À esquerda, uma rampa onde a bola pode parar em qualquer altura. À direita, uma escada onde a bola só para nos degraus, como o elétron nos níveis de energia</title>
          <path d="M20 190h160L180 60Z" fill="#dcefe6" stroke="#192d2a" stroke-width="2.5"/>
          <circle cx="120" cy="134" r="10" fill="#174d7a"/><text class="t-p t-c" x="100" y="212">rampa: qualquer altura</text>
          <path d="M220 190h160V60h-40v32h-40v32h-40v32h-40Z" fill="#dcefe6" stroke="#192d2a" stroke-width="2.5"/>
          <circle cx="280" cy="114" r="10" fill="#174d7a"/><text class="t-p t-c" x="300" y="212">escada: só os degraus</text>
          <text class="t t-c" x="300" y="40" fill="#174d7a">modelo de Bohr</text>
        </svg>
      </div>
    </section>

    <section class="slide" aria-label="Simulação do modelo de Bohr">
      <div class="slide-inner">
        <h2>Faça o elétron do hidrogênio emitir luz</h2>
        <div class="sim-bohr" data-bohr>
          <svg class="fig" data-bohr-atomo viewBox="0 0 300 300" role="img" aria-labelledby="bohr-t"><title id="bohr-t">Átomo de hidrogênio no modelo de Bohr: núcleo e seis níveis circulares, sem escala; o elétron desce para o nível 2 e emite luz</title></svg>
          <div class="texto-lista">
            <p>Escolha de qual nível o elétron desce até o nível 2:</p>
            <div class="transicoes" role="group" aria-label="Saltos do elétron">
              <button type="button" data-salto="3" aria-pressed="false">3 → 2</button>
              <button type="button" data-salto="4" aria-pressed="false">4 → 2</button>
              <button type="button" data-salto="5" aria-pressed="false">5 → 2</button>
              <button type="button" data-salto="6" aria-pressed="false">6 → 2</button>
              <button type="button" data-bohr-limpar>Limpar</button>
            </div>
            <svg class="espectro" data-bohr-espectro viewBox="0 0 600 66" role="img" aria-label="Espectro que vai se formando: cada salto acrescenta uma linha colorida">
              <rect x="0" y="6" width="600" height="38" rx="4" fill="#0f1514"/>
            </svg>
            <p class="leitura-bohr" data-bohr-leitura aria-live="polite">Escolha um salto para ver a linha que ele produz.</p>
          </div>
        </div>
        <p class="nota-curta">Os quatro saltos geram exatamente as quatro linhas visíveis do hidrogênio (números em nanômetros, nm). As órbitas estão sem escala.</p>
      </div>
    </section>

    <section class="slide" aria-label="Exemplo resolvido: cor emitida">
      <div class="slide-inner com-figura">
        {niveis()}
        <div>
          <p class="contexto">Exemplo resolvido</p>
          <h2>O elétron desce do nível 4 para o 2. O que acontece?</h2>
          <ol class="resolucao">
            <li class="frag"><span>Ele <strong>desce</strong>, de um nível de mais energia para um de menos: o átomo <strong>emite</strong> luz.</span></li>
            <li class="frag"><span>Energia da luz = diferença entre os níveis: \\(-0{{,}}85 - (-3{{,}}40) = 2{{,}}55\\ \\text{{eV}}\\).</span></li>
            <li class="frag"><span>Essa energia corresponde a uma única cor, a linha de 486 nm do espectro.</span></li>
            <li class="frag"><span class="resultado">Emite luz azul-esverdeada, sempre da mesma cor.</span></li>
          </ol>
        </div>
      </div>
    </section>

    <section class="slide" aria-label="Aplicações dos espectros">
      <div class="slide-inner">
        <h2>Para que serve saber disso?</h2>
        <div class="modelos-grade tres">
          <article class="cartao">
            <svg class="fig" viewBox="0 0 160 90" role="img"><title>Fogos de artifício de várias cores</title><g stroke-width="3" stroke-linecap="round"><g stroke="#ff2a1a"><path d="M40 40l-18-14M40 40l18-14M40 40v-22M40 40l-22 6M40 40l22 6"/></g><g stroke="#2fd07a"><path d="M115 35l-14-14M115 35l14-14M115 35v-20M115 35l-20 4M115 35l20 4"/></g><g stroke="#ffd000"><path d="M78 62l-10-10M78 62l10-10M78 62v-14"/></g></g><path d="M78 90V66M40 90V48M115 90V42" stroke="#8dac9f" stroke-dasharray="3 4"/></svg>
            <h3>Fogos de artifício</h3><p>Cada cor vem de um elemento: sódio dá amarelo, estrôncio dá vermelho, bário dá verde e cobre dá azul.</p>
          </article>
          <article class="cartao">
            <svg class="fig" viewBox="0 0 160 90" role="img"><title>Poste de iluminação com luz amarela</title><path d="M50 88V20h50" fill="none" stroke="#3c5550" stroke-width="5"/><path d="M92 20h30l-6 12H98Z" fill="#3c5550"/><path d="M98 32h18l14 40H84Z" fill="#ffd34d" opacity=".55"/></svg>
            <h3>Iluminação</h3><p>Lâmpadas de vapor de sódio dão a luz amarelada de muitas ruas; letreiros de gás têm cores próprias.</p>
          </article>
          <article class="cartao">
            <svg class="fig" viewBox="0 0 160 90" role="img"><title>Estrela e o espectro de linhas da sua luz</title><circle cx="40" cy="40" r="20" fill="#ffd34d"/><g stroke="#ffd34d" stroke-width="3"><path d="M40 8v8M40 64v8M8 40h8M64 40h8"/></g><rect x="84" y="30" width="70" height="22" fill="#0f1514"/><g><rect x="96" y="30" width="3" height="22" fill="#8b2be2"/><rect x="112" y="30" width="3" height="22" fill="#00c2ff"/><rect x="140" y="30" width="3" height="22" fill="#ff2a1a"/></g></svg>
            <h3>Estrelas</h3><p>As linhas da luz das estrelas revelam do que elas são feitas, sem precisar ir até lá.</p>
          </article>
        </div>
        <p class="frag pista">O teste de chama no laboratório usa a mesma ideia para identificar elementos numa amostra.</p>
      </div>
    </section>

    <section class="slide" aria-label="Linha do tempo dos modelos">
      <div class="slide-inner">
        <h2>Cada evidência nova, um modelo mais completo</h2>
        <ol class="linha-tempo">
          <li class="modelo-dalton" style="--cor-modelo: var(--dalton)"><span class="ano">1808 · Dalton</span><svg viewBox="0 0 100 100" role="img"><title>Esfera maciça</title><use href="#m-dalton" width="100" height="100"/></svg><span class="ev">Evidência: massas nas reações</span><span>Esfera maciça</span></li>
          <li class="modelo-thomson" style="--cor-modelo: var(--thomson)"><span class="ano">1904 · Thomson</span><svg viewBox="0 0 100 100" role="img"><title>Esfera positiva com elétrons</title><use href="#m-thomson" width="100" height="100"/></svg><span class="ev">Evidência: raios catódicos</span><span>Elétrons na esfera positiva</span></li>
          <li class="modelo-rutherford" style="--cor-modelo: var(--rutherford)"><span class="ano">1911 · Rutherford</span><svg viewBox="0 0 100 100" role="img"><title>Núcleo e órbitas</title><use href="#m-rutherford" width="100" height="100"/></svg><span class="ev">Evidência: alfas que voltam</span><span>Núcleo e eletrosfera</span></li>
          <li class="modelo-bohr" style="--cor-modelo: var(--bohr)"><span class="ano">1913 · Bohr</span><svg viewBox="0 0 100 100" role="img"><title>Núcleo e níveis de energia</title><use href="#m-bohr" width="100" height="100"/></svg><span class="ev">Evidência: espectro de linhas</span><span>Níveis de energia</span></li>
          <li class="modelo-atual frag" style="--cor-modelo: var(--atual)"><span class="ano">Anos 1920 · atual</span><svg viewBox="0 0 100 100" role="img"><title>Núcleo e nuvem eletrônica</title><use href="#m-atual" width="100" height="100"/></svg><span class="ev">Mecânica quântica</span><span>Nuvem eletrônica: regiões onde é mais provável achar o elétron</span></li>
        </ol>
        <p class="nota-curta frag">O nêutron, no núcleo, só foi identificado em 1932. Núcleo, prótons e nêutrons são o assunto da próxima aula.</p>
      </div>
    </section>

    <section class="slide s-investigacao" id="s-exercicios" aria-label="Exercício: evidência do núcleo">
      <div class="slide-inner">
        <h2>Que observação levou à ideia de núcleo?</h2>
        <div class="quiz">
          <div class="opcoes" role="group" aria-label="Alternativas do exercício 1">
            <button class="opt" type="button" aria-pressed="false" data-explica="o desvio do raio catódico mostrou que existe uma partícula negativa, o elétron, e não o núcleo.">O desvio do raio catódico para a placa positiva</button>
            <button class="opt" type="button" aria-pressed="false" data-correct>Raras partículas alfa voltando ao bater na folha de ouro</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="a conservação da massa apoiou o átomo de Dalton, que nem tinha partes internas.">A conservação da massa nas reações</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="as linhas do espectro levaram aos níveis de energia de Bohr, depois que o núcleo já era aceito.">As linhas do espectro do hidrogênio</button>
          </div>
          <button class="reveal" type="button" aria-controls="resp-1" aria-expanded="false">Revelar resposta</button>
          <div class="resposta" aria-live="polite"><p class="answer" id="resp-1" hidden><strong>As alfas que voltaram.</strong> Só uma carga positiva concentrada numa região minúscula consegue devolver uma partícula tão pesada e rápida.</p></div>
        </div>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Exercício: raios catódicos">
      <div class="slide-inner">
        <h2>O feixe da ampola se curva para a placa positiva. Isso mostra que…</h2>
        <div class="quiz">
          <div class="opcoes" role="group" aria-label="Alternativas do exercício 2">
            <button class="opt" type="button" aria-pressed="false" data-correct>…o feixe é formado por partículas negativas</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="cargas opostas se atraem: um feixe positivo se curvaria para a placa negativa.">…o feixe é formado por partículas positivas</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="luz não é desviada por placas eletrizadas; o desvio indica partículas com carga.">…o feixe é apenas luz</button>
          </div>
          <button class="reveal" type="button" aria-controls="resp-2" aria-expanded="false">Revelar resposta</button>
          <div class="resposta" aria-live="polite"><p class="answer" id="resp-2" hidden><strong>Partículas negativas.</strong> Elas são atraídas pela placa positiva. Como o resultado não depende do metal nem do gás, a partícula, o elétron, existe em toda matéria.</p></div>
        </div>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Exercício: carga de uma gota">
      <div class="slide-inner">
        <h2>Uma gota tem carga de 6,41 × 10⁻¹⁹ C. Quantas cargas elementares ela tem?</h2>
        <p>Use \\(e = 1{{,}}60 \\times 10^{{-19}}\\ \\text{{C}}\\).</p>
        <div class="quiz">
          <div class="opcoes" role="group" aria-label="Alternativas do exercício 3">
            <button class="opt" type="button" aria-pressed="false" data-explica="3 cargas dariam 4,80 × 10⁻¹⁹ C.">3</button>
            <button class="opt" type="button" aria-pressed="false" data-correct>4</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="6,41 é o valor da carga, não o número de cargas; falta dividir por 1,60.">6,41</button>
          </div>
          <button class="reveal" type="button" aria-controls="resp-3" aria-expanded="false">Revelar resposta</button>
          <div class="resposta" aria-live="polite"><p class="answer" id="resp-3" hidden><strong>4.</strong> \\(6{{,}}41 \\div 1{{,}}60 \\approx 4{{,}}0\\): um número inteiro, como em todas as gotas de Millikan.</p></div>
        </div>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Exercício: espectro de linhas">
      <div class="slide-inner">
        <h2>Por que o hidrogênio emite só algumas cores, e não um arco-íris contínuo?</h2>
        <div class="quiz">
          <div class="opcoes" role="group" aria-label="Alternativas do exercício 4">
            <button class="opt" type="button" aria-pressed="false" data-correct>Porque o elétron só ocupa certos níveis, e só existem certas diferenças de energia</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="o núcleo não absorve as outras cores; quem emite a luz é o elétron ao mudar de nível.">Porque o núcleo absorve as outras cores</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="no modelo de Bohr, o elétron parado num nível não emite; a luz só sai no salto entre níveis.">Porque o elétron emite luz o tempo todo enquanto gira</button>
          </div>
          <button class="reveal" type="button" aria-controls="resp-4" aria-expanded="false">Revelar resposta</button>
          <div class="resposta" aria-live="polite"><p class="answer" id="resp-4" hidden><strong>Níveis de energia definidos.</strong> Cada salto possível corresponde a uma energia exata, e cada energia, a uma cor.</p></div>
        </div>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Atividade em grupo: caixa misteriosa">
      <div class="slide-inner com-figura">
        <div class="texto-lista">
          <p class="contexto">Atividade investigativa em grupo · 15 min</p>
          <h2>A caixa misteriosa: façam como Rutherford</h2>
          <p>Dentro de uma caixa rasa e fechada há uma peça colada no fundo. Rolem bolinhas de gude por várias entradas e anotem <strong>por onde cada uma sai</strong>. Desenhem a forma e a posição da peça.</p>
          <ul class="materiais-grupo" aria-label="Materiais">
            <li>tampa de caixa de sapato</li><li>peça de papelão colada</li><li>3 bolinhas de gude</li><li>folha de registro</li>
          </ul>
          <p class="nota-curta">Sem material: use as trajetórias desenhadas na ficha do estudante.</p>
        </div>
        <svg class="fig fig-quadro" viewBox="0 0 300 240" role="img" aria-labelledby="cx-t">
          <title id="cx-t">Caixa vista de cima com uma peça escondida no meio. Bolinhas entram por baixo; algumas saem retas e outras são desviadas</title>
          <rect x="20" y="20" width="260" height="190" rx="6" fill="#f6f2ea" stroke="#192d2a" stroke-width="3"/>
          <path d="M130 100l40 -10 10 30 -30 20Z" fill="#c9b9a0" stroke="#192d2a" stroke-width="2" stroke-dasharray="5 4"/>
          <text x="155" y="122" font-size="26" font-weight="800" text-anchor="middle" fill="#563293">?</text>
          <g fill="none" stroke="#174d7a" stroke-width="2.5" marker-end="url(#seta)"><path d="M60 232V18"/><path d="M240 232V18"/><path d="M150 232v-88l-60 -60"/></g>
          <g fill="#174d7a"><circle cx="60" cy="226" r="6"/><circle cx="150" cy="226" r="6"/><circle cx="240" cy="226" r="6"/></g>
        </svg>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Discussão da caixa misteriosa">
      <div class="slide-inner">
        <p class="contexto">Discussão</p>
        <h2>O que a caixa tem a ver com o átomo?</h2>
        <ul>
          <li>Vocês não viram a peça: deduziram a forma pelos <strong>desvios</strong>, como Rutherford deduziu o núcleo.</li>
          <li>Mais bolinhas, de mais direções, deixam o desenho <strong>mais confiável</strong>, mas ainda é um modelo.</li>
          <li>Se outro grupo achar um desvio que o seu desenho não explica, o desenho precisa <strong>mudar</strong>. É assim que os modelos atômicos evoluíram.</li>
        </ul>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Retomada da pergunta e das previsões">
      <div class="slide-inner">
        <p class="contexto">De volta ao começo</p>
        <h2>E as suas previsões?</h2>
        <ol class="previsoes">
          <li class="frag">1. O átomo é um Sistema Solar de verdade. <span class="veredito"><strong>Falso.</strong> É uma analogia; a atração é elétrica, e o modelo atual nem tem órbitas definidas.</span></li>
          <li class="frag">2. Modelo substituído estava todo errado. <span class="veredito"><strong>Falso.</strong> Cada modelo guarda o que o anterior explicava e acrescenta o que faltava.</span></li>
          <li class="frag">3. Os modelos vieram de fotos do átomo. <span class="veredito"><strong>Falso.</strong> Vieram de evidências indiretas: massas, desvios de feixes, cargas de gotas e cores da luz. Como a caixa lacrada.</span></li>
        </ol>
      </div>
    </section>

    <section class="slide" id="s-sintese" aria-label="Síntese da aula">
      <div class="slide-inner">
        <h2>O que fica desta aula?</h2>
        <div class="tabela-rolagem" tabindex="0" aria-label="Síntese dos modelos"><table class="tabela-aula"><caption>Modelo, evidência e mudança</caption>
          <thead><tr><th scope="col">Modelo</th><th scope="col">Evidência</th><th scope="col">O que mudou</th></tr></thead>
          <tbody>
            <tr><th scope="row">Dalton</th><td>Conservação da massa e proporções definidas</td><td>Matéria feita de átomos maciços que se rearranjam</td></tr>
            <tr><th scope="row">Thomson</th><td>Raios catódicos desviados para a placa +</td><td>O átomo tem elétrons: esfera positiva com cargas negativas</td></tr>
            <tr><th scope="row">Rutherford</th><td>Alfas que atravessam, desviam e voltam</td><td>Núcleo pequeno, positivo e denso; eletrosfera quase vazia</td></tr>
            <tr><th scope="row">Bohr</th><td>Espectro de linhas do hidrogênio</td><td>Elétrons em níveis de energia; luz nos saltos</td></tr>
          </tbody></table></div>
        <div class="acoes-aula">
          <a href="../../atividades/1-serie/modelos-atomicos-e-evidencias-ficha.pdf?v={V}">Ficha do estudante (PDF)</a>
          <a href="../../planejamento.html">Voltar ao planejamento</a>
        </div>
      </div>
    </section>

    <section class="slide s-investigacao" aria-label="Pergunta de saída">
      <div class="slide-inner">
        <p class="contexto">Pergunta de saída · individual</p>
        <h2>Qual ideia nasceu das cores bem definidas que o hidrogênio emite?</h2>
        <div class="quiz">
          <div class="opcoes" role="group" aria-label="Alternativas da pergunta de saída">
            <button class="opt" type="button" aria-pressed="false" data-explica="o núcleo veio do espalhamento das partículas alfa.">O núcleo atômico</button>
            <button class="opt" type="button" aria-pressed="false" data-correct>Os níveis de energia do elétron</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="o elétron foi descoberto com os raios catódicos.">A existência do elétron</button>
            <button class="opt" type="button" aria-pressed="false" data-explica="a conservação da massa é uma lei das reações, ligada ao modelo de Dalton.">A conservação da massa</button>
          </div>
          <button class="reveal" type="button" aria-controls="resp-saida" aria-expanded="false">Revelar resposta</button>
          <div class="resposta" aria-live="polite"><p class="answer" id="resp-saida" hidden><strong>Os níveis de energia.</strong> Bohr explicou as linhas do espectro supondo que o elétron só ocupa certos níveis e emite luz ao descer de um para outro.</p></div>
        </div>
      </div>
    </section>
  </main>

  <nav class="controles" aria-label="Controles da apresentação">
    <button id="inicio" type="button" aria-label="Ir para o primeiro slide">Início</button>
    <div class="paginacao">
      <button id="anterior" type="button" aria-label="Voltar um slide">‹</button>
      <output id="count" aria-live="polite" aria-atomic="true"></output>
      <button id="proximo" type="button" aria-label="Avançar">›</button>
    </div>
    <button id="tela-cheia" type="button" aria-pressed="false">Tela cheia</button>
  </nav>
  <div class="progress" aria-hidden="true"><span></span></div>
  <script>
    // Movimento reduzido: pausa as animações SMIL (elétron em espiral).
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {{
      document.querySelectorAll('svg.colapso').forEach(svg => svg.pauseAnimations?.());
    }}
  </script>
</body>
</html>
'''

DESTINO.write_text(HTML, encoding='utf-8')
print(f'ok {DESTINO.relative_to(RAIZ)}')
