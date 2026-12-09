
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#dados
dados = {
    "data": [
        "01/11/2026", "03/11/2026", "05/11/2026",
        "08/11/2026", "12/11/2026", "15/11/2026",
        "20/11/2026", "25/11/2026", "30/11/2026"
    ],
    "tipo": [
        "ganho", "gasto", "gasto",
        "ganho", "gasto", "ganho",
        "gasto", "gasto", "ganho"
    ],
    "valores": [
        2500, -350, -200,
        800, -500, 300,
        -450, -250, 600
    ]
}

df = pd.DataFrame(dados)
df["data"] = pd.to_datetime(df["data"], dayfirst=True)

cores = np.where(df["valores"] < 0, "red", "green")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 4))

#cor de fundo
fig.patch.set_facecolor("gray")
ax1.set_facecolor("gray")
ax2.set_facecolor("gray")


ax1.plot(
    df["data"],
    df["valores"].cumsum(),
    marker="o",
    color="white",
    linewidth=2
)

ax1.set_title("Evolução do saldo", color="white")
ax1.set_xlabel("Data", color="white")
ax1.set_ylabel("Saldo (R$)", color="white")
ax1.tick_params(colors="white")
ax1.grid(alpha=0.3)

barras = ax2.bar(
    df["data"],
    df["valores"],
    color=cores
)

ax2.set_title("Movimentações financeiras", color="white")
ax2.set_xlabel("Data", color="white")
ax2.set_ylabel("Valor (R$)", color="white")
ax2.tick_params(colors="white")
ax2.axhline(0, color="white", linewidth=0.8)
ax2.grid(axis="y", alpha=0.3)

fig.autofmt_xdate()
plt.tight_layout()
plt.show()