import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Gráficos Interativos (Plotly)")

# Carregar dataset
@st.cache_data
def load_data():
    return pd.read_csv("netflix_titles.csv")

df = load_data()

# ------ FILTROS ------
st.sidebar.header("Filtros Interativos")

tipo = st.sidebar.selectbox("Tipo:", df["type"].unique())
ano = st.sidebar.slider(
    "Ano mínimo:",
    int(df["release_year"].min()),
    int(df["release_year"].max()),
    2010
)

df_filtro = df[
    (df["type"] == tipo) &
    (df["release_year"] >= ano)
]

st.write("### Base filtrada:", df_filtro.shape[0], "registros")

# --- INTERATIVO 1: Lançamentos por Ano ---
st.subheader("📅 Quantidade de títulos ao longo dos anos")
fig1 = px.line(
    df_filtro["release_year"].value_counts().sort_index(),
    title="Evolução de lançamentos"
)
st.plotly_chart(fig1, use_container_width=True)

# --- INTERATIVO 2: País x Quantidade ---
st.subheader("🌎 Países com mais títulos")
fig2 = px.bar(
    df_filtro["country"].value_counts().head(15),
    title="Top países"
)
st.plotly_chart(fig2, use_container_width=True)
