
import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "data": [
        "2026-11-03",
        "2026-11-05",
        "2026-11-07",
        "2026-11-10",
        "2026-11-12",
        "2026-11-15",
        "2026-11-18",
        "2026-11-20",
        "2026-11-24",
        "2026-11-28"
    ],
    "categoria": [
        "Salário",
        "Conta de luz",
        "Mercado",
        "Serviço freelance",
        "Conta de água",
        "Transporte",
        "Internet",
        "Salário",
        "Farmácia",
        "Lazer"
    ],
    "valor": [
        3500.00,
        -185.50,
        -620.80,
        450.00,
        -95.00,
        -180.00,
        -109.90,
        3500.00,
        -75.50,
        -220.00
    ]
}
df = pd.DataFrame(dados)
df["data"] = pd.to_datetime(df["data"])

fig = plt.figure(figsize=(12, 6), constrained_layout=True)

gs = fig.add_gridspec(2, 2)
ax1 = fig.add_subplot(gs[0, :])
ax2 = fig.add_subplot(gs[1, 0])
ax3 = fig.add_subplot(gs[1, 1])


linhas = ax1.plot(df["data"], df["valor"])

ax1.grid(True)
ax1.set_title("mes de novembro")
ax1.set_xlabel("datas")
ax1.set_ylabel("valores")

pizza = ax2.bar(df["categoria"], df["valor"])

ax2.set_title("barras")

barrahorintal = ax3.barh(df["categoria"], df["valor"])
ax3.set_title("barras horizontais")


plt.show()