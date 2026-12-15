
import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#coneção 
conexao = sqlite3.connect("financas.db")

cursor = conexao.cursor()
#criação da tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS movimentacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT,
    tipo TEXT,
    categoria TEXT,
    valor REAL
)
""")

cursor.execute("SELECT COUNT(*) FROM movimentacoes")

if cursor.fetchone()[0] == 0:
    dados = [
        ("2026-01-05", "ganho", "salario", 3000),
        ("2026-01-08", "gasto", "moradia", -1000),
        ("2026-01-12", "gasto", "alimentacao", -450),
        ("2026-02-05", "ganho", "salario", 3000),
        ("2026-02-10", "gasto", "moradia", -1000),
        ("2026-02-15", "gasto", "alimentacao", -600),
        ("2026-03-05", "ganho", "salario", 3200),
        ("2026-03-10", "gasto", "moradia", -1000),
        ("2026-03-15", "gasto", "alimentacao", -500),
        ("2026-04-05", "ganho", "salario", 3200),
        ("2026-04-10", "gasto", "moradia", -1100),
        ("2026-04-15", "gasto", "alimentacao", -700)
    ]
#insere os dados da tabela
    cursor.executemany("""
    INSERT INTO movimentacoes (data, tipo, categoria, valor)
    VALUES (?, ?, ?, ?)
    """, dados)

conexao.commit()
#tabela sql em um dataframe pandas
df = pd.read_sql_query(
    "SELECT * FROM movimentacoes",
    conexao
)

conexao.close()

df["data"] = pd.to_datetime(df["data"]) #data em formato datetime

df["mes"] = df["data"].dt.month

#cria dataframes separados para ganhos e gastos
ganhos = df[df["tipo"] == "ganho"] 
gastos = df[df["tipo"] == "gasto"]

resumo_mensal = df.groupby(["mes", "tipo"])["valor"].sum().unstack(fill_value=0)

saldo_mensal = df.groupby("mes")["valor"].sum().cumsum() #saldo acumulado

despesas_categoria = gastos.groupby("categoria")["valor"].sum().abs() #despesas por categoria

variacao = despesas_categoria.pct_change() * 100

cores = np.where(resumo_mensal["ganho"] >= resumo_mensal["gasto"].abs(), "seagreen", "indianred") #cores para o gráfico de evolução do saldo

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(17, 5))

fig.patch.set_facecolor("#eeeeee")
#cria grafico de linhas para ganhos e gastos
ax1.plot(
    resumo_mensal.index,
    resumo_mensal["ganho"],
    marker="o",
    label="Ganhos"
)

ax1.plot(
    resumo_mensal.index,
    resumo_mensal["gasto"].abs(),
    marker="s",
    label="Gastos"
)

ax1.set_title("Ganhos x Gastos")
ax1.legend()
ax1.grid(alpha=0.3)

#cria grafico de barras para evolução do saldo
ax2.bar(
    saldo_mensal.index,
    saldo_mensal.values,
    color=cores
)

ax2.set_title("Evolução do saldo")
ax2.axhline(0, color="black", linewidth=0.8)
ax2.grid(axis="y", alpha=0.3)

#cria grafico de pizza para despesas por categoria
ax3.pie(
    despesas_categoria.values,
    labels=despesas_categoria.index,
    autopct="%1.1f%%",
    startangle=90
)

ax3.set_title("Despesas por categoria")

plt.tight_layout()
plt.show()