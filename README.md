# Actividad 2: Análisis Exploratorio de Datos de Viviendas Protegidas

## 👥 Integrantes del Grupo
- **Beatriz** B-Ruiz-ujaen (Creadora del repositorio base)
- **Yifan Ma** evanma0211 (métricas por comunidad autónoma)
- [Compañero 3]
- [Compañero 4]

## 📊 Dataset Seleccionado
- **Fuente:** [Fundación Civio - Viviendas protegidas desde 1991 por comunidad autónoma](https://datos.civio.es/dataset/viviendas-protegidas-desde-1991-por-comunidad-autonoma/)
- **Descripción:** Serie histórica de construcción y calificación de viviendas protegidas en España desglosada por comunidades autónomas.

## 📈 Objetivos del Análisis Exploratorio
1. Estructura general (número de filas y columnas).
2. Cálculo de métricas básicas (promedio, máximos y mínimos por comunidad autónoma).
3. Generación de figuras y gráficos representativos.

## 📋 Resultados: métricas por comunidad autónoma (objetivo 2)

*Aportación de Yifan Ma (@evanma0211).*

El script `analisis_ccaa.py` suma, para cada comunidad autónoma y año, las viviendas protegidas calificadas del fichero `journalist.csv`. A partir de esos totales anuales calcula el total del periodo, la media anual, el máximo y el mínimo anual, el número de años con datos y el año en que se alcanzó el máximo. La tabla completa se guarda en [`metricas_ccaa.csv`](metricas_ccaa.csv).

Para reproducirlo:

```bash
python analisis_ccaa.py
```

| Comunidad autónoma | Total | Media anual | Máximo anual | Mínimo anual | Años con datos | Año del máximo |
|---|---:|---:|---:|---:|---:|---:|
| Andalucía | 309 388 | 8 839.7 | 20 944 | 63 | 35 | 1996 |
| Madrid | 282 328 | 8 066.5 | 20 209 | 1 815 | 35 | 2007 |
| Comunitat Valenciana | 193 177 | 5 519.3 | 15 798 | 29 | 35 | 1996 |
| Cataluña | 125 509 | 3 586.0 | 7 013 | 617 | 35 | 2010 |
| País Vasco | 88 708 | 2 334.4 | 5 523 | 84 | 38 | 2011 |
| Castilla-La Mancha | 81 406 | 1 596.2 | 6 350 | 1 | 51 | 1995 |
| Galicia | 66 489 | 1 899.7 | 5 104 | 2 | 35 | 1996 |
| Extremadura | 64 032 | 1 829.5 | 4 273 | 49 | 35 | 1995 |
| Asturias | 60 874 | 882.2 | 2 790 | 5 | 69 | 1995 |
| Castilla y León | 52 149 | 1 682.2 | 3 619 | 4 | 31 | 2007 |
| Murcia | 50 048 | 1 614.5 | 4 579 | 20 | 31 | 1996 |
| Navarra | 49 329 | 1 370.2 | 3 006 | 62 | 36 | 2006 |
| Canarias | 42 873 | 997.0 | 4 395 | 16 | 43 | 1997 |
| Aragón | 42 679 | 1 219.4 | 4 956 | 33 | 35 | 2008 |
| Illes Balears | 15 544 | 485.8 | 1 667 | 9 | 32 | 1995 |
| La Rioja | 14 969 | 575.7 | 1 287 | 5 | 26 | 1998 |
| Cantabria | 13 193 | 399.8 | 1 686 | 1 | 33 | 2009 |
| Melilla | 5 130 | 197.3 | 835 | 2 | 26 | 2002 |
| Ceuta | 2 423 | 186.4 | 442 | 34 | 13 | 1998 |

![Viviendas protegidas por comunidad autónoma](grafico_ccaa.png)

**Observaciones principales**

- Andalucía (309 388) y Madrid (282 328) concentran el mayor número de viviendas protegidas del periodo, seguidas de la Comunitat Valenciana (193 177).
- En la mayoría de comunidades el máximo anual se sitúa entre 1995 y 2011, con dos picos frecuentes: mediados de los noventa y el periodo 2006–2011.
- Ceuta y Melilla presentan los valores más bajos, coherentes con su tamaño.
- El número de años con datos varía entre comunidades, por lo que las medias anuales deben compararse con cautela.
