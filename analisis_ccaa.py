"""Métricas básicas por comunidad autónoma.

Autora: Yifan Ma (@evanma0211)

Para cada comunidad autónoma calcula el total de viviendas protegidas
calificadas y, a partir de los totales anuales, la media, el máximo y el
mínimo por año. Guarda la tabla en `metricas_ccaa.csv` y la figura en
`grafico_ccaa.png`.
"""

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("journalist.csv")

# Total de viviendas por comunidad autónoma y año
anual = df.groupby(["ccaa", "year"])["value"].sum().reset_index()

# Métricas por comunidad autónoma (sobre los años con datos)
metricas = (
    anual.groupby("ccaa")["value"]
    .agg(total="sum", media_anual="mean", max_anual="max", min_anual="min", años_con_datos="count")
    .sort_values("total", ascending=False)
    .round(1)
)
# Año en el que cada comunidad alcanzó su máximo anual
idx_max = anual.loc[anual.groupby("ccaa")["value"].idxmax(), ["ccaa", "year"]]
metricas["año_max"] = idx_max.set_index("ccaa")["year"]

print("=== MÉTRICAS POR COMUNIDAD AUTÓNOMA ===")
print(metricas.to_string())
metricas.to_csv("metricas_ccaa.csv")

# Figura: total de viviendas protegidas por comunidad autónoma
fig, ax = plt.subplots(figsize=(9, 6))
metricas["total"].sort_values().plot.barh(ax=ax, color="#1f77b4")
ax.set_xlabel("Total de viviendas protegidas calificadas")
ax.set_ylabel("")
ax.set_title("Viviendas protegidas por comunidad autónoma (total del periodo)")
ax.grid(axis="x", alpha=0.3)
fig.tight_layout()
fig.savefig("grafico_ccaa.png", dpi=100)
print("¡Imagen grafico_ccaa.png generada correctamente!")
