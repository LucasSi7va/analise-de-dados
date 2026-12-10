"""Gera um dataset fictício de vendas de uma loja para servir de base à análise."""
import numpy as np
import pandas as pd

np.random.seed(42)

N_DIAS = 365
data_inicio = pd.Timestamp("2025-01-01")
datas = pd.date_range(data_inicio, periods=N_DIAS, freq="D")

produtos = {
    "Notebook": "Eletrônicos",
    "Smartphone": "Eletrônicos",
    "Fone de Ouvido": "Eletrônicos",
    "Mouse": "Eletrônicos",
    "Camiseta": "Vestuário",
    "Calça Jeans": "Vestuário",
    "Tênis": "Vestuário",
    "Sofá": "Casa",
    "Mesa": "Casa",
    "Luminária": "Casa",
}

preco_base = {
    "Notebook": 3500, "Smartphone": 2200, "Fone de Ouvido": 150, "Mouse": 80,
    "Camiseta": 60, "Calça Jeans": 120, "Tênis": 250,
    "Sofá": 1800, "Mesa": 700, "Luminária": 90,
}

regioes = ["Sudeste", "Sul", "Nordeste", "Centro-Oeste", "Norte"]

linhas = []
for data in datas:
    n_vendas_dia = np.random.poisson(8)
    for _ in range(n_vendas_dia):
        produto = np.random.choice(list(produtos.keys()))
        categoria = produtos[produto]
        regiao = np.random.choice(regioes, p=[0.35, 0.2, 0.2, 0.15, 0.1])
        quantidade = np.random.randint(1, 5)
        variacao_preco = np.random.normal(1.0, 0.05)
        preco_unitario = round(preco_base[produto] * variacao_preco, 2)
        linhas.append({
            "data": data,
            "produto": produto,
            "categoria": categoria,
            "regiao": regiao,
            "quantidade": quantidade,
            "preco_unitario": preco_unitario,
        })

df = pd.DataFrame(linhas)
df["total_venda"] = (df["quantidade"] * df["preco_unitario"]).round(2)

# Introduz alguns valores ausentes de propósito para demonstrar tratamento de dados
idx_nulos = np.random.choice(df.index, size=30, replace=False)
df.loc[idx_nulos, "preco_unitario"] = np.nan
df.loc[idx_nulos, "total_venda"] = np.nan

df.to_csv("vendas_loja.csv", index=False)
print(f"Dataset gerado com {len(df)} linhas -> vendas_loja.csv")
