import pandas as pd
import numpy as np
import unicodedata
from pathlib import Path
from sklearn.model_selection import train_test_split

def _resolve_first_existing_path(candidates):
    base_dir = Path(__file__).resolve().parent  # pasta do script atual
    for folder in ["Data", "Dados"]:
        data_dir = base_dir / folder  # sem "src"
        for candidate in candidates:
            candidate_path = data_dir / candidate
            if candidate_path.exists():
                return candidate_path
    raise FileNotFoundError(f"Nenhum dos arquivos foi encontrado: {candidates}")


def _fix_duplicate_columns(df):
    df = df.loc[:, ~df.columns.duplicated()]
    if list(df.columns).count("UF do início de transporte") > 1:
        cols = list(df.columns)
        indices = [i for i, col in enumerate(cols) if col == "UF do início de transporte"]
        if len(indices) >= 2:
            cols[indices[1]] = "UF do fim do transporte"
            df.columns = cols
    return df

def _normalize_chave_acesso(df):
    """Normaliza a chave de acesso numérica."""
    if "Chave de Acesso" in df.columns:
        def normalize_key(key):
            try:
                if pd.isna(key): return key
                key_str = str(key).replace(",", ".")
                key_float = float(key_str)
                return int(key_float)
            except:
                return key
        df["Chave de Acesso"] = df["Chave de Acesso"].apply(normalize_key)
    return df

def _normalize_text(texto):
    """Remove acentos e deixa maiúsculo."""
    if pd.isna(texto): return texto
    t = unicodedata.normalize("NFD", str(texto))
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return t.strip().upper()

cte_all = pd.concat([
    pd.read_csv(_resolve_first_existing_path(["CTE-24-25(in).csv"]), sep=";"),
    pd.read_csv(_resolve_first_existing_path(["CTE-22-23-24(in).csv"]), sep=";")
], ignore_index=True)

graneis_all = pd.concat([
    pd.read_csv(_resolve_first_existing_path(["Graneis-24-25(in).csv"]), sep=";"),
    pd.read_csv(_resolve_first_existing_path(["Graneis-22-23-24(in).csv"]), sep=";")
], ignore_index=True)

cte_all = cte_all[cte_all["Produto"].fillna("").str.upper().str.contains("GESSO|CALCARIO", na=False)]
graneis_all = graneis_all[graneis_all["Produto"].fillna("").str.upper().str.contains("GESSO|CALCARIO", na=False)]

cte_train, cte_test = train_test_split(cte_all, test_size=0.3, random_state=42)
graneis_train, graneis_test = train_test_split(graneis_all, test_size=0.3, random_state=42)

for df in [cte_train, cte_test, graneis_train, graneis_test]:
    df = _fix_duplicate_columns(df)
    df = _normalize_chave_acesso(df)

train_data = pd.merge(graneis_train, cte_train, on="Chave de Acesso", how="left", suffixes=("_graneis", "_cte"))
test_data  = pd.merge(graneis_test, cte_test, on="Chave de Acesso", how="left", suffixes=("_graneis", "_cte"))

def limpar_dataset(df):
    # Substituir "0" em colunas categóricas por NaN
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].replace("0", np.nan)

    # Tratar numéricos com vírgula
    for col in df.columns:
        if df[col].dtype == "object":
            try:
                if df[col].str.contains(",", regex=False).any():
                    df[col] = df[col].str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
                    df[col] = pd.to_numeric(df[col], errors="ignore")
            except:
                pass

    # Converter colunas numéricas
    for col in ["Valor Total da Prestação do Serviço", "Valor do ICMS", "Valor total da carga", "Quantidade de Carga 01"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Criar Valor Sem ICMS se não existir
    if {"Valor Total da Prestação do Serviço", "Valor do ICMS"}.issubset(df.columns):
        df["Valor Sem ICMS"] = df["Valor Total da Prestação do Serviço"] - df["Valor do ICMS"]

    # Corrigir escala de Quantidade de Carga
    if "Quantidade de Carga 01" in df.columns and df["Quantidade de Carga 01"].max() > 1000:
        df["Quantidade de Carga 01"] = df["Quantidade de Carga 01"] / 1000

    df = df.drop_duplicates(subset=["Chave de Acesso"], keep="first")
    return df

train_data = limpar_dataset(train_data)
test_data  = limpar_dataset(test_data)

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

def buscar_distancia(row):
    origem = f"{_normalize_text(row['Cidade de início de transporte'])}-{_normalize_text(row['UF do início de transporte'])}"
    destino = f"{_normalize_text(row['Cidade de fim do transporte'])}-{_normalize_text(row['UF do fim do transporte'])}"
    return tabela_distancias.get((origem, destino), np.nan)

for df in [train_data, test_data]:
    if {"Cidade de início de transporte", "UF do início de transporte", "Cidade de fim do transporte", "UF do fim do transporte"}.issubset(df.columns):
        df["distancia_rota"] = df.apply(buscar_distancia, axis=1)
    df["distancia_rota"].fillna(df["distancia_rota"].median(), inplace=True)

for df in [train_data, test_data]:
    if {"Valor Total da Prestação do Serviço", "Quantidade de Carga 01"}.issubset(df.columns):
        df["valor_por_tonelada"] = df["Valor Total da Prestação do Serviço"] / (df["Quantidade de Carga 01"] + 1)
    if {"Valor Total da Prestação do Serviço", "distancia_rota"}.issubset(df.columns):
        df["frete_por_km"] = df["Valor Total da Prestação do Serviço"] / (df["distancia_rota"] + 1)

def get_train_data():
    return train_data.copy()

def get_test_data():
    return test_data.copy()

if __name__ == "__main__":
    print(f"Treino: {train_data.shape} | Teste: {test_data.shape}")
    print("\nColunas disponíveis:", list(train_data.columns))
    print("\nAmostra de dados:\n", train_data.head())
