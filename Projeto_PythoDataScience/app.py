# IMPORTAÇÃO DAS BIBLIOTECAS
import streamlit as st
import pandas as pd
import plotly.express as px

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


# CONFIGURAÇÃO DA PÁGINA

st.set_page_config(
    page_title="S&M Analytics | Monitoramento Industrial",
    page_icon="📊",
    layout="wide"
)


# PERSONALIZAÇÃO CSS

st.markdown("""
<style>

    /* Fundo principal */
    .stApp {
        background-color: #0E1726;
        color: #E2E8F0;
    }

    /* Fundo da Sidebar */
    [data-testid="stSidebar"] {
        background-color: #111D30;
    }

    /* Título principal */
    h1 {
        color: #38BDF8 !important;
        font-weight: bold;
    }

    /* Subtítulos */
    h2, h3 {
        color: #E2E8F0 !important;
    }

    /* Textos */
    p, label {
        color: #CBD5E1;
    }

    /* Fundo dos indicadores */
    [data-testid="stMetric"] {
        background-color: #1E293B;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    /* Valores dos indicadores */
    [data-testid="stMetricValue"] {
        color: #38BDF8 !important;
        font-size: 32px;
        font-weight: bold;
    }

    /* Títulos dos indicadores */
    [data-testid="stMetricLabel"] {
        color: #FFFFFF !important;
    }

</style>
""", unsafe_allow_html=True)


# PALETA DE CORES DOS GRÁFICOS

cores = [
    "#38BDF8",
    "#FF4B4B",
    "#29B09D",
    "#FACA2B",
    "#A78BFA",
    "#FF8700"
]


# BARRA LATERAL

st.sidebar.title("UNISENAI")

st.sidebar.subheader("S&M Analytics")

st.sidebar.write(
    "Monitoramento Inteligente de Máquinas Industriais"
)

st.sidebar.divider()

st.sidebar.subheader("Instituição")

st.sidebar.write(
    "Escola e Faculade Senai Roberto Mange"
)

st.sidebar.write(
    "Aluno: Lucas santino da Silva",
    "Professor: Daniel Vieira"
)

st.sidebar.divider()

st.sidebar.subheader("Disciplina")

st.sidebar.write(
    "Python para Data Science:", 
    "Pós-graduação em Data Science e Big Data na Indústria"
    )

st.sidebar.divider()

st.sidebar.subheader("Tecnologias utilizadas")

st.sidebar.markdown("""
- Python
- Pandas
- Plotly
- Streamlit
- Scikit-learn
- Git e Git Hub
""")


# ÁREA PRINCIPAL

st.title("S&M Analytics")

st.subheader("Monitoramento Inteligente de Máquinas Industriais")

st.markdown("""
Dashboard desenvolvido para análise de dados operacionais
de máquinas industriais, utilizando técnicas de visualização
de dados e Machine Learning.
""")

st.caption(
    "Análise de desempenho, identificação de falhas e agrupamento de máquinas."
)


# CARREGAMENTO DA BASE DE DADOS
st.sidebar.divider()

st.sidebar.subheader("Configurações da análise")

arquivo = st.sidebar.file_uploader(
    "Faça o upload da base de dados",
    type=["csv"],
    help="Selecione o arquivo CSV contendo os dados das máquinas industriais."
)


if arquivo is not None:

    # LEITURA DO ARQUIVO
    try:

        df_original = pd.read_csv(arquivo)

        # Trabalhar com uma cópia da base original
        df = df_original.copy()

    except Exception as erro:

        st.error(f"Erro ao carregar o arquivo: {erro}")

        st.stop()


    # VALIDAÇÃO DA BASE DE DADOS
    colunas_necessarias = [
        "maquina",
        "turno",
        "producao_unidades",
        "vibracao_mm_s",
        "corrente_a",
        "temperatura_c",
        "status"
    ]

    colunas_faltantes = [
        coluna for coluna in colunas_necessarias
        if coluna not in df.columns
    ]

    if colunas_faltantes:

        st.error(
            f"Colunas obrigatórias ausentes: {colunas_faltantes}"
        )

        st.stop()

    if df.empty:

        st.error("A base de dados está vazia.")

        st.stop()


    # TRATAMENTO DOS DADOS
    # Converter colunas para valores numéricos
    colunas_numericas = [
        "producao_unidades",
        "vibracao_mm_s",
        "corrente_a",
        "temperatura_c"
    ]

    for coluna in colunas_numericas:

        df[coluna] = pd.to_numeric(
            df[coluna],
            errors="coerce"
        )


    # Padronizar a coluna de status

    df["status"] = (
        df["status"]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )


    # Verificar e tratar valores ausentes

    registros_originais = len(df)

    df = df.dropna(
        subset=colunas_necessarias
    ).copy()

    registros_removidos = registros_originais - len(df)

    if df.empty:

        st.error(
            "Não existem registros completos e válidos para realizar a análise."
        )

        st.stop()


    # Classificação dos status das máquinas

    status = df["status"].str.lower()

    df["status_analise"] = "Outros"

    df.loc[
        status.str.contains("defeit", na=False)
        & ~status.str.contains("não|nao", na=False),
        "status_analise"
    ] = "Defeituosa"

    df.loc[
        status.str.contains("não|nao", na=False),
        "status_analise"
    ] = "Não defeituosa"


    # INFORMAÇÕES DO ARQUIVO
    st.sidebar.success("Base de dados carregada!")

    st.sidebar.write(f"Arquivo: {arquivo.name}")

    st.sidebar.write(f"Registros originais: {len(df_original)}")

    st.sidebar.write(f"Registros válidos: {len(df)}")

    st.sidebar.write(f"Colunas: {len(df.columns)}")

    st.sidebar.write(f"Registros removidos: {registros_removidos}")

    st.sidebar.divider()


    # BASE DE DADOS
    st.divider()

    st.header("Base de Dados - Máquinas Industriais")

    st.write(
        "Registros operacionais das máquinas industriais."
    )

    with st.expander("Visualizar base de dados original"):

        st.dataframe(
            df_original,
            use_container_width=True,
            hide_index=True
        )

    with st.expander("Visualizar base de dados tratada"):

        st.dataframe(
            df.drop(columns=["status_analise"]),
            use_container_width=True,
            hide_index=True
        )


    # INDICADORES DE DESEMPENHO (KPIs)
    st.divider()

    st.header("Indicadores de Desempenho")

    st.write(
        "Visão geral do desempenho operacional das máquinas."
    )


    # Cálculo dos indicadores
    total_maquinas = df["maquina"].nunique()

    quantidade_defeituosas = df.loc[
        df["status_analise"] == "Defeituosa",
        "maquina"
    ].nunique()

    percentual_defeituosas = (
        (quantidade_defeituosas / total_maquinas) * 100
        if total_maquinas > 0 else 0
    )

    temperatura_media = df["temperatura_c"].mean()

    corrente_media = df["corrente_a"].mean()

    vibracao_media = df["vibracao_mm_s"].mean()


    # Organização dos indicadores
    col1, col2, col3 = st.columns(3)

    col1.metric(
        label="Total de Máquinas",
        value=total_maquinas
    )

    col2.metric(
        label="Máquinas Defeituosas",
        value=quantidade_defeituosas
    )

    col3.metric(
        label="Máquinas Defeituosas (%)",
        value=f"{percentual_defeituosas:.2f}%"
    )


    col4, col5, col6 = st.columns(3)

    col4.metric(
        label="Temperatura Média",
        value=f"{temperatura_media:.2f} °C"
    )

    col5.metric(
        label="Corrente Elétrica Média",
        value=f"{corrente_media:.2f} A"
    )

    col6.metric(
        label="Vibração Média",
        value=f"{vibracao_media:.2f} mm/s"
    )


    # VISUALIZAÇÃO DOS DADOS
    st.divider()

    st.header("Visualização dos Dados")

    st.write(
        "Análise gráfica do comportamento operacional das máquinas."
    )


    # GRÁFICO 1 - DISTRIBUIÇÃO POR STATUS
    status_maquinas = (
        df.groupby("status_analise")["maquina"]
        .nunique()
        .reset_index(name="quantidade")
    )

    fig1 = px.pie(
        status_maquinas,
        names="status_analise",
        values="quantidade",
        title="Distribuição das Máquinas por Status",
        color="status_analise",
        color_discrete_map={
            "Defeituosa": "#FF4B4B",
            "Não defeituosa": "#29B09D",
            "Outros": "#A78BFA"
        },
        hole=0.4
    )

    fig1.update_layout(
        template="plotly_dark"
    )


    # GRÁFICO 2 - PRODUÇÃO POR TURNO
    producao_turno = (
        df.groupby("turno")["producao_unidades"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        producao_turno,
        x="turno",
        y="producao_unidades",
        title="Produção Total por Turno",
        labels={
            "turno": "Turno",
            "producao_unidades": "Produção (unidades)"
        },
        color="turno",
        color_discrete_sequence=cores
    )

    fig2.update_layout(
        template="plotly_dark",
        showlegend=False
    )


    # GRÁFICO 3 - MÁQUINAS POR TURNO E STATUS
    maquinas_turno_status = (
        df.groupby(["turno", "status_analise"])["maquina"]
        .nunique()
        .reset_index(name="quantidade")
    )

    fig3 = px.bar(
        maquinas_turno_status,
        x="turno",
        y="quantidade",
        color="status_analise",
        barmode="group",
        title="Máquinas por Turno e Status",
        labels={
            "turno": "Turno",
            "quantidade": "Quantidade de máquinas",
            "status_analise": "Status"
        },
        color_discrete_map={
            "Defeituosa": "#FF4B4B",
            "Não defeituosa": "#29B09D",
            "Outros": "#A78BFA"
        }
    )

    fig3.update_layout(
        template="plotly_dark"
    )


    # GRÁFICO 4 - VIBRAÇÃO X TEMPERATURA
    dados_dispersao = df.dropna(
        subset=["vibracao_mm_s", "temperatura_c"]
    )

    fig4 = px.scatter(
        dados_dispersao,
        x="vibracao_mm_s",
        y="temperatura_c",
        color="status_analise",
        title="Vibração x Temperatura por Status",
        labels={
            "vibracao_mm_s": "Vibração (mm/s)",
            "temperatura_c": "Temperatura (°C)",
            "status_analise": "Status"
        },
        color_discrete_map={
            "Defeituosa": "#FF4B4B",
            "Não defeituosa": "#29B09D",
            "Outros": "#A78BFA"
        },
        hover_data=["maquina", "turno"]
    )

    fig4.update_layout(
        template="plotly_dark"
    )


    # EXIBIÇÃO DOS GRÁFICOS
    col1, col2 = st.columns(2)

    col1.plotly_chart(
        fig1,
        use_container_width=True
    )

    col2.plotly_chart(
        fig2,
        use_container_width=True
    )


    col3, col4 = st.columns(2)

    col3.plotly_chart(
        fig3,
        use_container_width=True
    )

    col4.plotly_chart(
        fig4,
        use_container_width=True
    )


    # MACHINE LEARNING - K-MEANS
    st.divider()

    st.header("Agrupamento de Máquinas - K-Means")

    st.write("""
    Aplicação do algoritmo K-Means para identificar
    máquinas com características operacionais semelhantes.
    """)

    st.caption(
        "O agrupamento considera os registros com dados completos."
    )


    # SELEÇÃO DOS ATRIBUTOS
    variaveis = [
        "producao_unidades",
        "vibracao_mm_s",
        "corrente_a",
        "temperatura_c"
    ]

    dados_ml = df.dropna(
        subset=variaveis
    ).copy()


    # Verificar quantidade de registros distintos
    quantidade_distinta = len(
        dados_ml[variaveis].drop_duplicates()
    )


    if quantidade_distinta < 2:

        st.warning(
            "Não existem registros distintos suficientes "
            "para executar o K-Means."
        )

    else:

        # CONFIGURAÇÃO DA QUANTIDADE DE CLUSTERS
        max_clusters = min(6, quantidade_distinta)

        quantidade_clusters = st.sidebar.slider(
            "Quantidade de clusters (K)",
            min_value=2,
            max_value=max_clusters,
            value=min(3, max_clusters),
            step=1
        )


        # PADRONIZAÇÃO DOS DADOS
        scaler = StandardScaler()

        dados_padronizados = scaler.fit_transform(
            dados_ml[variaveis]
        )


        # APLICAÇÃO DO K-MEANS
        modelo = KMeans(
            n_clusters=quantidade_clusters,
            random_state=42,
            n_init=10
        )

        dados_ml["cluster"] = modelo.fit_predict(
            dados_padronizados
        )


        # Associar os clusters aos registros
        df["cluster"] = pd.NA

        df.loc[dados_ml.index, "cluster"] = (
            dados_ml["cluster"].astype(int)
        )


        # GRÁFICO 5 - VIBRAÇÃO X TEMPERATURA POR CLUSTER
        dados_ml["cluster"] = (
            dados_ml["cluster"].astype(str)
        )

        fig5 = px.scatter(
            dados_ml,
            x="vibracao_mm_s",
            y="temperatura_c",
            color="cluster",
            title="Vibração x Temperatura por Cluster",
            labels={
                "vibracao_mm_s": "Vibração (mm/s)",
                "temperatura_c": "Temperatura (°C)",
                "cluster": "Cluster"
            },
            hover_data=["maquina", "turno"],
            color_discrete_sequence=cores
        )

        fig5.update_layout(
            template="plotly_dark"
        )


        # GRÁFICO 6 - MÁQUINAS POR CLUSTER E STATUS
        maquinas_cluster_status = (
            dados_ml.groupby(
                ["cluster", "status_analise"]
            )["maquina"]
            .nunique()
            .reset_index(name="quantidade")
        )

        fig6 = px.bar(
            maquinas_cluster_status,
            x="cluster",
            y="quantidade",
            color="status_analise",
            barmode="group",
            title="Máquinas defeituosas e não defeituosas por Cluster",
            labels={
                "cluster": "Cluster",
                "quantidade": "Quantidade de máquinas",
                "status_analise": "Status"
            },
            color_discrete_map={
                "Defeituosa": "#FF4B4B",
                "Não defeituosa": "#29B09D",
                "Outros": "#A78BFA"
            }
        )

        fig6.update_layout(
            template="plotly_dark",
            xaxis=dict(
                tickmode="array",
                tickvals=[
                    str(i) for i in range(quantidade_clusters)
                ],
                ticktext=[
                    f"Cluster {i}"
                    for i in range(quantidade_clusters)
                ]
            )
        )


        # EXIBIÇÃO DOS GRÁFICOS DE CLUSTERS
        col1, col2 = st.columns(2)

        col1.plotly_chart(
            fig5,
            use_container_width=True
        )

        col2.plotly_chart(
            fig6,
            use_container_width=True
        )


       
        # CARACTERÍSTICAS OPERACIONAIS POR CLUSTER
        st.divider()

        st.subheader("Características Operacionais por Cluster")

        medias_cluster = (
            dados_ml.groupby("cluster")[variaveis]
            .mean()
            .reset_index()
        )

        medias_cluster["cluster"] = (
            medias_cluster["cluster"].apply(
                lambda x: f"Cluster {x}"
            )
        )

        medias_cluster = medias_cluster.rename(
            columns={
                "cluster": "Cluster",
                "producao_unidades": "Produção Média",
                "vibracao_mm_s": "Vibração Média (mm/s)",
                "corrente_a": "Corrente Média (A)",
                "temperatura_c": "Temperatura Média (°C)"
            }
        )

        st.dataframe(
            medias_cluster.round(2),
            use_container_width=True,
            hide_index=True
        )


        
        # RESULTADOS DO AGRUPAMENTO
        with st.expander("Visualizar resultados do agrupamento"):

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )


else:

    st.info(
        "Para iniciar a análise, faça o upload da base de dados CSV "
        "utilizando o menu lateral."
    )



# RODAPÉ
st.divider()

st.caption(
    "Python para Data Science | UNISENAI | 2026"
)
