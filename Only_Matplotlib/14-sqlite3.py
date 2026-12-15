import sqlite3
import pandas as pd
import numpy as np


conexao = sqlite3.connect("financas.db")


cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS  movimentacoes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT,
    tipo TEXT,
    valor REAL
)
""")

cursor.execute("SELECT COUNT(*) FROM movimentacoes")

if cursor.fetchone()[0] == 0:
    dados = [
        ("2026-01-05", "ganho", 3000),
        ("2026-01-08", "gasto", -1000),
        ("2026-01-12", "gasto", -450),
        ("2026-02-05", "ganho", 3200)
    ]

    cursor.executemany("""
    INSERT INTO movimentacoes (data, tipo, valor)
    VALUES (?, ?, ?)
    """, dados)

conexao.commit()
#tabela sql em um dataframe pandas
with sqlite3.connect("financas.db") as conexao:
    df = pd.read_sql_query(
        "SELECT data, valor, tipo FROM movimentacoes",
        conexao
    )

ganho = df[df["tipo"] == "ganho"]
gasto = df[df["tipo"] == "gasto"]


conexao.close()

print(df.head())