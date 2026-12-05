
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dados = {
    "categoria": [
        "Salário", "Aluguel", "Mercado", "Internet",
        "Freelance", "Água", "Luz", "Transporte",
        "Farmácia", "Lazer"
    ],
    "valor": [
        3500, -950, -620, -110,
        450, -95, -180, -220,
        -75, -160
    ]
}

df = pd.DataFrame(dados)

# Define cores para entradas e despesas
cores = np.where(
    df["valor"] >= 0,
    "seagreen",
    "indianred"
)

fig = plt.figure(figsize=(13, 8), constrained_layout=True)

gs = fig.add_gridspec(2, 2) #grid

ax1 = fig.add_subplot(gs[0, :])
ax2 = fig.add_subplot(gs[1, 0])
ax3 = fig.add_subplot(gs[1, 1])

barras = ax1.bar(df["categoria"], df["valor"], color=cores)
ax1.axhline(y=0, color="black", linewidth=0.8) #controla linha horizontal
ax1.bar_label(barras, padding=3)
ax1.set_title("Entradas e despesas")
ax1.set_ylabel("Valor (R$)")

barras_h = ax2.barh(df["categoria"], df["valor"], color=cores)
ax2.axvline(x=0, color="black", linewidth=0.8) #controla linha vertical
ax2.bar_label(barras_h, padding=3)
ax2.set_title("Movimentações horizontais")

ax3.plot(df["categoria"], df["valor"], marker="o", color="steelblue")
ax3.axhline(y=0, color="black", linewidth=0.8)
ax3.set_title("Variação das movimentações")

#soma todos os valores
saldo = df["valor"].sum()

# cria um subtitulo para informar o saldo total
fig.suptitle(f"Resumo financeiro | Saldo: R$ {saldo:.2f}")

#salva o gráfico em formato SVG
plt.savefig("resumo_financeiro.svg", format="svg", bbox_inches="tight")
plt.show()
