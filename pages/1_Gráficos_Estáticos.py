import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Gráficos Estáticos")

# Carregar dataset
@st.cache_data
def load_data():
    return pd.read_csv("netflix_titles.csv")

df = load_data()

# ------ FILTROS ------
st.sidebar.header("Filtros")

tipos = st.sidebar.multiselect(
    "Selecione o tipo:",
    df["type"].unique(),
    default=df["type"].unique()
)

anos = st.sidebar.slider(
    "Selecione o período:",
    int(df["release_year"].min()),
    int(df["release_year"].max()),
    (2000, 2021)
)

paises = st.sidebar.multiselect(
    "Filtrar por país:",
    options=df["country"].dropna().unique(),
    default=[]
)

# Aplicação dos filtros
df_filtro = df[df["type"].isin(tipos)]
df_filtro = df_filtro[df_filtro["release_year"].between(anos[0], anos[1])]

if paises:
    df_filtro = df_filtro[df_filtro["country"].isin(paises)]

st.write("### Base filtrada:", df_filtro.shape[0], "registros")

tab1, tab2, tab3, tab4 = st.tabs([
    "🎞 Filmes x Séries",
    "📅 Distribuição por Ano",
    "🌎 Países",
    "🔞 Classificação (Rating)"
])

# --- GRÁFICO 1: Filmes x Séries ---
with tab1:
    st.subheader("Contagem de Filmes e Séries")
    contagem = df_filtro["type"].value_counts()

    fig, ax = plt.subplots()
    contagem.plot(kind="bar", ax=ax)
    ax.set_xlabel("Tipo")
    ax.set_ylabel("Quantidade")
    st.pyplot(fig)

# --- GRÁFICO 2: Distribuição por Ano ---
with tab2:
    st.subheader("Quantidade de títulos por ano")
    fig, ax = plt.subplots(figsize=(8, 4))
    df_filtro["release_year"].value_counts().sort_index().plot(kind="line", ax=ax)
    st.pyplot(fig)

# --- GRÁFICO 3: Top Países ---
with tab3:
    st.subheader("Top 10 países com mais títulos")
    top_paises = df_filtro["country"].value_counts().head(10)

    fig, ax = plt.subplots()
    top_paises.plot(kind="barh", ax=ax)
    ax.invert_yaxis()
    st.pyplot(fig)

# --- GRÁFICO 4: Distribuição por Rating ---
with tab4:
    st.subheader("Distribuição de classificação (Rating)")
    fig, ax = plt.subplots()
    df_filtro["rating"].value_counts().plot(kind="bar", ax=ax)
    st.pyplot(fig)
