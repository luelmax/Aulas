"""Gera a ficha do estudante e o roteiro com gabarito desta aula."""

import argparse
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


TITULO = "Ácidos e bases em água"
SLUG = "acidos-e-bases-em-agua"
RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "atividades" / "1-serie"
VERDE = colors.HexColor("#1B5D50")
VERDE_CLARO = colors.HexColor("#EEF7F2")
VIOLETA = colors.HexColor("#563293")
VIOLETA_CLARO = colors.HexColor("#F2EDFF")
TEXTO = colors.HexColor("#192D2A")
LINHA = colors.HexColor("#8DAC9F")

SETA = '<font name="KaTeXMain">→</font>'
MENOS = '<font name="KaTeXMain">−</font>'
HIDRONIO = "H<sub>3</sub>O<super>+</super>"
HIDROXIDO = f"OH<super>{MENOS}</super>"
HCL = f"HCl(g) + H<sub>2</sub>O(l) {SETA} {HIDRONIO}(aq) + Cl<super>{MENOS}</super>(aq)"
NAOH = f"NaOH(s) {SETA} Na<super>+</super>(aq) + {HIDROXIDO}(aq)"
CALCIO = f"Ca(OH)<sub>2</sub>(s) {SETA} Ca<super>2+</super>(aq) + 2 {HIDROXIDO}(aq)"

ESTILOS = {
    "etiqueta": ParagraphStyle("etiqueta", fontName="Helvetica-Bold", fontSize=9, leading=12,
                                textColor=VERDE, spaceAfter=5),
    "titulo": ParagraphStyle("titulo", fontName="Helvetica-Bold", fontSize=27, leading=30,
                              textColor=TEXTO, spaceAfter=6),
    "secao": ParagraphStyle("secao", fontName="Helvetica-Bold", fontSize=14, leading=17,
                             textColor=VERDE, spaceBefore=12, spaceAfter=6, keepWithNext=True),
    "texto": ParagraphStyle("texto", fontName="Helvetica", fontSize=11, leading=15,
                             textColor=TEXTO, spaceAfter=7),
    "pista": ParagraphStyle("pista", fontName="Helvetica", fontSize=11, leading=15,
                             textColor=VIOLETA, backColor=VIOLETA_CLARO, borderPadding=8,
                             spaceBefore=5, spaceAfter=12),
    "celula": ParagraphStyle("celula", fontName="Helvetica", fontSize=10.5, leading=14,
                              textColor=TEXTO),
}

CASOS = [
    ["Amostra", "Conduz corrente?", "Observação no tornassol"],
    ["A", "Sim", "O papel azul fica vermelho."],
    ["B", "Sim", "O papel vermelho fica azul."],
    ["C", "Sim", "Os dois papéis mantêm suas cores."],
]


def paragrafo(texto, estilo="texto"):
    return Paragraph(texto, ESTILOS[estilo])


def cabecalho(material, subtitulo=None):
    return [
        paragrafo("QUÍMICA  /  1ª SÉRIE  /  3º TRIMESTRE", "etiqueta"),
        paragrafo(TITULO, "titulo"),
        paragrafo(material, "etiqueta"),
        paragrafo(subtitulo) if subtitulo else Spacer(1, 4),
    ]


def tabela(celulas, larguras):
    itens = [
        [paragrafo(f"<b>{coluna}</b>" if indice == 0 else coluna, "celula") for coluna in linha]
        for indice, linha in enumerate(celulas)
    ]
    quadro = Table(itens, colWidths=larguras, hAlign="LEFT", repeatRows=1)
    quadro.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), VERDE_CLARO),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.5, LINHA),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return quadro


def espaco_resposta(quantidade):
    linhas = Table([[""]] * quantidade, colWidths=[475], rowHeights=[18] * quantidade, hAlign="LEFT")
    linhas.setStyle(TableStyle([("LINEBELOW", (0, 0), (0, -1), 0.45, LINHA)]))
    return [linhas, Spacer(1, 7)]


def ficha():
    return [
        *cabecalho("FICHA DO ESTUDANTE", "Nome _______________________________________  Turma ______  Data ___/___/___"),
        paragrafo("1º período · O que acontece em água?", "secao"),
        paragrafo("Duas soluções transparentes conduzem corrente. Uma é ácida e a outra é básica. Que informação você procuraria para distingui-las?", "pista"),
        *espaco_resposta(2),
        paragrafo("<b>1. Leia a equação do HCl.</b> " + HCL),
        paragrafo("Sublinhe o íon que caracteriza o meio ácido. Explique de onde vieram o hidrônio e o cloreto."),
        *espaco_resposta(3),
        paragrafo("<b>2. Leia a equação do NaOH.</b> " + NAOH),
        paragrafo("Identifique o íon que caracteriza o meio básico. Os íons foram formados pela reação com a água ou separados do sólido? Justifique."),
        *espaco_resposta(3),
        paragrafo(f"<b>3. Complete a dissociação da porção que se dissolve.</b> Ca(OH)<sub>2</sub>(s) {SETA} ________ + ________"),
        paragrafo("Use os coeficientes adequados e confira a soma das cargas nos produtos."),
        *espaco_resposta(2),
        PageBreak(),
        *cabecalho("FICHA DO ESTUDANTE"),
        paragrafo("2º período · Das partículas às evidências", "secao"),
        paragrafo("<b>4. Explore a simulação.</b> Compare NaCl e sacarose em água. Descreva as partículas de cada amostra e preveja qual delas deve conduzir melhor nas mesmas condições."),
        *espaco_resposta(3),
        paragrafo("<b>5. Atividade em grupo.</b> O quadro reúne observações de um caso didático."),
        tabela(CASOS, [75, 133, 267]),
        Spacer(1, 7),
        paragrafo("Classifiquem A e B, indiquem os íons característicos e expliquem por que o dado de C é inconclusivo. Proponham uma medida adicional."),
        *espaco_resposta(4),
        paragrafo("<b>6. Amplie a explicação.</b> É possível ter uma solução diluída de um ácido forte? Explique usando os significados de força e concentração."),
        *espaco_resposta(3),
        paragrafo("Bilhete de saída", "secao"),
        paragrafo("Escreva a equação entre HCl e água. Em seguida, explique por que a condução da solução de NaCl não permite classificá-la como básica."),
        *espaco_resposta(3),
    ]


def roteiro():
    return [
        *cabecalho("ROTEIRO DO PROFESSOR", "Funções inorgânicas · Aula 1 · dois períodos sugeridos de 50 minutos"),
        paragrafo("Objetivos e pré-requisitos", "secao"),
        paragrafo("Distinguir hidrônio e hidróxido em meio aquoso, explicar a origem dos íons e interpretar evidências. Retome cátion, ânion, fórmula iônica e conservação de átomos e cargas."),
        paragrafo("Habilidades de referência: EM13CNT101 e EM13CNT104QUI/ES. Use o caso didático e a simulação para conduzir a aula só com o projetor, se necessário."),
        paragrafo("1º período · O que acontece em água?", "secao"),
        tabela([
            ["Tempo", "Slides", "Condução"],
            ["7 min", "1–3", "Apresente o problema. Peça previsões em duplas e registre duas hipóteses."],
            ["8 min", "4–6", "Localize as quatro funções. Retome cargas e compare hidrônio e hidróxido."],
            ["20 min", "7–10", "Acompanhe as equações em etapas. Faça a turma conferir os átomos e as cargas."],
            ["10 min", "11–12", "Compare os processos. Peça a escolha e a justificativa antes de revelar."],
            ["5 min", "13", "Recolha as duas frases de síntese para decidir o que retomar."],
        ], [58, 52, 365]),
        paragrafo("2º período · Das partículas às evidências", "secao"),
        tabela([
            ["Tempo", "Slides", "Condução"],
            ["5 min", "14", "Retome a hipótese da abertura e as duas frases do encontro anterior."],
            ["10 min", "15–16", "Compare antes e depois em duas amostras e varie a quantidade representada."],
            ["8 min", "17–20", "Discuta condutividade, indicador e força. Apresente pH qualitativamente."],
            ["12 min", "21", "Distribua a ficha. Grupos registram conclusão, evidência e limite."],
            ["10 min", "22–24", "Discuta as justificativas, faça a votação de cálcio e sintetize."],
            ["5 min", "25", "Aplique o bilhete de saída individual."],
        ], [58, 52, 365]),
        PageBreak(),
        *cabecalho("GABARITO COMENTADO"),
        paragrafo("Respostas esperadas", "secao"),
        paragrafo(f"<b>1.</b> {HIDRONIO}. A água recebe um próton do HCl e se torna hidrônio. A parte restante do HCl forma o cloreto."),
        paragrafo(f"<b>2.</b> {HIDROXIDO}. O hidróxido e o sódio eram íons no sólido. Na dissociação, ficam separados e hidratados."),
        paragrafo(f"<b>3.</b> {CALCIO}. Há 1 Ca, 2 O e 2 H de cada lado. As cargas +2, {MENOS}1 e {MENOS}1 somam zero."),
        paragrafo("<b>4.</b> NaCl fornece íons sódio e cloreto móveis. A sacarose permanece molecular quando dissolvida. Nas condições do modelo, a solução de NaCl deve conduzir melhor."),
        paragrafo("<b>5.</b> A é ácida (hidrônio) e B é básica (hidróxido), de acordo com as mudanças no tornassol. C também tem íons móveis. Uma solução de sal é compatível com a observação, mas os resultados dos papéis não confirmam neutralidade. Uma medida de pH é uma investigação adicional."),
        paragrafo("<b>6.</b> Sim. Força, no caso de um ácido, descreve sua tendência a ionizar em água. Concentração descreve a quantidade de soluto por volume. Uma solução diluída pode conter um ácido forte."),
        paragrafo("Bilhete de saída", "secao"),
        paragrafo(HCL + f". O íon procurado é {HIDRONIO}. NaCl fornece íons móveis, mas a sua dissociação não fornece o hidróxido que caracteriza a dissolução do NaOH."),
        paragrafo("<b>Critério formativo.</b> Observe se o aluno conservou átomos e cargas, identificou o íon pertinente e distinguiu condução de basicidade. Se houver confusão, retome os casos de NaCl e NaOH no simulador."),
        paragrafo("Referências", "secao"),
        paragrafo("Martha Reis Marques da Fonseca, <i>Química</i>, v. 1, 1ª ed., Ática, 2013, cap. 18, p. 283–293 (numeração impressa). Sedu ES, <i>Orientações Curriculares 2026 — Química</i>, p. 21–22."),
    ]


def rodape(canvas, documento):
    canvas.setStrokeColor(LINHA)
    canvas.line(60, 44, A4[0] - 60, 44)
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(VERDE)
    canvas.drawString(60, 30, "Prof. Luel Maximiano  ·  Sedu ES")
    canvas.drawRightString(A4[0] - 60, 30, str(documento.page))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, default=DESTINO)
    args = parser.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)
    fonte = RAIZ / "assets" / "vendor" / "katex" / "fonts" / "KaTeX_Main-Regular.ttf"
    pdfmetrics.registerFont(TTFont("KaTeXMain", str(fonte)))
    for sufixo, material in (("ficha", ficha), ("roteiro-gabarito", roteiro)):
        arquivo = args.saida / f"{SLUG}-{sufixo}.pdf"
        documento = SimpleDocTemplate(str(arquivo), pagesize=A4, rightMargin=54, leftMargin=54,
                                      topMargin=46, bottomMargin=58, title=TITULO,
                                      author="Aulas de Química — Prof. Luel Maximiano")
        documento.build(material(), onFirstPage=rodape, onLaterPages=rodape)


if __name__ == "__main__":
    main()
