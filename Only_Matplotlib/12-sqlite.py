
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

#A TABELA NÃO EXISTE 
conexao = sqlite3.connect("financas.db")

#trnasformando a tabela em um dataframe
df = pd.read_sql_query(
    "SELECT * FROM movimentacoes",
    conexao
)

conexao.close() #encerrando a conexão com o banco de dados

df["data"] = pd.to_datetime(df["data"])

despesas = df[df["tipo"] == "gasto"]

#agrupando as despesas por mês e somando os valores
despesas_mensais = (
    despesas
    .groupby(despesas["data"].dt.month)["valor"]
    .sum()
)

plt.figure(figsize=(10, 5))

#grafico de linha com os valores das despesas mensais
plt.plot(
    despesas_mensais.index,
    despesas_mensais.values,
    marker="o"
)

plt.title("Despesas mensais")
plt.xlabel("Mês")
plt.ylabel("Valor (R$)")
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

