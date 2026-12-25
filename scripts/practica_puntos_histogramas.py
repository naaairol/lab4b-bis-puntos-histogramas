# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_express.csv en `ventas`
    #         Imprime shape, dtypes y las primeras filas.
    #         Pista: pd.read_csv("data/ventas_express.csv")
    # ------------------------------------------------------------------

    ventas = pd.read_csv("data/ventas_express.csv")

    print(ventas.shape)
    print(ventas.dtypes)
    print(ventas.head())

    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------

    # Tablas resumen
    res_tienda = ventas.groupby("tienda")["ventas"].agg(["count", "mean", "median", "std", "min", "max"]).sort_values("median", ascending=False).round(1)

    res_dia = ventas.groupby("tipo_dia")["ventas"].agg(["count", "mean", "median", "std", "min", "max"]).sort_values("median", ascending=False).round(1)

    # Verificacion resumen por tienda
    if len(ventas) == res_tienda["count"].sum() and (res_tienda["count"] == 30).all():
        print("Los registros coinciden. Un total de:", len(ventas))
    else:
        print(f"ERROR. Los registros no coinciden")

    # Verificacion resumen por tienda
    fin_semana = int(res_dia.loc["Fin de semana", "count"])
    laborable = int(res_dia.loc["Laborable", "count"])

    if res_dia.loc["Fin de semana", "count"] == fin_semana and res_dia.loc["Laborable", "count"] == laborable:
        print(f"Los registros coinciden. {laborable} dias laborables y {fin_semana} fines de semana")
    else:
        print(f"ERROR. Los registros no coinciden")

    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------

    orden = (
        ventas.groupby("tienda")["ventas"]
        .median()
        .sort_values(ascending=False)
        .index.tolist()
    )

    posicion = {tienda: i for i, tienda in enumerate(orden)}
    x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

    # Jitter reproducible
    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    # Grafico de puntos (scatter plot)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(x + jitter,
               ventas["ventas"],
               s=30,
                color= "SKYBLUE",
                alpha=0.65,
                edgecolor = "white",
                linewidth= 0.4)


    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_ylim(0, 4000)
    ax.set_title("Ventas diarias por tienda - piloto express (30 dias)")
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")

    #Marcar la mediana
    pos_tiendas = np.arange(len(orden))
    medianas = res_tienda.loc[orden, "median"].to_numpy()
    medio_ancho = 0.24

    ax.hlines(
        y=medianas,
        xmin=pos_tiendas - medio_ancho,
        xmax=pos_tiendas + medio_ancho,
        colors=ORO,
        linewidth=2.8,
        zorder=5,
        label="Mediana por tienda",
    )

    ax.legend()

    guardar(fig, "puntos_ventas_tienda")


    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------

    colores = ventas["tipo_dia"].map({"Laborable" : AZUL, "Fin de semana" : ORO})
    fig, ax = plt.subplots(figsize = (7,4))

    ax.scatter(x+jitter, ventas["ventas"], s=30, c=colores, alpha=0.65, edgecolor="white",
               linewidth=0.4)
    ax.set_xticks(range(len(orden)))
    ax.set_xticklabels(orden)
    ax.set_title("Tipo de día")

    # Leyenda
    ax.legend(
        handles=[
            Line2D([], [], marker="o", linestyle="", color=AZUL, label="Laborable"),
            Line2D([], [], marker="o", linestyle="", color=ORO, label="Fin de semana"),
        ],
        title="Tipo de día",
    )

    guardar(fig, "puntos_ventas_tipo_dia")    

    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------

    # Histograma
    valores = ventas["ventas"]

    for bins in (10, 40):
        fig, ax = plt.subplots(figsize=(7, 4))
        ax.hist(valores, bins=bins, range=(valores.min(), valores.max()), color=AZUL, edgecolor="white")
        ax.set_title(f"Distribucion de ventas diarias ({bins} intervalos)")
        ax.set_xlabel("Ventas diarias en USD")
        ax.set_ylabel("Dias")
        ax.set_xlim(0, 4000)
        guardar(fig, f"hist_bins{bins}")


    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------

    media, mediana = valores.mean(), valores.median()

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(valores, bins=20, range=(valores.min(), valores.max()), color=AZUL, edgecolor="white")
    ax.axvline(media, color="#872116", linewidth=1.8, label=f"Media: {media:,.0f} USD")
    ax.axvline(mediana, color="#C4DE5B", linewidth=1.8, label=f"Mediana: {mediana:,.0f} USD", linestyle="--")
    ax.set_title(f"Distribucion de ventas diarias ({20} intervalos)")
    ax.set_xlabel("Ventas diarias en USD")
    ax.set_ylabel("Dias")
    ax.set_xlim(0, 4000)
    ax.legend()

    guardar(fig, f"hist_bins{20}")

    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------

    fig, axes = plt.subplots(1, 2, figsize=(9,4), sharex=True, sharey=True)

    for ax, grupo, color in zip(axes, ["Laborable", "Fin de semana"], [AZUL, ORO]):
        datos = ventas.loc[ventas["tipo_dia"] == grupo, "ventas"]
        ax.hist(datos, bins=20, range=(valores.min(), valores.max()), color=color, edgecolor="white")
        ax.axvline(datos.median(), color="black", linewidth=1.2, linestyle="-")
        ax.set_title(f"{grupo} (n = {len(datos)})")
        ax.set_xlabel("Ventas diarias (USD)")
    
    axes[0].set_ylabel("Dias")
    axes[0].set_xlim(0, 4000)
    fig.suptitle("Ventas diarias por tipo de dia (20 intervalos)")

    guardar(fig, "hist_por_tipo_dia")
    

    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------

    print(f"Listo: revisa los graficos en {SALIDA}/")

    for bins in (10, 20, 40):
        conteos, _ = np.histogram(valores, bins=bins, range=(valores.min(), valores.max()))
        print(f"Conteos ({bins} bins): {conteos.tolist()} (suma={conteos.sum()})")

    cols = ["fecha", "tienda", "tipo_dia", "ventas"]
    print("3 valores mas bajos:")
    print(ventas.nsmallest(3, "ventas")[cols].to_string(index=False))

    print("3 valores mas altos:")
    print(ventas.nlargest(3, "ventas")[cols].to_string(index=False))

    archivos = sorted(SALIDA.glob("*.png"))
    print(f"Graficos en {SALIDA}/: {len(archivos)} ({[p.name for p in archivos]})")
    assert len(archivos) == 6, f"Se esperaban 6 graficos PNG, pero hay {len(archivos)}"

    print(f"Listo: revisa los graficos en {SALIDA}/")


if __name__ == "__main__":
    main()
