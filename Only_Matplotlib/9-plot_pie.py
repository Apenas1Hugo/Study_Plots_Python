
import pandas as pd
import matplotlib.pyplot as plt

#dados com despesas mensais em diferentes categorias
dados = {
    "mes": [
        "Jan", "Jan", "Jan", "Fev", "Fev", "Fev",
        "Mar", "Mar", "Mar", "Abr", "Abr", "Abr",
        "Mai", "Mai", "Mai", "Jun", "Jun", "Jun"
    ],
    "categoria": [
        "Moradia", "Alimentação", "Transporte",
        "Moradia", "Alimentação", "Transporte",
        "Moradia", "Alimentação", "Transporte",
        "Moradia", "Alimentação", "Transporte",
        "Moradia", "Alimentação", "Transporte",
        "Moradia", "Alimentação", "Transporte"
    ],
    "valor": [
        1000, 650, 250,
        1000, 700, 300,
        1000, 600, 350,
        1100, 750, 300,
        1100, 800, 350,
        1100, 700, 300
    ]
}
#cria dataframe
df = pd.DataFrame(dados)
#soma as despesas por mês e calcula a média móvel de 3 meses
despesas_mensais = df.groupby("mes")["valor"].sum()
media_movel = despesas_mensais.rolling(window=3).mean()

#soma as despesas por categoria no mês de maio
despesas_categoria = df[df["mes"] == "Mai"].groupby("categoria")["valor"].sum()

#cria subplots para o gráfico de linha e o gráfico de pizza
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

ax1.plot(
    despesas_mensais.index,
    despesas_mensais.values,
    marker="o",
    linewidth=2,
    label="Despesas mensais"
)

ax1.plot(
    media_movel.index,
    media_movel.values,
    linestyle="--",
    marker="s",
    label="Média móvel"
)

ax1.set_title("Evolução das despesas")
ax1.set_xlabel("Meses")
ax1.set_ylabel("Valor (R$)")
ax1.grid(alpha=0.3)
ax1.legend()

ax2.pie(
    despesas_categoria.values,
    labels=despesas_categoria.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=[0.05, 0, 0]
)

ax2.set_title("Distribuição das despesas em maio")

plt.tight_layout()
plt.savefig("analise_despesas.svg", format="svg", bbox_inches="tight")
plt.show()
