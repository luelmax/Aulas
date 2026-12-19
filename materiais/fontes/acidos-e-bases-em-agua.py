"""Gera a ficha do estudante e o roteiro com gabarito desta aula."""

import argparse
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


TITULO = "Funções inorgânicas: ácidos e bases"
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
        *cabecalho("FICHA DO ESTUDANTE · AULA 5", "Nome _______________________________________  Turma ______  Data ___/___/___"),
        paragrafo("1º período · Definições e classificação dos ácidos", "secao"),
        paragrafo("O que o suco de limão e o leite de magnésia têm em comum? Que pista permite distinguir o caráter ácido do básico?", "pista"),
        *espaco_resposta(2),
        paragrafo("<b>1. Compare os processos.</b> Observe as duas equações."),
        paragrafo(HCL),
        paragrafo(NAOH),
        paragrafo("Indique o íon característico de cada meio. Explique em qual caso os íons se formam e em qual já existiam no sólido."),
        *espaco_resposta(4),
        paragrafo("<b>2. Calcule o grau de ionização.</b> Num esquema com 20 unidades de ácido inicialmente dissolvidas, 8 se ionizam. Expresse o grau em fração e em porcentagem. Explique por que a comparação exige as mesmas condições."),
        *espaco_resposta(4),
        paragrafo("<b>3. Classifique.</b> Para HNO<sub>3</sub>, H<sub>2</sub>S e H<sub>3</sub>PO<sub>4</sub>, indique se são hidrácidos ou oxiácidos e conte os hidrogênios ionizáveis. Por que H<sub>3</sub>PO<sub>3</sub> tem dois, embora sua fórmula registre três hidrogênios?"),
        *espaco_resposta(4),
        PageBreak(),
        *cabecalho("FICHA DO ESTUDANTE · AULA 5"),
        paragrafo("2º período · Aplicações, fórmulas e nomenclatura", "secao"),
        paragrafo("<b>4. Nomeie os ácidos.</b> Indique também qual fórmula é de um hidrácido."),
        tabela([
            ["Fórmula", "Nome"],
            ["HBr", ""], ["HNO<sub>2</sub>", ""], ["HClO<sub>4</sub>", ""], ["H<sub>2</sub>CO<sub>3</sub>", ""],
        ], [112, 363]),
        Spacer(1, 8),
        paragrafo("Explique por que o nome de HNO<sub>2</sub> termina em -oso e o de HNO<sub>3</sub> em -ico."),
        *espaco_resposta(3),
        paragrafo("<b>5. Nomeie e classifique os hidróxidos.</b> Use os numerais romanos quando a carga do cátion variar."),
        tabela([
            ["Fórmula", "Nome de Stock", "Mono, di ou tribase?"],
            ["KOH", "", ""], ["Ba(OH)<sub>2</sub>", "", ""], ["Fe(OH)<sub>2</sub>", "", ""], ["Fe(OH)<sub>3</sub>", "", ""],
        ], [112, 213, 150]),
        Spacer(1, 8),
        paragrafo("<b>6. Conecte à vida cotidiana.</b> Escolha um dos ácidos e uma das bases ilustrados na aula. Escreva fórmula, nome e uma aplicação para cada um."),
        *espaco_resposta(4),
        PageBreak(),
        *cabecalho("FICHA DO ESTUDANTE · AULA 5"),
        paragrafo("3º período · Teorias e interpretação de evidências", "secao"),
        paragrafo("<b>7. Identifique os papéis.</b> Na reação entre NH<sub>3</sub> e H<sub>2</sub>O que forma amônio e hidróxido, diga quem doa e quem recebe o próton. Na reação entre NH<sub>3</sub> e BF<sub>3</sub>, diga quem fornece e quem aceita o par de elétrons."),
        *espaco_resposta(4),
        paragrafo("<b>8. Atividade em grupo.</b> Analise as observações de um caso didático."),
        tabela(CASOS, [75, 133, 267]),
        Spacer(1, 8),
        paragrafo("Classifiquem A e B, indiquem o íon característico de cada meio e expliquem que informação adicional ajudaria a classificar C."),
        *espaco_resposta(4),
        paragrafo("Síntese individual", "secao"),
        paragrafo("Escolha um exemplo da aula. Explique o que se transfere ou que íon aparece em água e identifique o modelo que sustenta sua resposta."),
        *espaco_resposta(4),
    ]


def roteiro():
    return [
        *cabecalho("ROTEIRO DO PROFESSOR · AULA 5", "Funções inorgânicas · Ácidos e bases · três períodos sugeridos de 50 minutos"),
        paragrafo("Objetivos", "secao"),
        paragrafo("Comparar modelos ácido-base, classificar e nomear compostos e relacionar as fórmulas a aplicações. Habilidades de referência: EM13CNT101 e EM13CNT104QUI/ES."),
        paragrafo("1º período · Definições e ácidos", "secao"),
        tabela([
            ["Tempo", "Slides", "Condução"],
            ["7 min", "1–4", "Pergunta de abertura. Cada estudante anota C ou D para as três frases de previsão (slide 3)."],
            ["20 min", "5–11", "Funções, Arrhenius, ionização do HCl passo a passo, dissociação, propriedades e simulação."],
            ["20 min", "12–18", "H ionizáveis, ionização em etapas, grau de ionização e a diferença entre força e concentração."],
            ["3 min", "19", "Pausa: anuncie as três questões de retomada (ficha, questões 1 a 3)."],
        ], [58, 52, 365]),
        paragrafo("2º período · Aplicações, nomes e bases", "secao"),
        tabela([
            ["Tempo", "Slides", "Condução"],
            ["5 min", "19", "Retomada oral das três questões do fim do período anterior."],
            ["22 min", "20–26", "Aplicações, fórmulas, nomes de hidrácidos e oxiácidos; exemplo resolvido (ácido sulfuroso) em passos."],
            ["12 min", "27–30", "Classificação, força, solubilidade e aplicações das bases; segurança com soda cáustica."],
            ["11 min", "31–33", "Nomenclatura das bases e exemplo resolvido (hidróxido de alumínio). Anuncie a retomada (slide 34)."],
        ], [58, 52, 365]),
        paragrafo("3º período · Teorias, exercícios e síntese", "secao"),
        tabela([
            ["Tempo", "Slides", "Condução"],
            ["4 min", "34", "Retomada oral: -oso e -ico, ferro(II) e ferro(III), exemplos do cotidiano."],
            ["12 min", "35–37", "Compare o papel da água e a transferência de próton ou de par eletrônico."],
            ["13 min", "38–41", "Vote nas respostas e peça justificativas antes de revelar. Ao revelar, a tela marca a correta e comenta a opção escolhida."],
            ["11 min", "42–43", "Atividade em grupo com observações de tornassol e condutividade."],
            ["10 min", "44–46", "Volte às previsões do slide 3, faça a síntese e a pergunta de saída individual."],
        ], [58, 52, 365]),
        PageBreak(),
        *cabecalho("GABARITO COMENTADO · AULA 5"),
        paragrafo("Respostas esperadas", "secao"),
        paragrafo(f"<b>1.</b> {HIDRONIO} caracteriza o meio ácido e {HIDROXIDO}, o básico. O primeiro se forma quando a água recebe o próton do HCl. No NaOH, sódio e hidróxido se separam do sólido."),
        paragrafo("<b>2.</b> Grau de ionização = 8/20 = 0,40 = 40%. O grau depende das condições, incluindo concentração e temperatura."),
        paragrafo("<b>3.</b> HNO<sub>3</sub>: oxiácido, monoácido. H<sub>2</sub>S: hidrácido, diácido. H<sub>3</sub>PO<sub>4</sub>: oxiácido, triácido. No H<sub>3</sub>PO<sub>3</sub>, apenas dois H estão ligados a O; o H ligado diretamente a P não participa dessas ionizações."),
        paragrafo("<b>4.</b> HBr: ácido bromídrico (hidrácido). HNO<sub>2</sub>: ácido nitroso. HClO<sub>4</sub>: ácido perclórico. H<sub>2</sub>CO<sub>3</sub>: ácido carbônico. Nos ácidos nitroso e nítrico, o NOX do N é +3 e +5, respectivamente."),
        paragrafo("<b>5.</b> KOH: hidróxido de potássio, monobase. Ba(OH)<sub>2</sub>: hidróxido de bário, dibase. Fe(OH)<sub>2</sub>: hidróxido de ferro(II), dibase. Fe(OH)<sub>3</sub>: hidróxido de ferro(III), tribase. Ferro(II) também é ferroso; ferro(III), férrico."),
        paragrafo("<b>6.</b> Respostas possíveis: HCl, ácido clorídrico, no suco gástrico; NaOH, hidróxido de sódio, na fabricação de sabões. Aceite os demais exemplos quando fórmula, nome e aplicação forem coerentes."),
        paragrafo("<b>7.</b> Na reação com amônia, H<sub>2</sub>O doa o próton e NH<sub>3</sub> o aceita, pelo modelo de Brønsted–Lowry. Na reação com BF<sub>3</sub>, NH<sub>3</sub> fornece o par de elétrons e BF<sub>3</sub> o aceita, pelo modelo de Lewis."),
        paragrafo("<b>8.</b> A é ácida e B básica, pelas mudanças no tornassol. Indicam-se hidrônio e hidróxido, respectivamente. Em C, a corrente indica íons móveis. Os papéis, sozinhos, não confirmam neutralidade. Meça o pH para obter informação adicional."),
        paragrafo("<b>Previsões (slide 3).</b> As três frases são falsas. 1: CH<sub>4</sub> tem H e não é ácido; no H<sub>3</sub>PO<sub>3</sub>, um H não se ioniza. 2: força é a tendência a ionizar; concentração é a quantidade por volume. 3: NaOH é corrosivo; o risco depende da substância, da força e da concentração."),
        paragrafo("<b>Pergunta de saída.</b> A solução de HCl, ácido forte e quase totalmente ionizado. O ácido acético é fraco; com a mesma concentração, forma menos H<sub>3</sub>O<sup>+</sup>."),
        paragrafo("Como avaliar a síntese", "secao"),
        paragrafo("A resposta deve indicar o processo ou a partícula característica, identificar o modelo e usar um exemplo da aula. Se a turma confundir hidratação com formação de íons, compare HCl e NaOH novamente na simulação."),
        paragrafo("<b>Referências:</b> Prof. Luel Maximiano, <i>Aula 5 — Funções Inorgânicas</i>; Martha Reis Marques da Fonseca, <i>Química</i>, v. 1, Ática, 2013, cap. 18; Sedu ES, <i>Orientações Curriculares 2026 — Química</i>, p. 21–22."),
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
