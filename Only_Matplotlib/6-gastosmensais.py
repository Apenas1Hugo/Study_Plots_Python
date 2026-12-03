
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

fig , (ax1,ax2) =  plt.subplots(1, 2, figsize=(12, 6))

linhas = ax1.plot(df["data"], df["valor"])

ax1.set_title("mes de novembro")
ax1.set_xlabel("datas")
ax1.set_ylabel("valores")

pizza = ax2.bar(df["categoria"], df["valor"])

ax2.set_title("barras")

plt.tight_layout()
plt.show()