
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#dados com 3 arrays para comparar a distribuição de vendas entre 3 filiais
dados = {
    "Filial A": [120, 135, 140, 145, 150, 155, 160, 170, 180, 190, 195, 205],
    "Filial B": [90, 100, 110, 115, 120, 125, 130, 135, 140, 145, 150, 350],
    "Filial C": [180, 185, 190, 195, 200, 205, 210, 215, 220, 225, 230, 235]
}
#transforma em dataframe
df = pd.DataFrame(dados)

# cria o subplots e define o tamanho da figura
fig, ax = plt.subplots(figsize=(11, 6))

#cria o grafico mostrando media, outliers e whiskers
boxplot = ax.boxplot(
    [df["Filial A"], df["Filial B"], df["Filial C"]],
    showmeans=True,
    showfliers=True,
    patch_artist=True,
    whis=1.5
)

cores = ["steelblue", "seagreen", "indianred"]

for caixa, cor in zip(boxplot["boxes"], cores):
    caixa.set_facecolor(cor)

ax.set_xticks([1, 2, 3], ["Filial A", "Filial B", "Filial C"])
ax.set_title("Distribuição de vendas por filial")
ax.set_ylabel("Vendas")
ax.grid(axis="y", alpha=0.3)

plt.savefig("analise_boxplot.svg", format="svg", bbox_inches="tight")
plt.show()
  