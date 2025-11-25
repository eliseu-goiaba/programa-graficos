import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard Netflix",
    page_icon="📺",
    layout="wide"
)

st.title("📺 Dashboard Netflix — Home")



st.markdown("""
Bem-vindo ao Dashboard Netflix!  
Use o menu lateral para navegar entre as páginas e explorar gráficos estáticos e interativos.
""")

# Carregar dataset
@st.cache_data
def load_data():
    return pd.read_csv("netflix_titles.csv")

df = load_data()

st.subheader("Prévia do dataset")
st.dataframe(df.head(10))

st.sidebar.success("Selecione uma página acima 👆")


with st.sidebar.expander("📘 Documentação"):
    st.markdown("<colar o texto resumido aqui>")
