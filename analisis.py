from datos import leer_datos, dividir_datos
from metodos import minimos_cuadrados, predecir
from main import evaluar_reconstruccion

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

def matriz_diseno(datos, columnas):
    """
    Construye la matriz de diseno con una primera columna de unos.

    Args:
        datos (pd.DataFrame): Dataset con las columnas indicadas.
        columnas (list): Nombres de las variables independientes.

    Returns:
        list: Filas [1, x1, ..., xk] en el orden de los datos.

    Example:
        >>> matriz = matriz_diseno(entrenamiento, ['P3_mm', 'T_C'])
        >>> len(matriz), len(matriz[0])
        (5479, 3)
    """
    filas = []

    for fila in datos[columnas].values.tolist():
        filas.append([1] + fila)

    return filas


def ajustar_modelo(entrenamiento, columnas):
    """
    Ajusta por minimos cuadrados un modelo lineal para el caudal diario.

    Args:
        entrenamiento (pd.DataFrame): Datos de entrenamiento.
        columnas (list): Variables independientes del modelo.

    Returns:
        list: Coeficientes [c0, c1, ..., ck], con c0 como termino independiente.

    Example:
        >>> coeficientes = ajustar_modelo(entrenamiento, ['P3_mm', 'P7_mm', 'P30_mm', 'T_C'])
        >>> len(coeficientes)
        5
    """
    a = matriz_diseno(entrenamiento, columnas)
    return minimos_cuadrados(a, entrenamiento['Q_m3s'].tolist())


def evaluar_modelo(datos, columnas, coeficientes):
    """
    Muestra las metricas de error de un modelo ajustado sobre un conjunto de datos.

    Args:
        datos (pd.DataFrame): Datos de prueba con caudales positivos y no constantes.
        columnas (list): Variables independientes del modelo.
        coeficientes (list): Coeficientes obtenidos con ajustar_modelo.

    Returns:
        None: Imprime las metricas de error.

    Example:
        >>> evaluar_modelo(prueba, columnas, coeficientes)
    """
    aproximados = predecir(matriz_diseno(datos, columnas), coeficientes)
    evaluar_reconstruccion(datos['Q_m3s'].tolist(), aproximados)

if __name__ == '__main__':
    datos = leer_datos('datos/datos_caudal_2004_2023.csv')
    entrenamiento, prueba = dividir_datos(datos)

    print('Estadisticas descriptivas:')
    print(estadisticas(datos).round(4))

    print('\nCorrelaciones del entrenamiento:')
    print(correlaciones(entrenamiento).round(4))

    umbral = entrenamiento['Q_m3s'].quantile(0.95)
    print('\nPercentil 95 del caudal:', round(umbral, 4), 'm3/s')

    modelo_a = ['P3_mm', 'P7_mm', 'P30_mm', 'T_C']
    modelo_b = modelo_a + ['Q_prev']

    coeficientes_a = ajustar_modelo(entrenamiento, modelo_a)
    coeficientes_b = ajustar_modelo(entrenamiento, modelo_b)

    print('\nModelo A (minimos cuadrados):')
    print('Coeficientes:', [round(c, 4) for c in coeficientes_a])
    evaluar_modelo(prueba, modelo_a, coeficientes_a)

    print('\nModelo B (minimos cuadrados):')
    print('Coeficientes:', [round(c, 4) for c in coeficientes_b])
    evaluar_modelo(prueba, modelo_b, coeficientes_b)

    print('\nReferencia de persistencia (Q_prev):')
    evaluar_reconstruccion(prueba['Q_m3s'].tolist(), prueba['Q_prev'].tolist())
