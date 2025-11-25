import streamlit as st

st.title("📘 Documentação do Dashboard")

st.markdown("""
### 🎯 **Objetivo do Dashboard**
Este dashboard foi desenvolvido para realizar uma análise exploratória do dataset **Netflix Filmes e Programas de TV**.
Ele permite visualizar padrões, tendências e distribuições relacionadas a tipos de títulos, anos de lançamento,
países, classificações indicativas e outras informações relevantes.

---

### 🧭 **Como Navegar entre as Seções**
Use o menu lateral (sidebar) para acessar as seguintes páginas:

- **Home**: visão geral e amostra dos dados.  
- **Gráficos Estáticos**: contém quatro visualizações fixas usando Matplotlib.  
- **Gráficos Interativos**: contém duas visualizações dinâmicas com Plotly.  
- **Sobre**: informações gerais sobre o projeto.

Cada página possui abas (tabs) ou seções que organizam os gráficos e análises.

---

### 🎚️ **Como os Filtros Influenciam os Dados**
A barra lateral contém filtros que modificam o subconjunto de dados exibido:

- **Tipo (Movie / TV Show)**  
- **Período (ano mínimo e máximo)**  
- **País**  
- **Categoria / rating**, quando disponível  

Ao ajustar qualquer filtro:
- A base é atualizada instantaneamente  
- Os gráficos são recalculados a partir do novo subconjunto  
- O número total de registros filtrados aparece na tela  

Isso permite comparar diferentes cenários, como:
- Séries lançadas após 2015  
- Filmes produzidos apenas em um país específico  
- Análises por década  

---

### ☁️ **Publicação na Nuvem (Streamlit Cloud)**

Para publicar:

1. **Envie seu projeto para um repositório no GitHub** contendo:  
   - `app.py`  
   - pasta `/pages/`  
   - `requirements.txt`  
   - `netflix_titles.csv`  

2. Acesse o site:  
   👉 https://streamlit.io/cloud

3. Clique em **“New app”**

4. Escolha o repositório do GitHub

5. Preencha:  
   - Branch (geralmente `main`)  
   - Path do arquivo principal: `app.py`  

6. Clique em **Deploy**  

O Streamlit irá instalar os pacotes automaticamente e hospedar seu dashboard na nuvem.

---

### ✔️ Concluindo
Este dashboard foi construído visando clareza, fácil navegação e possibilidades de análise interativa,
permitindo ao usuário explorar o dataset da Netflix de forma visual e dinâmica.
""")
