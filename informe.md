# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 23/12/2026

## Resumen ejecutivo

Analicé 120 ventas diarias: la mediana general es USD 1.731,50 y la distribución reúne un grupo laborable bajo y otro de fin de semana más alto. La mediana de fin de semana supera en USD 897,00 a la laborable, aunque detecté valores extremos que afectan la media. Identifiqué un mínimo de USD 320 y un máximo de USD 3.781, además del laborable más alto de USD 2.534. Recomiendo contrastar estos días con registros operativos y evaluar el formato separando laborables y fines de semana antes de escalarlo.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

Confirmé que 4 tiendas x 30 días = 120 y que 80 días laborables + 40 días de fin de semana = 120.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Cumbayá | 30 | 1.999,3 | 1.780,0 | 456,5 | 1.445 | 2.738 |
| El Batán | 30 | 1.569,7 | 1.482,0 | 503,4 | 320 | 2.472 |
| El Inca | 30 | 1.789,0 | 1.589,5 | 440,4 | 1.274 | 2.558 |
| Samborondón | 30 | 2.115,3 | 1.858,0 | 547,5 | 1.566 | 3.781 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | 80 | 1.583,1 | 1.573,5 | 242,7 | 1.025 | 2.534 |
| Fin de semana | 40 | 2.438,8 | 2.470,5 | 473,3 | 320 | 3.781 |
| **Todos** | **120** | **1.868,3** | **1.731,5** | **525,9** | **320** | **3.781** |

Veo que Samborondón tiene la mediana más alta, USD 1.858,00. Las medianas de fin de semana y laborable se separan por USD 897,00. Considero que la mediana es más estable frente a días atípicos.

## 3. Gráfico de puntos

![Ventas diarias por tienda](figuras/puntos_ventas_tienda.png)

Observo que la mayoría de los puntos de laborable se concentra aproximadamente entre USD 1.200 y USD 1.900, mientras los fines de semana quedan en general entre USD 2.000 y USD 2.800. Samborondón presenta la mediana más alta (USD 1.858); sobresalen el mínimo de USD 320 en El Batán y el máximo de USD 3.781 en Samborondón.

![Ventas diarias por tipo de día](figuras/puntos_ventas_tipo_dia.png)

Al colorear los puntos, distingo claramente el grupo laborable, más bajo y compacto, del grupo de fin de semana, más alto y disperso. El día de USD 320 queda muy apartado de los demás fines de semana, y USD 3.781 sobresale en el extremo superior.

## 4. Histogramas y elección de intervalos

![Histograma con 10 bins](figuras/hist_bins10.png)

![Histograma con 20 bins](figuras/hist_bins20.png)

![Histograma con 40 bins](figuras/hist_bins40.png)

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | Distingo los dos grupos principales con una vista general.| Los intervalos anchos ocultan variaciones internas y dejan los extremos en barras aisladas. |
| 20 | Veo con más detalle la concentración laborable y la de fin de semana. | Hay barras vacías entre grupos y en los extremos; se mantiene legible, pero no conviene sobreinterpretar cada barra. |
| 40 | Los intervalos muestran picos locales y huecos con mayor detalle. | La fragmentación produce muchas barras vacías o pequeñas; dificulta resumir el patrón general. |

**Bins elegidos:** 20

**Justificación con conteos:** con los mismos límites de USD 320 a USD 3.781, los 20 bins conservan la separación de los grupos y muestran sus concentraciones sin el exceso de detalle de 40 bins. Se cuentan 120 observaciones en total.

La media general está en USD 1.868,3 y la mediana en USD 1.731,5. La media queda USD 136,8 por encima porque las ventas altas, sobre todo las de fin de semana, y el máximo de USD 3.781 empujan el promedio hacia arriba.

## 5. Histograma por tipo de día

![Histogramas de ventas por tipo de día](figuras/hist_por_tipo_dia.png)

Al separar los grupos, observo que las ventas laborables se concentran alrededor de USD 1.573,5 y tienen menor dispersión. Las ventas de fin de semana se concentran alrededor de USD 2.470,5 y son más dispersas. Interpreto la bimodalidad del histograma general como resultado de mezclar esos dos grupos, no como dos modos propios de cada tipo de día. El mínimo de USD 320 es una excepción extrema dentro del grupo de fin de semana.

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| 2026-11-15 | Domingo | El Batán | Fin de semana | 320 | Hipótesis: cierre parcial, interrupción operativa o error de registro; verifico ventas y clientes (8) porque el valor está muy por debajo de los otros fines de semana. |
| 2026-11-21 | Sábado | Samborondón | Fin de semana | 3.781 | Hipótesis: promoción, evento local o mayor afluencia; contrasto con los 103 clientes registrados y con la actividad comercial de ese día. |
| 2026-11-06 | Viernes | Cumbayá | Laborable | 2.534 | Es el máximo laborable y se aparta del grupo habitual; hipótesis: promoción o demanda excepcional, que comprobaría con transacciones y calendario comercial. |

Verifiqué que las fechas y los días de semana corresponden al período del 24/10 al 22/11/2026. Un valor puede parecer menos excepcional en el conjunto porque los fines de semana ya tienen ventas mayores; al compararlo solo con su tipo de día, se aprecia mejor si se aparta del patrón de ese grupo. Tomo las explicaciones como hipótesis y comprobaría los registros operativos antes de atribuir causas.

## 7. Interpretación para gerencia

Concluyo que el piloto muestra ventas laborables centradas cerca de USD 1.573,5 y ventas de fin de semana cerca de USD 2.470,5, con dispersión mayor en fin de semana. Identifico como días que requieren revisión el mínimo de USD 320 (15/11), el máximo de USD 3.781 (21/11) y el máximo laborable de USD 2.534 (06/11). Antes de escalar, contrastaría esos casos con cierres, promociones, eventos y registros de clientes. Para proyectar resultados, mantendría separados los dos tipos de día y reuniría más períodos comparables.

## Checklist antes de entregar

- [x] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [x] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [x] Los puntos muestran **una observación por día**, no promedios.
- [x] El jitter es pequeño y no inventa categorías.
- [x] Los tres histogramas usan los mismos límites.
- [x] Los bins elegidos están justificados con los conteos.
- [x] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [x] Hay tres días atípicos con fecha y explicación plausible.
- [x] Cada gráfico tiene interpretación con cifras.
- [x] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.
