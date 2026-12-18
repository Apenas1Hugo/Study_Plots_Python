import pandas as pd

df = pd.DataFrame({
    "descricao": ["Venda", "Aluguel", "Freela"],
    "tipo": ["ganho", "gasto", "ganho"],
    "valor": [500.0, 1200.0, 300.0],
})

VERDE = "\033[92m"
VERMELHO = "\033[91m"
RESET = "\033[0m"

# Cabeçalho
print(f"{'descricao':<12} | {'tipo':<8} | {'valor':>10}")
print("-" * 36)

# Linhas coloridas
for _, row in df.iterrows():
    cor = VERDE if row["tipo"] == "ganho" else VERMELHO
    print(f"{cor}{row['descricao']:<12} | {row['tipo']:<8} | {row['valor']:>10.2f}{RESET}")
