# Análisis de caudales de ríos y comportamiento hidrológico

**Métodos Numéricos — Grupo 2**

Integrantes: Gabriel Ponce, Alan Alcívar y Michael Escobar.

## Descripción

Proponemos estimar el caudal diario de la estación Chácara Cachoeira, Paraná, Brasil, a partir de la precipitación acumulada y la temperatura. Compararemos un modelo basado en variables meteorológicas con otro que incorpore el caudal del día anterior. También estudiaremos la reconstrucción de registros faltantes y la precipitación acumulada asociada a un umbral estadístico de crecida.

## Objetivo

Desarrollar y evaluar modelos de estimación del caudal mediante mínimos cuadrados y métodos de resolución de sistemas lineales, aplicar ajuste polinómico local e interpolación para reconstruir observaciones y utilizar métodos de búsqueda de raíces para determinar la precipitación asociada a un caudal de crecida.

## Dataset

Utilizamos datos de [CAMELS-BR v1.2](https://doi.org/10.5281/zenodo.15025488), correspondientes a la estación 64477600. El archivo de trabajo contiene 7305 registros diarios y 10 columnas del 1 de enero de 2004 al 31 de diciembre de 2023, sin valores nulos ni fechas duplicadas.

| Conjunto | Periodo | Registros |
| --- | --- | ---: |
| Entrenamiento | 2004–2018 | 5479 |
| Prueba | 2019–2023 | 1826 |

| Variable | Descripción | Uso |
| --- | --- | --- |
| `fecha` | Fecha de observación | Control temporal |
| `Q_m3s` | Caudal diario en m³/s | Variable dependiente |
| `Q_mm` | Caudal como lámina de agua en mm/día | No utilizada en el ajuste |
| `Q_prev` | Caudal del día anterior en m³/s | Modelo B |
| `P_mm` | Precipitación diaria en mm/día | Construcción de ventanas |
| `P3_mm` | Precipitación de los 3 días anteriores en mm | Modelos A y B |
| `P7_mm` | Precipitación de los 7 días anteriores en mm | Modelos A y B |
| `P30_mm` | Precipitación de los 30 días anteriores en mm | Modelos A y B |
| `T_C` | Temperatura media diaria en °C | Modelos A y B |
| `flag_calidad` | Indicador de calidad del caudal | Excluida del análisis y de los modelos; se conserva en el CSV |

Conservamos `flag_calidad` como metadato. No la utilizamos en las estadísticas descriptivas, correlaciones ni modelos, y no eliminamos observaciones por su código de calidad.

## Metodología propuesta

1. Evaluación mediante error absoluto, relativo, porcentual, RMSE y coeficiente de determinación.
2. Simulación de vacíos en el 5 % del caudal y reconstrucción mediante ajuste polinómico local por mínimos cuadrados e interpolación de Lagrange.
3. Ajuste por mínimos cuadrados y resolución de las ecuaciones normales mediante Gauss, Gauss-Jordan y Gauss-Seidel.
4. Determinación de la precipitación crítica mediante bisección, Newton-Raphson y secante, utilizando el percentil 95 del caudal de entrenamiento como referencia.

## Estado del proyecto

Disponemos del dataset procesado y del informe preliminar corregido. Comprobamos la continuidad diaria, la ausencia de valores faltantes y duplicados, la división cronológica y la construcción de las ventanas de precipitación y del caudal anterior en las fechas para las que existe historial en el CSV. Realizamos el análisis exploratorio y calculamos el percentil 95 del caudal de entrenamiento, que será el umbral estadístico de referencia.

El código `datos.py` permite leer, verificar y dividir cronológicamente el dataset. La comprobación de las ventanas iniciales requeriría los registros de diciembre de 2003. La interpretación de los códigos de calidad queda fuera del alcance del análisis. La ausencia de valores faltantes no implica que todos los registros tengan la misma calidad. Los métodos numéricos se desarrollarán y documentarán en los siguientes avances; este informe no incluye resultados de ajuste ni de búsqueda de raíces.

## Archivos

- [Informe preliminar](Informe.pdf)
- [Dataset procesado](datos/datos_caudal_2004_2023.csv)
- [Lectura y verificación de datos](datos.py)

## Fuente de datos

Chagas, V. B. P. et al., *CAMELS-BR: hydrometeorological time series and landscape attributes for 897 catchments in Brazil*, versión 1.2, Zenodo, 2025. DOI: [10.5281/zenodo.15025488](https://doi.org/10.5281/zenodo.15025488).
