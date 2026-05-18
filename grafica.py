import pandas as pd
import matplotlib.pyplot as plt

colores = []
df = pd.read_csv("ventas.csv")
for col in df["Ventas"]:
    if col  > 1000:
        colores.append("green")
    elif 1000 > col > 500:
        colores.append("yellow")
    else:
        colores.append("red")
plt.figure(figsize=(8,5))
plt.bar(df["Mes"], df["Ventas"], color = colores)
plt.title("Ventas por mes")
plt.xlabel("Mes")
plt.ylabel("Ventas")
for i,v in enumerate(df["Ventas"]):
    plt.text(i, v + 20, str(v))
plt.show()
plt.savefig("grafica.png")

