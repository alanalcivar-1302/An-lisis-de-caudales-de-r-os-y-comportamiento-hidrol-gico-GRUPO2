from datos import leer_datos, dividir_datos


def estadisticas(datos):
    """
    Calcula las estadisticas descriptivas de las variables seleccionadas.

    Args:
        datos (pd.DataFrame): Dataset completo.

    Returns:
        pd.DataFrame: Media, desviacion estandar, minimo, mediana y maximo.

    Example:
        >>> tabla = estadisticas(datos)
    """
    columnas = ['Q_m3s', 'Q_prev', 'P_mm', 'P3_mm', 'P7_mm', 'P30_mm', 'T_C']
    return datos[columnas].describe().loc[['mean', 'std', 'min', '50%', 'max']].T


def correlaciones(entrenamiento):
    """
    Calcula la correlacion de Pearson con el caudal diario.

    Args:
        entrenamiento (pd.DataFrame): Datos de entrenamiento.

    Returns:
        pd.Series: Correlaciones de las variables con Q_m3s.

    Example:
        >>> valores = correlaciones(entrenamiento)
    """
    columnas = ['Q_m3s', 'Q_prev', 'P_mm', 'P3_mm', 'P7_mm', 'P30_mm', 'T_C']
    matriz = entrenamiento[columnas].corr()
    return matriz['Q_m3s'].drop('Q_m3s')


if __name__ == '__main__':
    datos = leer_datos('datos/datos_caudal_2004_2023.csv')
    entrenamiento, prueba = dividir_datos(datos)

    print('Estadisticas descriptivas:')
    print(estadisticas(datos).round(4))

    print('\nCorrelaciones del entrenamiento:')
    print(correlaciones(entrenamiento).round(4))

    umbral = entrenamiento['Q_m3s'].quantile(0.95)
    print('\nPercentil 95 del caudal:', round(umbral, 4), 'm3/s')
