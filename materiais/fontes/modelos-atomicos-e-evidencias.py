"""Gera a ficha do estudante, a lista de exercícios e o roteiro com gabarito de
Modelos atômicos e evidências (1ª série). As contas do gabarito são feitas aqui."""

import argparse
from pathlib import Path

from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


TITULO = "Modelos atômicos e evidências"
SLUG = "modelos-atomicos-e-evidencias"
RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "atividades" / "1-serie"
VERDE = colors.HexColor("#1B5D50")
VERDE_CLARO = colors.HexColor("#EEF7F2")
VIOLETA = colors.HexColor("#563293")
VIOLETA_CLARO = colors.HexColor("#F2EDFF")
TEXTO = colors.HexColor("#192D2A")
LINHA = colors.HexColor("#8DAC9F")
AZUL = colors.HexColor("#174D7A")

MENOS = "−"
SETA = "→"
VEZES = "×"
ESPECIAIS = "−→×≈"
E_CARGA = 1.60  # ×10⁻¹⁹ C, valor usado na aula


def pot(exp):
    return f"10<super>{exp.replace('-', MENOS)}</super>"


def virg(x, casas=2):
    return f"{x:.{casas}f}".replace(".", ",")


# ---------- contas do gabarito ----------
def n_cargas(q):
    return q / E_CARGA


def lambda_nm(ni, nf=2):
    de = 13.6 * (1 / nf ** 2 - 1 / ni ** 2)
    return de, 1239.84 / de


GOTA_FICHA = 4.80
GOTAS_LISTA = [3.20, 9.61, 11.20]
assert all(abs(n_cargas(q) - round(n_cargas(q))) < 0.02 for q in [GOTA_FICHA, *GOTAS_LISTA])
DE_3, L_3 = lambda_nm(3)
DE_5, L_5 = lambda_nm(5)

ESTILOS = {
    "etiqueta": ParagraphStyle("etiqueta", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=VERDE, spaceAfter=4),
    "titulo": ParagraphStyle("titulo", fontName="Helvetica-Bold", fontSize=24, leading=27, textColor=TEXTO, spaceAfter=4),
    "secao": ParagraphStyle("secao", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=VERDE, spaceBefore=10, spaceAfter=5, keepWithNext=True),
    "texto": ParagraphStyle("texto", fontName="Helvetica", fontSize=11, leading=15, textColor=TEXTO, spaceAfter=6),
    "item": ParagraphStyle("item", fontName="Helvetica", fontSize=11, leading=15, textColor=TEXTO, leftIndent=14, spaceAfter=3),
    "pista": ParagraphStyle("pista", fontName="Helvetica", fontSize=11, leading=15, textColor=VIOLETA, backColor=VIOLETA_CLARO, borderPadding=7, spaceBefore=4, spaceAfter=10),
    "quadro": ParagraphStyle("quadro", fontName="Helvetica", fontSize=11, leading=15.5, textColor=TEXTO, spaceAfter=4),
    "celula": ParagraphStyle("celula", fontName="Helvetica", fontSize=10, leading=13, textColor=TEXTO),
    "cab": ParagraphStyle("cab", fontName="Helvetica", fontSize=10, leading=13, textColor=TEXTO),
}


def p(texto, estilo="texto"):
    """Símbolos que a Helvetica não tem saem na fonte do KaTeX."""
    for c in ESPECIAIS:
        texto = texto.replace(c, f'<font name="KaTeXMain">{c}</font>')
    return Paragraph(texto, ESTILOS[estilo])


def cabecalho_aluno(material):
    """Cabeçalho geral, para qualquer escola e professor (Padrões do AGENTS.md)."""
    linha = lambda rotulo, largura: f"<b>{rotulo}:</b> " + "_" * largura
    campos = Table([
        [p(linha("Escola", 46), "cab"), p(linha("Data", 12), "cab")],
        [p(linha("Professor(a)", 46), "cab"), p(linha("Turma", 11), "cab")],
        [p(linha("Aluno(a)", 50), "cab"), p(linha("Nota", 12), "cab")],
        [p("<b>Disciplina:</b> Química", "cab"), p("", "cab")],
    ], colWidths=[340, 147], hAlign="LEFT")
    campos.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, LINHA), ("TOPPADDING", (0, 0), (-1, -1), 4),
                                ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("LEFTPADDING", (0, 0), (-1, -1), 7)]))
    return [campos, Spacer(1, 8), p(f"{material} · {TITULO}", "titulo") if len(material) + len(TITULO) < 44 else p(f"{material} · {TITULO}", "secao"), Spacer(1, 2)]


def cabecalho_professor(material, subtitulo=None):
    return [p("QUÍMICA  /  1ª SÉRIE  /  1º TRIMESTRE", "etiqueta"), p(TITULO, "titulo"), p(material, "etiqueta"),
            p(subtitulo) if subtitulo else Spacer(1, 4)]


def tabela(celulas, larguras, cabeca=True):
    itens = [[p(f"<b>{c}</b>" if (i == 0 and cabeca) else c, "celula") for c in linha] for i, linha in enumerate(celulas)]
    t = Table(itens, colWidths=larguras, hAlign="LEFT", repeatRows=1 if cabeca else 0)
    estilo = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.5, LINHA),
              ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 7)]
    if cabeca:
        estilo.append(("BACKGROUND", (0, 0), (-1, 0), VERDE_CLARO))
    t.setStyle(TableStyle(estilo))
    return t


def linhas(n):
    t = Table([[""]] * n, colWidths=[487], rowHeights=[19] * n, hAlign="LEFT")
    t.setStyle(TableStyle([("LINEBELOW", (0, 0), (0, -1), 0.45, LINHA)]))
    return [t, Spacer(1, 6)]


def caixa_quadro(blocos):
    """Quadro para o caderno: caixa com borda verde."""
    t = Table([[blocos]], colWidths=[487], hAlign="LEFT")
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 1.2, VERDE), ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    return t


# ---------- figura: trajetórias da caixa misteriosa ----------
def seta(d, x1, y1, x2, y2, cor=AZUL):
    d.add(Line(x1, y1, x2, y2, strokeColor=cor, strokeWidth=1.6))
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    pts = [x2, y2, x2 - 8 * math.cos(a - 0.4), y2 - 8 * math.sin(a - 0.4), x2 - 8 * math.cos(a + 0.4), y2 - 8 * math.sin(a + 0.4)]
    d.add(Polygon(pts, fillColor=cor, strokeColor=cor))


def figura_caixa():
    """Peça escondida: losango centrado em (150, 110), meia-diagonal 40 (só o gabarito revela).
    Bolinha que sobe em x bate na face inclinada em y = 110 − (40 − |x − 150|) e sai na horizontal."""
    d = Drawing(330, 250)
    d.add(Rect(15, 20, 300, 200, strokeColor=TEXTO, fillColor=colors.HexColor("#F6F2EA"), strokeWidth=1.5))
    entradas = [45, 75, 105, 135, 150, 165, 180, 195, 225, 255, 285]
    for k, x in enumerate(entradas, start=1):
        d.add(String(x, 5, str(k), fontName="Helvetica-Bold", fontSize=9, textAnchor="middle", fillColor=TEXTO))
        cx, cy = 165, 120   # centro do losango no desenho
        dx = abs(x - cx)
        if dx >= 40:
            seta(d, x, 20, x, 218)
        elif dx == 0:
            seta(d, x, 20, x, cy - 40 - 2)
            seta(d, x - 4, cy - 42, x - 4, 22, colors.HexColor("#B5442C"))
        else:
            y = cy - (40 - dx)
            seta(d, x, 20, x, y)
            if x < cx:
                seta(d, x, y, 17, y)
            else:
                seta(d, x, y, 313, y)
    d.add(String(165, 232, "Entradas por baixo (1 a 11). A bolinha 6 voltou pelo mesmo caminho.", fontName="Helvetica", fontSize=8.5, textAnchor="middle", fillColor=TEXTO))
    return d


# ---------- ficha do estudante ----------
def ficha():
    return [
        *cabecalho_aluno("Ficha"),
        p("1º período · Dalton e Thomson", "secao"),
        p("<b>Previsão.</b> Antes da aula, marque C (concordo) ou D (discordo). No fim, corrija.", "texto"),
        tabela([["Frase", "Antes", "Depois"],
                ["1. O átomo é um Sistema Solar em miniatura, de verdade.", "", ""],
                ["2. Quando um modelo é substituído, é porque estava todo errado.", "", ""],
                ["3. Os modelos atômicos foram desenhados a partir de fotos do átomo.", "", ""]], [367, 60, 60]),
        Spacer(1, 6),
        p("<b>1.</b> Numa reação em frasco fechado, a massa antes e depois é a mesma. Explique esse fato usando a ideia de Dalton de que os átomos só se rearranjam."),
        *linhas(3),
        p("<b>2.</b> Na ampola de Crookes, o feixe que sai do cátodo se curva para a placa positiva e o resultado não muda quando se troca o metal ou o gás. Que duas conclusões Thomson tirou disso?"),
        *linhas(3),
        p(f"<b>3.</b> Uma gota de óleo tem carga de {virg(GOTA_FICHA)} {VEZES} {pot('-19')} C. Sabendo que a carga elementar vale {virg(E_CARGA)} {VEZES} {pot('-19')} C, quantas cargas elementares ela tem? Mostre a conta."),
        *linhas(2),
        p("2º período · Rutherford", "secao"),
        p("<b>4.</b> Complete a tabela do experimento da folha de ouro."),
        tabela([["Observação", "Conclusão sobre o átomo"],
                ["A maioria das partículas alfa atravessou em linha reta.", ""],
                ["Algumas foram desviadas.", ""],
                ["Raras voltaram.", ""]], [230, 257]),
        Spacer(1, 6),
        p("<b>5.</b> Se o núcleo de um átomo tivesse 1 cm, qual seria, aproximadamente, o tamanho do átomo? Compare com algo que você conhece."),
        *linhas(2),
        p("<b>6.</b> Que problema o modelo de Rutherford tinha, segundo a física da época?"),
        *linhas(2),
        p("Atividade em grupo · A caixa misteriosa", "secao"),
        p("Rolem bolinhas por entradas diferentes e registrem por onde cada uma sai. Sem material, usem as trajetórias abaixo, obtidas por outro grupo.", "pista"),
        tabela([["Entrada", "Saída (lado e altura)", "Entrada", "Saída (lado e altura)"]] + [["", "", "", ""] for _ in range(6)], [55, 188, 55, 189]),
        Spacer(1, 6),
        figura_caixa(),
        p("<b>7.</b> Desenhem, na figura, a forma e a posição prováveis da peça escondida. Que entrada foi mais útil? Por quê?"),
        *linhas(3),
        p("3º período · Bohr e os espectros", "secao"),
        p("<b>8.</b> O elétron do hidrogênio desce do nível 3 para o nível 2. Ele absorve ou emite luz? Use os níveis: n = 3, −1,51 eV; n = 2, −3,40 eV. Calcule a energia envolvida."),
        *linhas(3),
        p("<b>9.</b> Por que o espectro do hidrogênio é formado por linhas, e não por um arco-íris contínuo?"),
        *linhas(2),
        p("Síntese individual", "secao"),
        p("Escolha um dos modelos. Escreva a evidência que o motivou e o que ele mudou em relação ao modelo anterior."),
        *linhas(4),
    ]


# ---------- lista de exercícios ----------
def lista():
    q = GOTAS_LISTA
    return [
        *cabecalho_aluno("Lista"),
        p("Questões 1 a 7: marque a alternativa correta. Questões 8 a 10: responda com suas palavras.", "pista"),
        p("<b>1.</b> Uma cientista mede a massa de um frasco fechado com vinagre e bicarbonato antes e depois da reação: 152,0 g nas duas medidas. Esse resultado apoia diretamente:"),
        p("(A) o modelo de Bohr  (B) a conservação da massa  (C) a existência do núcleo  (D) a existência do elétron", "item"),
        p("<b>2.</b> No modelo de Dalton, o átomo é:"),
        p("(A) uma esfera maciça e indivisível  (B) uma esfera positiva com elétrons  (C) um núcleo com eletrosfera  (D) um núcleo com níveis de energia", "item"),
        p("<b>3.</b> Um feixe numa ampola se curva em direção à placa negativa. Pelas ideias da aula, o feixe é formado por partículas:"),
        p("(A) negativas  (B) positivas  (C) sem carga  (D) de luz", "item"),
        p(f"<b>4.</b> Três gotas de óleo têm cargas de {virg(q[0])}, {virg(q[1])} e {virg(q[2])} {VEZES} {pot('-19')} C. O número de cargas elementares em cada uma é, respectivamente:"),
        p("(A) 2, 6 e 7  (B) 3, 9 e 11  (C) 2, 5 e 7  (D) 1, 3 e 4", "item"),
        p("<b>5.</b> No experimento da folha de ouro, a observação que mostrou que a carga positiva ocupa uma região muito pequena foi:"),
        p("(A) a maioria atravessar reto  (B) raras partículas voltarem  (C) a folha esquentar  (D) a tela brilhar", "item"),
        p("<b>6.</b> Fogos de artifício vermelhos costumam conter compostos de estrôncio. A cor vermelha é explicada, pelo modelo de Bohr, porque:"),
        p("(A) o núcleo do estrôncio é vermelho  (B) os elétrons, ao voltar para níveis mais baixos, emitem luz de energia definida  (C) os elétrons giram mais rápido  (D) o estrôncio absorve todas as cores", "item"),
        p("<b>7.</b> Sobre os modelos atômicos, é correto afirmar:"),
        p("(A) cada modelo novo foi deduzido de fotos do átomo  (B) um modelo substituído não tem mais nenhuma utilidade  (C) cada modelo explicava as evidências da sua época e mudou diante de evidências novas  (D) o modelo de Rutherford explica o espectro de linhas", "item"),
        p("<b>8.</b> Explique, com o exemplo da formação da água (2 H<sub>2</sub> + O<sub>2</sub> " + SETA + " 2 H<sub>2</sub>O), por que a massa se conserva numa reação."),
        *linhas(3),
        p(f"<b>9.</b> O elétron do hidrogênio desce do nível 5 (−0,54 eV) para o nível 2 (−3,40 eV). Calcule a energia da luz emitida e diga se ela é maior ou menor que a do salto de 3 para 2 ({virg(DE_3)} eV). Qual das duas luzes está mais perto do violeta?"),
        *linhas(3),
        p("<b>10.</b> Um colega diz: “o átomo é igual ao Sistema Solar, porque os elétrons giram como planetas”. Escreva o que está certo e o que está errado nessa comparação."),
        *linhas(4),
    ]


# ---------- roteiro, quadro e gabarito ----------
def roteiro():
    return [
        *cabecalho_professor("ROTEIRO DO PROFESSOR", "Três períodos sugeridos de 50 minutos, com duas pausas para retomada."),
        p("Objetivos e habilidade", "secao"),
        p("Relacionar cada modelo atômico (Dalton, Thomson, Rutherford, Bohr) à evidência que o motivou, interpretar raios catódicos, gotas de óleo, espalhamento de partículas alfa e o espectro do hidrogênio, e reconhecer modelos como representações que mudam com evidências novas. Habilidade: <b>EM13CNT201QUI/ES</b> (Sedu ES, OC 2026, p. 15)."),
        p("1º período · Dalton e Thomson", "secao"),
        tabela([["Tempo", "Slides", "Condução"],
                ["8 min", "1–4", "Caixa lacrada: peça hipóteses e o que nunca terão certeza. Previsões C/D no caderno."],
                ["6 min", "5–6", "O que é um modelo; ideias antigas (Grécia e Índia) sem experimentos."],
                ["12 min", "7–9", "Leis das massas, rearranjo de átomos em passos (conte os átomos com a turma) e modelo de Dalton."],
                ["12 min", "10–11", "Ampola de Crookes em quatro passos: peça uma previsão antes de cada passo. Modelo de Thomson."],
                ["10 min", "12–14", "Gotas de Millikan, exemplo resolvido e o modelo antigo que não é jogado fora."],
                ["2 min", "15", "Anuncie a retomada (ficha, questões 1 a 3)."]], [52, 50, 385]),
        p("2º período · Rutherford", "secao"),
        tabela([["Tempo", "Slides", "Condução"],
                ["5 min", "15", "Retomada oral das três perguntas."],
                ["8 min", "16–17", "Aparato da folha de ouro e previsão em duplas pelo modelo de Thomson."],
                ["12 min", "18", "Simulação: rode Thomson por 30 s, depois Rutherford. Compare as contagens; leia a nota de escala."],
                ["10 min", "19–20", "Três observações e três conclusões; escala do estádio (faça a conta com a turma)."],
                ["13 min", "21–22", "Modelo de Rutherford, o colapso previsto e por que o átomo não é um Sistema Solar."],
                ["2 min", "23", "Anuncie a retomada (ficha, questões 4 a 6)."]], [52, 50, 385]),
        p("3º período · Bohr, exercícios e síntese", "secao"),
        tabela([["Tempo", "Slides", "Condução"],
                ["4 min", "23", "Retomada oral."],
                ["10 min", "24–26", "Espectros contínuo e de linhas; escada × rampa; simulação: faça os quatro saltos e compare com o espectro do slide 24."],
                ["6 min", "27–29", "Exemplo resolvido (4 → 2), aplicações e linha do tempo."],
                ["10 min", "30–33", "Quatro exercícios: votação, justificativa e só depois revelar."],
                ["12 min", "34–35", "Caixa misteriosa em grupos e discussão."],
                ["8 min", "36–38", "Volta às previsões, síntese e pergunta de saída."]], [52, 50, 385]),
        PageBreak(),
        *cabecalho_professor("QUADRO PARA O CADERNO", "Dois quadros por período. O caderno deve bastar para estudar sem os slides. Tempo de cópia: cerca de 8 a 10 minutos por quadro."),
        p("Quadro 1 · Modelo científico e Dalton", "secao"),
        caixa_quadro([
            p("<b>Modelo científico:</b> representação simplificada que explica evidências e permite previsões. Muda quando surge uma evidência que ele não explica.", "quadro"),
            p("<b>Leis das massas</b> (evidências de Dalton): conservação da massa (Lavoisier) e proporções definidas (Proust). Água: cerca de 1 g de H para 8 g de O.", "quadro"),
            p(f"<b>Modelo de Dalton (1808):</b> átomo = esfera maciça e indivisível. Desenhe bolinhas cheias iguais para um elemento e bolinhas de outro tamanho para outro. Reação = rearranjo: 2 H<sub>2</sub> + O<sub>2</sub> {SETA} 2 H<sub>2</sub>O (4 H e 2 O antes e depois).", "quadro"),
            p("<b>Atenção:</b> os átomos não se criam nem se destroem numa reação; só trocam de parceiro.", "quadro"),
        ]),
        p("Quadro 2 · Elétron: Thomson e Millikan", "secao"),
        caixa_quadro([
            p("<b>Ampola de Crookes:</b> o raio sai do cátodo (−), anda em linha reta (faz sombra) e se curva para a placa (+) → partícula <b>negativa</b>, igual em qualquer metal ou gás → <b>elétron</b> (Thomson, 1897).", "quadro"),
            p("<b>Modelo de Thomson (1904):</b> esfera de carga positiva com elétrons espalhados; carga total zero. Explica a eletrização (ganho ou perda de elétrons).", "quadro"),
            p(f"<b>Millikan:</b> toda carga é um número inteiro de vezes e ≈ {virg(E_CARGA)} {VEZES} {pot('-19')} C. Exemplo: 8,01 {VEZES} {pot('-19')} C ÷ 1,60 {VEZES} {pot('-19')} C ≈ 5 elétrons.", "quadro"),
        ]),
        p("Quadro 3 · Rutherford", "secao"),
        caixa_quadro([
            p("<b>Experimento (1909–1911):</b> partículas alfa (+, pesadas) contra uma folha fina de ouro. Desenho: fonte → folha → tela circular.", "quadro"),
            p("Maioria atravessa reto → átomo quase todo <b>vazio</b>. Algumas desviam → região <b>positiva</b>. Raras voltam (≈ 1 em 8 000) → região <b>minúscula e densa</b>: o núcleo.", "quadro"),
            p("<b>Escala:</b> átomo 10 000 a 100 000 vezes maior que o núcleo. Núcleo de 1 cm → átomo de 100 m a 1 km (um estádio).", "quadro"),
        ]),
        p("Quadro 4 · O modelo planetário e seu problema", "secao"),
        caixa_quadro([
            p("<b>Modelo de Rutherford (1911):</b> núcleo pequeno, positivo e denso; elétrons girando na eletrosfera.", "quadro"),
            p("<b>Problema:</b> pela física da época, o elétron perderia energia e cairia em espiral no núcleo. Os átomos, porém, são estáveis.", "quadro"),
            p("<b>Atenção:</b> o átomo não é um Sistema Solar de verdade: a atração é elétrica, e o desenho é uma analogia.", "quadro"),
        ]),
        p("Quadro 5 · Espectros", "secao"),
        caixa_quadro([
            p("<b>Espectro contínuo:</b> filamento quente, todas as cores. <b>Espectro de linhas:</b> gás excitado, só algumas cores, sempre as mesmas para cada elemento.", "quadro"),
            p(f"Hidrogênio (visível): linhas em {round(lambda_nm(6)[1])}, {round(lambda_nm(5)[1])}, {round(lambda_nm(4)[1])} e {round(lambda_nm(3)[1])} nm (violeta, azul-violeta, azul-esverdeada, vermelha).", "quadro"),
            p("<b>Aplicações:</b> teste de chama, fogos de artifício, lâmpadas de sódio, composição das estrelas.", "quadro"),
        ]),
        p("Quadro 6 · Modelo de Bohr", "secao"),
        caixa_quadro([
            p("<b>Bohr (1913):</b> o elétron só ocupa certos <b>níveis de energia</b> (escada, não rampa). Parado num nível, não emite.", "quadro"),
            p(f"Absorve energia → sobe. Volta → emite luz com energia = diferença entre os níveis. Exemplo: 4 {SETA} 2: −0,85 − (−3,40) = 2,55 eV → luz de 486 nm.", "quadro"),
            p("<b>Linha do tempo:</b> Dalton (massas) → Thomson (elétron) → Rutherford (núcleo) → Bohr (níveis) → modelo atual (nuvem eletrônica).", "quadro"),
        ]),
        PageBreak(),
        *cabecalho_professor("ATIVIDADE EXPERIMENTAL INVESTIGATIVA"),
        p("A caixa misteriosa (15 min + 5 min de discussão)", "secao"),
        p("<b>Pergunta:</b> é possível descobrir a forma de um objeto que não se vê, só pelos desvios de bolinhas lançadas contra ele?"),
        p("<b>Materiais por grupo:</b> tampa de caixa de sapato (ou caixa rasa) com a abertura para baixo; uma peça de papelão grosso ou EVA colada no fundo (triângulo, losango, círculo, retângulo, cada grupo com uma); 3 bolinhas de gude; folha de registro (ficha)."),
        p("<b>Preparo:</b> cole as peças antes da aula, longe dos alunos. Deixe frestas nos quatro lados para as bolinhas entrarem e saírem."),
        p("<b>Procedimento:</b> 1) lancem as bolinhas por uma lateral, de pelo menos 8 posições diferentes; 2) anotem por onde cada uma sai; 3) façam um desenho da peça; 4) lancem mais bolinhas para testar o desenho; 5) só no fim, comparem com o colega de outro grupo que tem a mesma forma."),
        p("<b>Segurança:</b> bolinhas no chão causam quedas: recolham todas ao final. Lançamentos rasteiros, sem força."),
        p("<b>Sem material:</b> use as trajetórias da ficha (peça escondida: losango). <b>Gabarito:</b> as bolinhas 4 e 5 saem pela esquerda e as 7 e 8 pela direita, e quanto mais perto do centro é a entrada, mais baixa é a saída: as faces de baixo são inclinadas e se encontram numa ponta. A 6 bate na ponta e volta. As demais passam reto, o que limita a largura da peça."),
        p("<b>Ligação com a aula:</b> como Rutherford, os alunos deduzem forma e posição pelos desvios. Discuta: mais lançamentos aumentam a confiança, mas o desenho continua sendo um modelo."),
        p("Dúvidas comuns e como responder", "secao"),
        p("• <b>“Se o átomo é quase vazio, por que não atravesso a parede?”</b> Os elétrons dos átomos da mão e da parede se repelem eletricamente; o vazio não quer dizer que nada atua ali.", "item"),
        p("• <b>“Então Dalton estava errado?”</b> Não para o que ele explicava: massas e proporções. Ele não tinha como saber das partes internas.", "item"),
        p("• <b>“O elétron pula porque quer?”</b> Ele sobe só quando recebe energia (calor, eletricidade, luz) e desce emitindo exatamente a diferença.", "item"),
        p("• <b>“O desenho do átomo é como ele é de verdade?”</b> Todos os desenhos são modelos, sem escala. O núcleo, em escala, seria invisível no desenho.", "item"),
        p("Plano B (sem projetor)", "secao"),
        p("Use os seis quadros e desenhe no quadro: a ampola com as placas, o aparato de Rutherford com a tela circular e a escada de níveis. A caixa misteriosa funciona sem projetor. Para o espectro, um CD visto contra uma lâmpada mostra o espectro contínuo."),
        PageBreak(),
        *cabecalho_professor("GABARITO COMENTADO"),
        p("Ficha do estudante", "secao"),
        p("<b>Previsões:</b> as três frases são falsas (veja o slide 36)."),
        p("<b>1.</b> Os átomos dos reagentes são os mesmos dos produtos, só rearranjados; se nenhum átomo entra, sai, some ou aparece, a massa total fica igual."),
        p("<b>2.</b> O feixe é formado por partículas negativas (atraídas pela placa +) e essa partícula existe em toda matéria, pois não depende do metal nem do gás: o elétron."),
        p(f"<b>3.</b> n = {virg(GOTA_FICHA)} ÷ {virg(E_CARGA)} = {virg(n_cargas(GOTA_FICHA), 1)} → <b>{round(n_cargas(GOTA_FICHA))} cargas elementares</b>."),
        p("<b>4.</b> Átomo quase todo vazio; existe uma região positiva que repele as alfas; essa região é minúscula e concentra quase toda a massa (núcleo)."),
        p("<b>5.</b> Entre 100 m e 1 km (1 cm × 10 000 a 1 cm × 100 000): um estádio de futebol ou mais."),
        p("<b>6.</b> Um elétron girando perderia energia emitindo luz e cairia em espiral no núcleo; o átomo não seria estável, o que contraria a observação."),
        p("<b>7.</b> Losango (quadrado girado) no centro da caixa. A entrada 6 é a mais informativa: voltar indica uma face ou ponta de frente para a bolinha. Aceite justificativas coerentes com o desenho."),
        p(f"<b>8.</b> Emite (desce de nível). Energia = −1,51 − (−3,40) = {virg(DE_3)} eV (luz vermelha, {round(L_3)} nm)."),
        p("<b>9.</b> O elétron só ocupa certos níveis; só existem certas diferenças de energia, e cada uma corresponde a uma cor."),
        p("<b>Síntese:</b> avalie se a evidência está correta para o modelo e se a mudança em relação ao anterior foi descrita."),
        p("Lista de exercícios", "secao"),
        tabela([["1", "2", "3", "4", "5", "6", "7"], ["B", "A", "B", "A", "B", "B", "C"]], [69.5] * 7),
        Spacer(1, 5),
        p(f"<b>3.</b> Atraído pela placa negativa → positivo. <b>4.</b> {virg(GOTAS_LISTA[0])} ÷ 1,60 = {round(n_cargas(GOTAS_LISTA[0]))}; {virg(GOTAS_LISTA[1])} ÷ 1,60 = {round(n_cargas(GOTAS_LISTA[1]))}; {virg(GOTAS_LISTA[2])} ÷ 1,60 = {round(n_cargas(GOTAS_LISTA[2]))}."),
        p("<b>8.</b> Antes: 4 H e 2 O; depois: 4 H e 2 O. As ligações mudam, os átomos e suas massas não. Critérios: contagem correta (1 ponto) e ligação com a massa (1 ponto)."),
        p(f"<b>9.</b> −0,54 − (−3,40) = {virg(3.40 - 0.54)} eV. É maior que {virg(DE_3)} eV; maior energia fica mais perto do violeta (a linha de {round(L_5)} nm é azul-violeta)."),
        p("<b>10.</b> Certo: há um centro (núcleo) e elétrons em volta, a uma grande distância. Errado: a força é elétrica, não gravitacional; os elétrons não têm órbitas como planetas no modelo atual; o modelo planetário clássico nem explica a estabilidade do átomo."),
        p("<b>Pergunta de saída:</b> níveis de energia. Se muitos escolherem “núcleo”, retome o quadro 6 e compare as evidências de Rutherford e de Bohr."),
        p("<b>Referências:</b> Sedu ES, <i>Orientações Curriculares 2026 — Química</i>, p. 15; OpenStax, <i>Chemistry 2e</i>, cap. 2 e 6; fontes de verificação em docs/ia/fontes-estrutura-atomica.md."),
    ]


def rodape(canvas, documento):
    canvas.setStrokeColor(LINHA)
    canvas.line(54, 44, A4[0] - 54, 44)
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(VERDE)
    canvas.drawString(54, 30, f"Química · {TITULO}")
    canvas.drawRightString(A4[0] - 54, 30, str(documento.page))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--saida", type=Path, default=DESTINO)
    args = parser.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)
    fonte = RAIZ / "assets" / "vendor" / "katex" / "fonts" / "KaTeX_Main-Regular.ttf"
    pdfmetrics.registerFont(TTFont("KaTeXMain", str(fonte)))
    for sufixo, material in (("ficha", ficha), ("lista", lista), ("roteiro-gabarito", roteiro)):
        arquivo = args.saida / f"{SLUG}-{sufixo}.pdf"
        documento = SimpleDocTemplate(str(arquivo), pagesize=A4, rightMargin=54, leftMargin=54,
                                      topMargin=44, bottomMargin=58, title=TITULO, author="Aulas de Química")
        documento.build(material(), onFirstPage=rodape, onLaterPages=rodape)


if __name__ == "__main__":
    main()
