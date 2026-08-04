"""Geração do relatório corporativo em PDF do Financial Insight."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from utils import formatar_moeda, formatar_percentual


PASTA_RELATORIOS = Path("relatorios")
PASTA_GRAFICOS = Path("graficos")
AZUL_ESCURO = colors.HexColor("#1F2937")
AZUL = colors.HexColor("#2563EB")
VERDE = colors.HexColor("#16A34A")
VERMELHO = colors.HexColor("#F97316")
ROXO = colors.HexColor("#1F2937")
CINZA_TEXTO = colors.HexColor("#475467")
CINZA_CLARO = colors.HexColor("#F2F4F7")


def _estilos():
    """Cria estilos tipográficos consistentes para o relatório."""
    estilos = getSampleStyleSheet()
    estilos.add(ParagraphStyle(
        name="CapaTitulo", parent=estilos["Title"], fontName="Helvetica-Bold",
        fontSize=30, leading=35, textColor=colors.white, alignment=TA_LEFT,
    ))
    estilos.add(ParagraphStyle(
        name="CapaSubtitulo", parent=estilos["Normal"], fontSize=14,
        leading=19, textColor=colors.HexColor("#D0D5DD"), alignment=TA_LEFT,
    ))
    estilos.add(ParagraphStyle(
        name="Secao", parent=estilos["Heading1"], fontName="Helvetica-Bold",
        fontSize=19, leading=23, textColor=AZUL_ESCURO, spaceAfter=9,
    ))
    estilos.add(ParagraphStyle(
        name="Subsecao", parent=estilos["Heading2"], fontName="Helvetica-Bold",
        fontSize=12, leading=15, textColor=AZUL_ESCURO, spaceBefore=5, spaceAfter=6,
    ))
    estilos.add(ParagraphStyle(
        name="Corpo", parent=estilos["BodyText"], fontSize=9.5,
        leading=14, textColor=CINZA_TEXTO,
    ))
    estilos.add(ParagraphStyle(
        name="CardRotulo", parent=estilos["Normal"], fontSize=8.5,
        textColor=CINZA_TEXTO, alignment=TA_LEFT,
    ))
    estilos.add(ParagraphStyle(
        name="CardValor", parent=estilos["Normal"], fontName="Helvetica-Bold",
        fontSize=13, leading=16, textColor=AZUL_ESCURO, alignment=TA_LEFT,
    ))
    estilos.add(ParagraphStyle(
        name="TabelaCabecalho", parent=estilos["Normal"], fontName="Helvetica-Bold",
        fontSize=8, textColor=colors.white,
    ))
    estilos.add(ParagraphStyle(
        name="TabelaTexto", parent=estilos["Normal"], fontSize=8,
        leading=10, textColor=AZUL_ESCURO,
    ))
    estilos.add(ParagraphStyle(
        name="Rodape", parent=estilos["Normal"], fontSize=7,
        textColor=colors.HexColor("#98A2B3"), alignment=TA_CENTER,
    ))
    return estilos


def _paragrafo(texto, estilo):
    """Cria um Paragraph com texto seguro para a camada de PDF."""
    return Paragraph(str(texto).replace("&", "&amp;"), estilo)


def _cabecalho_rodape(canvas, documento):
    """Desenha cabeçalho e rodapé corporativos em todas as páginas."""
    canvas.saveState()
    largura, altura = A4
    canvas.setStrokeColor(colors.HexColor("#E4E7EC"))
    canvas.setLineWidth(.5)
    canvas.line(18 * mm, altura - 18 * mm, largura - 18 * mm, altura - 18 * mm)
    canvas.setFillColor(AZUL)
    canvas.roundRect(18 * mm, altura - 17 * mm, 8 * mm, 8 * mm, 2 * mm, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 5.5)
    canvas.setFillColor(colors.white)
    canvas.drawCentredString(22 * mm, altura - 14.3 * mm, "FI")
    canvas.setFont("Helvetica-Bold", 8)
    canvas.setFillColor(AZUL_ESCURO)
    canvas.drawString(29 * mm, altura - 13 * mm, "FINANCIAL INSIGHT")
    canvas.setFillColor(CINZA_TEXTO)
    canvas.drawRightString(largura - 18 * mm, altura - 13 * mm, "Relatório Financeiro")
    canvas.line(18 * mm, 15 * mm, largura - 18 * mm, 15 * mm)
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.HexColor("#98A2B3"))
    canvas.drawString(18 * mm, 9 * mm, "Confidencial · Financial Insight")
    canvas.drawRightString(largura - 18 * mm, 9 * mm, f"Página {documento.page}")
    canvas.restoreState()


def _capa(estilos):
    """Monta uma capa compacta sem cortar o conteúdo principal."""
    data_geracao = datetime.now().strftime("%d/%m/%Y às %H:%M")
    marca_style = ParagraphStyle(
        name="CapaMarca",
        parent=estilos["CapaSubtitulo"],
        fontName="Helvetica-Bold",
        fontSize=12,
        textColor=colors.white,
        alignment=TA_CENTER,
    )
    marca = Table(
        [[_paragrafo("FI", marca_style)]],
        colWidths=[14 * mm],
        rowHeights=[14 * mm],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), AZUL),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]),
    )
    conteudo = [
        marca,
        Spacer(1, 3 * mm),
        _paragrafo("Financial Insight", estilos["CapaTitulo"]),
        Spacer(1, 2 * mm),
        _paragrafo("Relatório financeiro executivo", estilos["CapaSubtitulo"]),
        Spacer(1, 3 * mm),
        _paragrafo(f"Gerado em {data_geracao}", estilos["CapaSubtitulo"]),
    ]
    tabela = Table([[conteudo]], colWidths=[174 * mm], rowHeights=[55 * mm])
    tabela.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), AZUL_ESCURO),
        ("BOX", (0, 0), (-1, -1), 0, AZUL_ESCURO),
        ("LEFTPADDING", (0, 0), (-1, -1), 22 * mm),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12 * mm),
        ("TOPPADDING", (0, 0), (-1, -1), 5 * mm),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5 * mm),
    ]))
    return [tabela, Spacer(1, 7 * mm)]


def _cards_resumo(resultados, estilos):
    """Monta os cards de resumo geral."""
    dados = [
        ("RECEITA", formatar_moeda(resultados["receita"]), VERDE),
        ("DESPESA", formatar_moeda(resultados["despesa"]), VERMELHO),
        ("SALDO", formatar_moeda(resultados["saldo"]), AZUL),
        ("ECONOMIA", formatar_percentual(resultados["taxa_economia"]), ROXO),
    ]
    cards = []
    for rotulo, valor, cor in dados:
        cards.append([
            _paragrafo(rotulo, estilos["CardRotulo"]),
            _paragrafo(valor, estilos["CardValor"]),
        ])
    tabela = Table([cards], colWidths=[43.5 * mm] * 4, rowHeights=[25 * mm])
    estilo = [
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("BOX", (0, 0), (-1, -1), .6, colors.HexColor("#E4E7EC")),
        ("INNERGRID", (0, 0), (-1, -1), .6, colors.HexColor("#E4E7EC")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
    ]
    for indice, (_, _, cor) in enumerate(dados):
        estilo.append(("LINEABOVE", (indice, 0), (indice, 0), 4, cor))
    tabela.setStyle(TableStyle(estilo))
    return tabela


def _imagem(caminho, largura, altura):
    """Retorna uma imagem reduzida ou um aviso quando ela não existe."""
    if not caminho.exists():
        return Paragraph("Gráfico indisponível", _estilos()["Corpo"])
    imagem = Image(str(caminho), width=largura, height=altura)
    imagem.hAlign = "CENTER"
    return imagem


def _tabela_categorias(resultados, estilos):
    """Monta a tabela estilizada de categorias."""
    gastos = resultados["gastos_categoria"]
    percentuais = resultados["percentual_categoria"]
    linhas = [[
        _paragrafo("Categoria", estilos["TabelaCabecalho"]),
        _paragrafo("Gasto", estilos["TabelaCabecalho"]),
        _paragrafo("Percentual", estilos["TabelaCabecalho"]),
    ]]
    for categoria, valor in gastos.items():
        linhas.append([
            _paragrafo(categoria, estilos["TabelaTexto"]),
            _paragrafo(formatar_moeda(valor), estilos["TabelaTexto"]),
            _paragrafo(formatar_percentual(percentuais.get(categoria, 0)), estilos["TabelaTexto"]),
        ])
    tabela = Table(linhas, colWidths=[80 * mm, 45 * mm, 45 * mm], repeatRows=1)
    tabela.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), AZUL_ESCURO),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, CINZA_CLARO]),
        ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#D0D5DD")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return tabela


def _tabela_movimentacoes(df, estilos):
    """Monta uma tabela compacta para top 5 despesas ou receitas."""
    linhas = [[
        _paragrafo("Descrição", estilos["TabelaCabecalho"]),
        _paragrafo("Categoria", estilos["TabelaCabecalho"]),
        _paragrafo("Valor", estilos["TabelaCabecalho"]),
    ]]
    for _, linha in df.iterrows():
        linhas.append([
            _paragrafo(linha.get("Descrição", "-"), estilos["TabelaTexto"]),
            _paragrafo(linha.get("Categoria", "-"), estilos["TabelaTexto"]),
            _paragrafo(formatar_moeda(linha.get("Valor", 0)), estilos["TabelaTexto"]),
        ])
    tabela = Table(linhas, colWidths=[80 * mm, 45 * mm, 45 * mm], repeatRows=1)
    tabela.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), AZUL_ESCURO),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, CINZA_CLARO]),
        ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#D0D5DD")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return tabela


def _resumo_inteligente(resultados, estilos):
    """Gera um resumo textual determinístico para a última página."""
    return _paragrafo(
        "O período analisado apresenta receita total de "
        f"{formatar_moeda(resultados['receita'])}, despesas de "
        f"{formatar_moeda(resultados['despesa'])} e saldo de "
        f"{formatar_moeda(resultados['saldo'])}. A categoria com maior gasto foi "
        f"{resultados['categoria_maior']}, enquanto a menor foi "
        f"{resultados['categoria_menor']}. A taxa de economia registrada foi de "
        f"{formatar_percentual(resultados['taxa_economia'])}.",
        estilos["Corpo"],
    )


def gerar_pdf(resultados: dict):
    """Gera um relatório corporativo de aproximadamente três páginas."""
    PASTA_RELATORIOS.mkdir(exist_ok=True)
    caminho = PASTA_RELATORIOS / "relatorio_financeiro.pdf"
    estilos = _estilos()
    documento = SimpleDocTemplate(
        str(caminho), pagesize=A4, rightMargin=18 * mm, leftMargin=18 * mm,
        topMargin=24 * mm, bottomMargin=22 * mm,
        title="Financial Insight - Relatório Financeiro",
        author="Financial Insight",
    )
    elementos = _capa(estilos)

    elementos.extend([
        _paragrafo("Resumo Geral", estilos["Secao"]),
        _paragrafo("Visão consolidada do período selecionado", estilos["Corpo"]),
        Spacer(1, 5 * mm),
        _cards_resumo(resultados, estilos),
        Spacer(1, 8 * mm),
        _paragrafo("Receita x Despesa", estilos["Subsecao"]),
        _imagem(PASTA_GRAFICOS / "receita_despesa.png", 165 * mm, 83 * mm),
        PageBreak(),
        _paragrafo("Composição Financeira", estilos["Secao"]),
        _paragrafo("Distribuição das despesas e evolução do saldo", estilos["Corpo"]),
        Spacer(1, 4 * mm),
        Table([[
            _imagem(PASTA_GRAFICOS / "gastos_categoria.png", 82 * mm, 82 * mm),
            _imagem(PASTA_GRAFICOS / "saldo_mensal.png", 82 * mm, 58 * mm),
        ]], colWidths=[85 * mm, 85 * mm], style=TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ])),
        Spacer(1, 4 * mm),
        _paragrafo(
            f"Maior gasto: <b>{resultados['categoria_maior']}</b> · "
            f"Menor gasto: <b>{resultados['categoria_menor']}</b>", estilos["Corpo"],
        ),
        Spacer(1, 4 * mm),
        _tabela_categorias(resultados, estilos),
        PageBreak(),
        _paragrafo("Movimentações e Resumo Inteligente", estilos["Secao"]),
        _paragrafo("Principais lançamentos identificados no período", estilos["Corpo"]),
        Spacer(1, 4 * mm),
        _paragrafo("Top 5 Despesas", estilos["Subsecao"]),
        _tabela_movimentacoes(resultados["top5_despesas"], estilos),
        Spacer(1, 7 * mm),
        _paragrafo("Top 5 Receitas", estilos["Subsecao"]),
        _tabela_movimentacoes(resultados["top5_receitas"], estilos),
        Spacer(1, 8 * mm),
        _paragrafo("Resumo Executivo", estilos["Subsecao"]),
        _resumo_inteligente(resultados, estilos),
    ])

    documento.build(elementos, onFirstPage=_cabecalho_rodape, onLaterPages=_cabecalho_rodape)
    print(f"\n✅ PDF gerado com sucesso em {caminho}!")
    return str(caminho)





