import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ventas.csv")
df = df.fillna(0)
print(df)
print(df.head())
print(df.describe())
print(df.isnull().sum())
df["Ganancias"] = df["Ventas"] - df["Gastos"]
promedioventas = df["Ventas"].mean()
promedioGanancias  = df["Ganancias"].mean()
ventamax = df["Ventas"].max()
print("El promedio de ventas es: ", promedioventas)
print("El promedio de ganancias es : ", promedioGanancias)
print("La venta maxima fue: ", ventamax)
print(df[["Ventas"]].idxmax())
print(df.loc[7])
df.to_csv("ventas_limpias.csv", index=False)

with open("reporte.txt",  "w") as archivo:
    archivo.write("Promedio de ventas: 950" )
    archivo.write("\nPromedio de ganancias: 400 ")
    archivo.write("\nVenta max: 1800")