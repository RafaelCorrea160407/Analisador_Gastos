"""Dashboard profissional do projeto Financial Insight."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from analise import preparar_dados
from entrada import carregar_arquivo
from graficos import gerar_graficos
from pdf import gerar_pdf
from pipeline import validar_planilha
from relatorio import coletar_analises
from utils import formatar_moeda, formatar_percentual


CORES = {
    "principal": "#2563EB",
    "secundaria": "#16A34A",
    "receita": "#2563EB",
    "despesa": "#F97316",
    "saldo": "#16A34A",
    "economia": "#1F2937",
    "fundo": "#F7F9FC",
    "texto": "#1F2937",
}


st.set_page_config(
    page_title="Financial Insight",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)


def aplicar_estilos(modo_escuro: bool = False) -> None:
    """Aplica o design system visual em modo claro ou escuro."""
    fundo = "#111827" if modo_escuro else "#F7F9FC"
    superficie = "#1F2937" if modo_escuro else "#FFFFFF"
    texto = "#F9FAFB" if modo_escuro else "#1F2937"
    texto_secundario = "#D1D5DB" if modo_escuro else "#475467"
    borda = "#374151" if modo_escuro else "#E5E7EB"
    st.markdown(
        f"""
        <style>
        :root {{ color-scheme: {"dark" if modo_escuro else "light"}; }}
        .stApp {{ background: {fundo}; color: {texto}; font-family: Inter, sans-serif; }}
        [data-testid="stSidebar"] {{ background: {CORES['economia']}; }}
        [data-testid="stSidebar"] * {{ color: #FFFFFF !important; }}
        .brand {{ display:flex; align-items:center; gap:12px; margin:4px 0 28px; }}
        .brand-mark {{ width:38px; height:38px; border-radius:12px; background:{CORES['principal']}; color:white; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:16px; box-shadow:0 8px 18px rgba(37,99,235,.35); }}
        .brand-name {{ font-weight:800; font-size:16px; letter-spacing:-.02em; }}
        .brand-caption {{ color:#CBD5E1 !important; font-size:11px; margin-top:2px; }}
        .hero {{ background:linear-gradient(120deg, #1F2937 0%, #2563EB 100%); border-radius:24px; padding:28px 32px; margin-bottom:24px; color:white; box-shadow:0 16px 36px rgba(31,41,55,.18); }}
        .hero-layout {{ display:flex; align-items:center; gap:16px; }}
        .hero-mark {{ width:52px; height:52px; border-radius:16px; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.25); display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:800; }}
        .hero h1 {{ margin:0; font-size:2.2rem; letter-spacing:-.05em; }}
        .hero p {{ margin:7px 0 0; color:#DBEAFE; font-size:1rem; }}
        .metric-shell {{ background:{superficie}; border:1px solid {borda}; border-radius:18px; padding:6px 10px 2px; box-shadow:0 8px 22px rgba(31,41,55,.07); transition:transform .2s ease, box-shadow .2s ease; }}
        .metric-shell:hover {{ transform:translateY(-3px); box-shadow:0 14px 28px rgba(31,41,55,.13); }}
        .metric-shell [data-testid="stMetric"] {{ background:transparent; border:0; padding:12px 10px 10px; }}
        .metric-shell [data-testid="stMetric"], .metric-shell [data-testid="stMetric"] *, .metric-shell [data-testid="stMetricLabel"], .metric-shell [data-testid="stMetricLabel"] *, .metric-shell [data-testid="stMetricValue"], .metric-shell [data-testid="stMetricValue"] * {{ color:{texto} !important; opacity:1 !important; visibility:visible !important; -webkit-text-fill-color:{texto} !important; }}
        .metric-shell [data-testid="stMetricLabel"] {{ color:{texto_secundario} !important; }}
        .metric-shell [data-testid="stMetricValue"] {{ color:{texto} !important; font-size:1.45rem !important; font-weight:800 !important; }}
        .stApp [data-testid="stMarkdownContainer"] p, .stApp [data-testid="stMarkdownContainer"] span {{ color:{texto} !important; }}
        .metric-shell [data-testid="stMetricLabel"] {{ color:{texto_secundario} !important; font-weight:600; }}
        .metric-shell [data-testid="stMetricValue"] {{ color:{texto} !important; font-size:1.45rem; font-weight:800; }}
        .insight-card {{ background:{superficie}; border:1px solid {borda}; border-left:4px solid #2563EB; border-radius:14px; padding:15px 17px; margin:9px 0; box-shadow:0 5px 15px rgba(31,41,55,.05); }}
        .stButton > button {{ border-radius:10px; font-weight:700; border:1px solid #D0D5DD; }}
        .stButton > button[kind="primary"] {{ background:#2563EB; border-color:#2563EB; }}
        div[data-testid="stDataFrame"] {{ border:1px solid #E5E7EB; border-radius:14px; overflow:hidden; }}
        .metric-shell [data-testid="stMetricValue"], .metric-shell [data-testid="stMetricValue"] *, .metric-shell [data-testid="stMetricValue"] p, .metric-shell [data-testid="stMetricValue"] div {{ color:{texto} !important; opacity:1 !important; visibility:visible !important; }}
        .metric-shell [data-testid="stMetricLabel"], .metric-shell [data-testid="stMetricLabel"] *, .metric-shell [data-testid="stMetricLabel"] p, .metric-shell [data-testid="stMetricLabel"] div {{ color:{texto_secundario} !important; opacity:1 !important; visibility:visible !important; }}
        .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp .stMarkdown {{ color:{texto} !important; }}
        [data-testid="stFileUploader"] label, [data-testid="stFileUploader"] label p, [data-testid="stFileUploader"] small {{ color:{texto} !important; }}
        [data-testid="stFileUploaderDropzone"] {{ background:{superficie} !important; border:1px solid {borda} !important; }}
        [data-testid="stFileUploaderDropzone"] button {{ background:#2563EB !important; color:#FFFFFF !important; min-height:40px !important; font-weight:700 !important; }}
        [data-testid="stSidebar"] .stButton, [data-testid="stSidebar"] .stButton > button {{ width:100% !important; }}
        [data-testid="stSidebar"] .stButton > button {{ background:#2563EB !important; border:1px solid #2563EB !important; color:#FFFFFF !important; min-height:44px !important; font-weight:700 !important; opacity:1 !important; }}
        [data-testid="stSidebar"] .stButton > button *, [data-testid="stSidebar"] .stButton > button p, [data-testid="stSidebar"] .stButton > button span {{ color:#FFFFFF !important; opacity:1 !important; visibility:visible !important; }}
        [data-testid="stSidebar"] .stButton > button:hover {{ background:#1D4ED8 !important; }}
        .stDownloadButton > button, [data-testid="stDownloadButton"] button {{ background:#2563EB !important; color:#FFFFFF !important; min-height:44px !important; font-weight:700 !important; opacity:1 !important; }}
        .stDownloadButton > button *, [data-testid="stDownloadButton"] button *, .stDownloadButton > button p, [data-testid="stDownloadButton"] button p, .stDownloadButton > button span, [data-testid="stDownloadButton"] button span {{ color:#FFFFFF !important; opacity:1 !important; visibility:visible !important; }}
        .stDownloadButton > button, [data-testid="stDownloadButton"] button {{ color:#FFFFFF !important; -webkit-text-fill-color:#FFFFFF !important; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def renderizar_logo() -> None:
    """Renderiza o wordmark reutilizável da marca."""
    st.markdown(
        '<div class="brand"><div class="brand-mark">FI</div><div><div class="brand-name">Financial Insight</div><div class="brand-caption">Decisões inteligentes com seus dados</div></div></div>',
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def carregar_dados(conteudo_arquivo: bytes) -> pd.DataFrame | None:
    """Carrega e valida um arquivo XLSX utilizando a pipeline existente."""
    caminho_temporario = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False) as arquivo:
            arquivo.write(conteudo_arquivo)
            caminho_temporario = arquivo.name

        dados = carregar_arquivo(caminho_temporario)
        if dados is None or not validar_planilha(dados):
            return None

        preparar_dados(dados)
        return dados
    finally:
        if caminho_temporario:
            try:
                os.remove(caminho_temporario)
            except OSError:
                pass


def criar_filtros(dados: pd.DataFrame) -> pd.DataFrame:
    """Cria filtros e ações da barra lateral."""
    with st.sidebar:
        renderizar_logo()
        st.markdown("### Filtros")
        st.caption("Refine a visão do seu período financeiro.")

        periodos = sorted(
            dados["MesAno"].unique(),
            key=lambda item: pd.to_datetime(item, format="%m/%Y"),
        )
        categorias = sorted(dados["Categoria"].dropna().unique())
        tipos = sorted(dados["Tipo"].dropna().unique())

        periodos_selecionados = st.multiselect("📅 Período", periodos, default=periodos)
        categorias_selecionadas = st.multiselect("🏷️ Categoria", categorias, default=categorias)
        tipos_selecionados = st.multiselect("↔️ Tipo", tipos, default=tipos)

        st.divider()
        if st.button("🔄 Atualizar Dashboard", use_container_width=True):
            st.cache_data.clear()
            st.rerun()

    return dados.loc[
        dados["MesAno"].isin(periodos_selecionados)
        & dados["Categoria"].isin(categorias_selecionadas)
        & dados["Tipo"].isin(tipos_selecionados)
    ].copy()


def criar_metricas(resultados: dict) -> None:
    """Renderiza indicadores com st.metric e o design system."""
    metricas = [
        ("↗ Receita", resultados["receita"], CORES["receita"]),
        ("↘ Despesa", resultados["despesa"], CORES["despesa"]),
        ("◆ Saldo", resultados["saldo"], CORES["saldo"]),
        ("% Economia", resultados["taxa_economia"], CORES["economia"]),
    ]
    colunas = st.columns(4, gap="medium")
    for coluna, (rotulo, valor, cor) in zip(colunas, metricas):
        with coluna:
            st.markdown(f'<div class="metric-shell" style="border-top:4px solid {cor};">', unsafe_allow_html=True)
            texto = formatar_percentual(valor) if rotulo == "% Economia" else formatar_moeda(valor)
            st.metric(rotulo, texto)
            st.markdown("</div>", unsafe_allow_html=True)


def _mensal(resultados: dict) -> pd.DataFrame:
    """Monta a tabela mensal a partir das séries já calculadas."""
    tabela = pd.concat(
        [
            resultados["receita_mensal"].rename("Receita"),
            resultados["despesa_mensal"].rename("Despesa"),
            resultados["saldo_mensal"].rename("Saldo"),
            resultados["movimentacoes"].rename("Movimentações"),
        ],
        axis=1,
    ).fillna(0).reset_index()
    tabela = tabela.rename(columns={"MesAno": "Mês"})
    tabela["_ordem"] = pd.to_datetime(tabela["Mês"], format="%m/%Y")
    return tabela.sort_values("_ordem").drop(columns="_ordem").reset_index(drop=True)


def _grafico_base(figura: go.Figure) -> go.Figure:
    """Padroniza a aparência dos gráficos Plotly."""
    figura.update_layout(
        template="plotly_white",
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Inter, Arial", color=CORES["texto"]),
        margin=dict(l=15, r=15, t=55, b=15),
        legend=dict(orientation="h", y=1.08, x=0),
    )
    return figura


def criar_grafico_receita_despesa(resultados: dict) -> None:
    """Exibe receitas e despesas agrupadas por mês."""
    mensal = _mensal(resultados).melt(
        id_vars="Mês", value_vars=["Receita", "Despesa"],
        var_name="Tipo", value_name="Valor",
    )
    figura = px.bar(
        mensal, x="Mês", y="Valor", color="Tipo", barmode="group",
        color_discrete_map={"Receita": CORES["receita"], "Despesa": CORES["despesa"]},
        labels={"Valor": "Valor (R$)", "Tipo": ""},
        title="Receita x Despesa por mês",
    )
    figura.update_traces(marker_line_width=0, opacity=.9)
    st.plotly_chart(_grafico_base(figura), use_container_width=True)


def criar_grafico_categoria(resultados: dict) -> None:
    """Exibe a distribuição percentual das despesas por categoria."""
    gastos = resultados["gastos_categoria"]
    if gastos.empty:
        st.info("Não há despesas para exibir por categoria.")
        return
    dados = gastos.rename("Valor").reset_index()
    figura = px.pie(
        dados, names="Categoria", values="Valor", hole=.48,
        title="Distribuição dos gastos por categoria",
        color_discrete_sequence=px.colors.sequential.Blues_r,
    )
    figura.update_traces(textposition="inside", textinfo="percent+label")
    st.plotly_chart(_grafico_base(figura), use_container_width=True)


def criar_grafico_saldo(resultados: dict) -> None:
    """Exibe a evolução mensal do saldo."""
    figura = px.line(
        _mensal(resultados), x="Mês", y="Saldo", markers=True,
        title="Evolução do saldo mensal", labels={"Saldo": "Saldo (R$)"},
        color_discrete_sequence=[CORES["saldo"]],
    )
    figura.update_traces(line_width=3)
    st.plotly_chart(_grafico_base(figura), use_container_width=True)


def criar_grafico_acumulado(resultados: dict) -> None:
    """Exibe receitas e despesas acumuladas ao longo do período."""
    mensal = _mensal(resultados)
    mensal["Receita acumulada"] = mensal["Receita"].cumsum()
    mensal["Despesa acumulada"] = mensal["Despesa"].cumsum()
    dados = mensal.melt(
        id_vars="Mês", value_vars=["Receita acumulada", "Despesa acumulada"],
        var_name="Indicador", value_name="Valor",
    )
    figura = px.area(
        dados, x="Mês", y="Valor", color="Indicador", title="Receita e despesa acumuladas",
        color_discrete_map={"Receita acumulada": CORES["receita"], "Despesa acumulada": CORES["despesa"]},
        labels={"Valor": "Valor (R$)"},
    )
    st.plotly_chart(_grafico_base(figura), use_container_width=True)


def criar_grafico_economia(resultados: dict) -> None:
    """Exibe despesas e economia em um gráfico donut."""
    valores = [max(float(resultados["despesa"]), 0), max(float(resultados["saldo"]), 0)]
    figura = go.Figure(go.Pie(
        labels=["Despesas", "Economia"], values=valores, hole=.65,
        marker=dict(colors=[CORES["despesa"], CORES["economia"]]),
        textinfo="label+percent",
    ))
    figura.update_layout(title="Taxa de economia", showlegend=False)
    st.plotly_chart(_grafico_base(figura), use_container_width=True)


def criar_insights(resultados: dict) -> None:
    """Gera insights determinísticos em cards visuais."""
    gastos = resultados["gastos_categoria"]
    percentual = resultados["percentual_categoria"]
    insights = [
        ("📈 Principal insight", f"O mês com maior gasto foi {resultados['mes_maior_gasto']}.", "#2563EB"),
        ("🏠 Categoria dominante", f"{resultados['categoria_maior']} representa {formatar_percentual(percentual[resultados['categoria_maior']])} das despesas.", "#16A34A"),
        ("💰 Economia", f"Sua taxa de economia foi de {formatar_percentual(resultados['taxa_economia'])}.", "#1F2937"),
        ("⚠ Atenção", f"O ticket médio das despesas foi {formatar_moeda(resultados['ticket'])}.", "#F97316"),
    ]
    if gastos.empty:
        insights = [("⚠ Atenção", "Ainda não existem despesas suficientes para gerar insights por categoria.", "#F97316")]

    st.subheader("Insights")
    colunas = st.columns(2, gap="medium")
    for indice, (titulo, texto, cor) in enumerate(insights):
        with colunas[indice % 2]:
            st.markdown(
                f'<div class="insight-card" style="border-left-color:{cor};"><div class="insight-title">{titulo}</div><div class="insight-text">{texto}</div></div>',
                unsafe_allow_html=True,
            )


def _resumo_para_ia(resultados: dict) -> dict:
    """Prepara somente o resumo financeiro autorizado para envio à API."""
    return {
        "receita": float(resultados["receita"]),
        "despesa": float(resultados["despesa"]),
        "saldo": float(resultados["saldo"]),
        "taxa_economia": float(resultados["taxa_economia"]),
        "ticket_medio": float(resultados["ticket"]),
        "categoria_maior_gasto": str(resultados["categoria_maior"]),
        "categoria_menor_gasto": str(resultados["categoria_menor"]),
        "top5_despesas": resultados["top5_despesas"][["Descrição", "Categoria", "Valor"]].to_dict("records"),
        "top5_receitas": resultados["top5_receitas"][["Descrição", "Categoria", "Valor"]].to_dict("records"),
    }


def gerar_insights_ia(resultados: dict) -> str:
    """Solicita um relatório executivo à OpenAI sem expor a chave no código."""
    try:
        api_key = st.secrets.get("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY")
    except Exception:
        api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError("Configure OPENAI_API_KEY no ambiente ou em st.secrets.")

    from openai import OpenAI

    cliente = OpenAI(api_key=api_key)
    resumo = _resumo_para_ia(resultados)
    resposta = cliente.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-5-mini"),
        instructions=(
            "Você é um consultor financeiro. Escreva em português do Brasil, "
            "com linguagem executiva, clara e responsável. Não invente dados, "
            "não ofereça recomendação de investimento personalizada e organize "
            "o texto em: Resumo financeiro, Pontos positivos, Pontos de atenção, "
            "Sugestões para melhorar as finanças e Previsão baseada nas tendências."
        ),
        input=f"Analise exclusivamente este resumo financeiro em JSON:\n{resumo}",
        store=False,
    )
    return resposta.output_text


def criar_tabelas(resultados: dict) -> None:
    """Exibe as tabelas mensais, de categorias e as maiores movimentações."""
    st.subheader("Análises Mensais")
    mensal = _mensal(resultados).copy()
    for coluna in ["Receita", "Despesa", "Saldo"]:
        mensal[coluna] = mensal[coluna].map(formatar_moeda)
    st.dataframe(mensal, use_container_width=True, hide_index=True)

    st.subheader("Categorias")
    categorias = resultados["gastos_categoria"].rename("Gasto").to_frame().join(
        resultados["percentual_categoria"].rename("Percentual"), how="outer",
    ).fillna(0).reset_index()
    categorias["Gasto"] = categorias["Gasto"].map(formatar_moeda)
    categorias["Percentual"] = categorias["Percentual"].map(formatar_percentual)
    colunas = st.columns(2)
    colunas[0].metric("Maior gasto", str(resultados["categoria_maior"]))
    colunas[1].metric("Menor gasto", str(resultados["categoria_menor"]))
    st.dataframe(categorias, use_container_width=True, hide_index=True)

    esquerda, direita = st.columns(2)
    with esquerda:
        st.subheader("Top 5 Despesas")
        tabela = resultados["top5_despesas"].copy()
        tabela["Valor"] = tabela["Valor"].map(formatar_moeda)
        st.dataframe(tabela, use_container_width=True, hide_index=True)
    with direita:
        st.subheader("Top 5 Receitas")
        tabela = resultados["top5_receitas"].copy()
        tabela["Valor"] = tabela["Valor"].map(formatar_moeda)
        st.dataframe(tabela, use_container_width=True, hide_index=True)


def exportar_pdf(resultados: dict) -> str | None:
    """Gera o PDF corporativo usando `pdf.py` e os gráficos existentes."""
    Path("graficos").mkdir(exist_ok=True)
    Path("relatorios").mkdir(exist_ok=True)
    gerar_graficos(resultados)
    gerar_pdf(resultados)
    caminho = Path("relatorios/relatorio_financeiro.pdf")
    return str(caminho) if caminho.exists() else None


def main() -> None:
    """Executa o dashboard completo."""
    modo_escuro = st.sidebar.toggle("🌙 Modo escuro", value=st.session_state.get("modo_escuro", False))
    st.session_state["modo_escuro"] = modo_escuro
    aplicar_estilos(modo_escuro)
    st.markdown(
        '<div class="hero"><div class="hero-layout"><div class="hero-mark">FI</div><div><h1>Financial Insight</h1><p>Transformando dados financeiros em decisões inteligentes.</p></div></div></div>',
        unsafe_allow_html=True,
    )

    arquivo = st.file_uploader("Carregue sua planilha financeira (.xlsx)", type=["xlsx"])
    if arquivo is None:
        st.info("Carregue uma planilha para começar sua análise.")
        return

    with st.spinner("Carregando e validando seus dados..."):
        dados = carregar_dados(arquivo.getvalue())
    if dados is None:
        st.error("Não foi possível validar a planilha. Revise as regras e tente novamente.")
        return
    st.success("Dados carregados e validados com sucesso.")

    dados_filtrados = criar_filtros(dados)
    if dados_filtrados.empty:
        st.warning("Nenhuma movimentação corresponde aos filtros selecionados.")
        return

    resultados = coletar_analises(dados_filtrados)
    criar_metricas(resultados)

    st.subheader("Visão geral")
    primeira, segunda = st.columns(2)
    with primeira:
        criar_grafico_receita_despesa(resultados)
    with segunda:
        criar_grafico_categoria(resultados)

    primeira, segunda = st.columns(2)
    with primeira:
        criar_grafico_saldo(resultados)
    with segunda:
        criar_grafico_economia(resultados)

    criar_grafico_acumulado(resultados)
    criar_insights(resultados)
    criar_tabelas(resultados)

    st.divider()
    with st.sidebar:
        st.markdown("### Ações")
        gerar_ia = st.button("🤖 Gerar Insights com IA", use_container_width=True)
        exportar = st.button("📄 Exportar PDF", type="primary", use_container_width=True)

    if gerar_ia:
        progresso = st.progress(0, text="Preparando resumo financeiro...")
        try:
            progresso.progress(45, text="Consultando modelo de IA...")
            relatorio_ia = gerar_insights_ia(resultados)
            progresso.progress(100, text="Insights gerados.")
            st.success("Relatório executivo gerado com sucesso.")
            st.markdown(relatorio_ia)
        except Exception as erro:
            progresso.empty()
            st.error(f"Não foi possível gerar insights com IA: {erro}")

    if exportar:
        progresso = st.progress(0, text="Preparando gráficos...")
        try:
            progresso.progress(40, text="Montando relatório corporativo...")
            caminho_pdf = exportar_pdf(resultados)
            progresso.progress(100, text="PDF pronto.")
            if caminho_pdf:
                with open(caminho_pdf, "rb") as arquivo_pdf:
                    st.download_button(
                        "Baixar relatório PDF", arquivo_pdf.read(),
                        file_name="relatorio_financial_insight.pdf", mime="application/pdf",
                        use_container_width=True,
                    )
                st.success("Relatório PDF gerado com sucesso.")
            else:
                st.error("O arquivo PDF não foi criado.")
        except Exception as erro:
            progresso.empty()
            st.error(f"Não foi possível gerar o PDF: {erro}")


if __name__ == "__main__":
    main()








