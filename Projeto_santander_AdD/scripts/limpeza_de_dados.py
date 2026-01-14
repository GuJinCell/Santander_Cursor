import pandas as pd

dados = [
  ["Chocolate", "Brigadeiro", "Ganache de chocolate", 45.00,"2026-01-05"],
    ["Baunilha", "Morango", "Chantilly", 40.00,"2026-01-07"],
    ["Cenoura", "Chocolate", "Calda de chocolate", 38.00,"2026-01-08"],
    ["Coco", "Doce de leite", "Coco ralado", 42.00,"2026-01-07"],
    ["Limão", "Creme de limão", "Merengue", 39.00, "2026-01-06"]
]
df = pd.DataFrame(dados, columns =["Massa","Recheio","Cobertura","Preço","Validade"])
df["Preço"] = df["Preço"].astype(float)
df["Validade"] = pd.to_datetime(df["Validade"],format="%Y-%m-%d")
print(df.head())
print("--------------------------------------------")
print(df.info())
print("----------------------")
print(df.describe())
print("----------------------")
print(df.isna().sum())