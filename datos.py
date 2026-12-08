import pandas as pd


def leer_datos(ruta):
    """
    Lee el archivo CSV y ordena los registros por fecha.
    Conserva todas las columnas, incluido el indicador flag_calidad.

    Args:
        ruta (str): Ruta del archivo CSV.

    Returns:
        pd.DataFrame: Datos ordenados cronológicamente.

    Example:
        >>> datos = leer_datos('datos/datos_caudal_2004_2023.csv')
        >>> datos.shape
        (7305, 10)
    """
    datos = pd.read_csv(ruta)
    datos['fecha'] = pd.to_datetime(datos['fecha'])
    return datos.sort_values('fecha').reset_index(drop=True)


def revisar_datos(datos):
    """
    Muestra el tamaño, periodo y posibles problemas del dataset.

    Args:
        datos (pd.DataFrame): Datos ordenados por fecha.

    Returns:
        None: Imprime los resultados de la revisión.

    Example:
        >>> revisar_datos(datos)
    """
    print('Filas y columnas:', datos.shape)
    print('Fecha inicial:', datos['fecha'].min().date())
    print('Fecha final:', datos['fecha'].max().date())
    print('Valores nulos:', datos.isna().sum().sum())
    print('Fechas duplicadas:', datos['fecha'].duplicated().sum())

    fechas = pd.date_range(datos['fecha'].min(), datos['fecha'].max())
    print('Días faltantes:', len(fechas.difference(datos['fecha'])))


def dividir_datos(datos):
    """
    Separa los datos en entrenamiento y prueba por fecha.

    Args:
        datos (pd.DataFrame): Dataset completo.

    Returns:
        tuple: DataFrames de entrenamiento y prueba.

    Example:
        >>> entrenamiento, prueba = dividir_datos(datos)
        >>> len(entrenamiento), len(prueba)
        (5479, 1826)
    """
    entrenamiento = datos[datos['fecha'] < '2019-01-01']
    prueba = datos[datos['fecha'] >= '2019-01-01']
    return entrenamiento, prueba


if __name__ == '__main__':
    datos = leer_datos('datos/datos_caudal_2004_2023.csv')
    revisar_datos(datos)
    entrenamiento, prueba = dividir_datos(datos)
    print('Registros de entrenamiento:', len(entrenamiento))
    print('Registros de prueba:', len(prueba))
