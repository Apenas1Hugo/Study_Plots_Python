import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#dados
dados = {
    "mes": ["Jan", "Fev", "Mar", "Abr"],
    "despesas": [1500, 1800, 1620, 2000]
}
#criação do dataframe
df = pd.DataFrame(dados)

#função de variação percentual
df["variacao"] = df["despesas"].pct_change() * 100

plt.figure(figsize=(10, 5))
plt.plot(df["mes"], df["variacao"], marker="o")

print(df)
plt.show()