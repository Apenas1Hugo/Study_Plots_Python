import sqlite3
import pandas as pd


#O MINIMO PARA TRONAR UM DB EM DATAFRAME

conexao = sqlite3.connect("financas.db") #cria uma conexao com o banco de dados

#le o sql e transforma em dataframe
df = pd.read_sql_query(
    "SELECT * FROM movimentacoes", #seleciona toda tabela movimentacoes
    conexao
)

print(df.to_string(index=False)) #printa o dataframe sem o index

conexao.close() # fecha a conexao com o banco de dados