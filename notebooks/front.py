# app.py
import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from datetime import datetime

st.set_page_config(page_title="Previsão de Fretes", layout="wide")

st.markdown("""
    <style>
        /* Fundo geral */
        .stApp {
            background-color: #0e1117;
            color: #e0e0e0;
        }

        /* Título */
        h1 {
            color: #61dafb;
            text-align: center;
            font-weight: 700;
            margin-bottom: 1rem;
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #1a1f25;
            color: #e0e0e0;
            border-right: 1px solid #333;
        }

        /* Botões */
        .stButton>button {
            background-color: #61dafb;
            color: black;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            transition: 0.3s;
        }
        .stButton>button:hover {
            background-color: #2b8ce3;
            color: white;
        }

        /* Card do resultado */
        .card {
            background-color: #1a1f25;
            padding: 2rem;
            border-radius: 12px;
            box-shadow: 0 0 15px rgba(97, 218, 251, 0.2);
            text-align: center;
        }

        .valor {
            font-size: 2rem;
            font-weight: bold;
            color: #61dafb;
        }

        .info {
            font-size: 1rem;
            color: #cccccc;
        }
    </style>
""", unsafe_allow_html=True)

st.title("Previsão de Fretes com XGBoost")

tabela_distancias = {
    ("BELA VISTA-MS", "COSTA RICA-MS"): 661,
    ("BELA VISTA-MS", "RIO BRILHANTE-MS"): 279,
    ("BELA VISTA-MS", "ALTO TAQUARI-MT"): 747,
    ("CASTRO-PR", "MIRANTE DO PARANAPANEMA-SP"): 453,
    ("ITAU DE MINAS-MG", "CACU-GO"): 670,
    ("ITAU DE MINAS-MG", "PEROLANDIA-GO"): 843,
    ("UBERABA-MG", "MIRANTE DO PARANAPANEMA-SP"): 561,
    ("UBERABA-MG", "PEROLANDIA-GO"): 598,
    ("UBERABA-MG", "ALTO TAQUARI-MT"): 716,
    ("JANDAIA-GO", "MINEIROS-GO"): 346,
    ("JANDAIA-GO", "CACU-GO"): 255,
    ("JANDAIA-GO", "PEROLANDIA-GO"): 308,
}

@st.cache_data
def load_model():
    model_path = Path(__file__).parent / "xgboost_model.pkl"
    return joblib.load(model_path)

model = load_model()

st.sidebar.header("Parâmetros do Frete")

# Data da prestação do serviço
data_previsao = st.sidebar.date_input(
    "Data da prestação do serviço",
    value=datetime.today()
)

st.sidebar.markdown("---")

# Origem e destino
origens = sorted(set([orig for (orig, dest) in tabela_distancias.keys()]))
origem = st.sidebar.selectbox("Cidade de início do transporte", origens)

destinos_possiveis = sorted([dest for (o, dest) in tabela_distancias.keys() if o == origem])
destino = st.sidebar.selectbox("Cidade de fim do transporte", destinos_possiveis)

# Distância automática
distancia = tabela_distancias[(origem, destino)]
st.sidebar.text(f"Distância da rota: {distancia} km")

st.sidebar.markdown("---")

# Informações da carga
carga_ton = st.sidebar.number_input(
    "Quantidade de carga (toneladas)",
    min_value=0.0,
    step=0.1,
    value=10.0
)

valor_total = st.sidebar.number_input(
    "Valor total da carga",
    min_value=0.0,
    step=100.0,
    value=5000.0
)

if st.sidebar.button("Prever frete"):
    # Montagem do DataFrame
    input_df = pd.DataFrame([{
        "Data da Emissão": data_previsao.strftime("%d/%m/%Y"),
        "Cidade de início do transporte": origem,
        "Cidade de fim do transporte": destino,
        "Quantidade de Carga": carga_ton,
        "Valor Total da Prestação do Serviço": valor_total,
        "Distância (km)": distancia
    }])

    # Adicionar colunas faltantes
    model_features = model.named_steps["preprocessor"].feature_names_in_
    for col in model_features:
        if col not in input_df.columns:
            input_df[col] = np.nan

    # Reorganizar colunas
    input_df = input_df[model_features]

    # Geração da previsão
    pred = model.predict(input_df)[0]

    # Exibição centralizada do frete
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div class="card">
            <div class="valor">R$ {pred:,.2f}</div>
            <p class="info">
                Previsão de frete para a rota <b>{origem}</b> → <b>{destino}</b><br>
                Distância: {distancia} km<br>
                Data da prestação: {data_previsao.strftime('%d/%m/%Y')}
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Exibição das métricas do modelo (minimalista)
        st.markdown(f"""
        <div class="card" style="margin-top: 1rem; padding: 1rem; box-shadow: 0 0 10px rgba(97, 218, 251, 0.15);">
            <p class="info" style="text-align: left; margin: 0;">
                <b>Métricas do modelo:</b><br>
                MAE: 549.82<br>
                RMSE: 786.37<br>
                R²: 0.8518<br>
                MAPE: 13.96%
            </p>
        </div>
        """, unsafe_allow_html=True)
