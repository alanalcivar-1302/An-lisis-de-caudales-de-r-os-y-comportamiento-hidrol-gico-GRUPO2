from datos import leer_datos, dividir_datos
from analisis import matriz_diseno
from metodos import (ecuaciones_normales, eliminacion_gauss, gauss_jordan,
                     gauss_seidel, biseccion, newton_raphson, secante)


def residuo_maximo(matriz, vector, solucion):
    """
    Calcula el mayor residuo absoluto de un sistema lineal.

    Args:
        matriz (list): Matriz del sistema.
        vector (list): Terminos independientes.
        solucion (list): Solucion aproximada.

    Returns:
        float: Maximo de |b - Ax|.

    Example:
        >>> residuo_maximo([[2, 0], [0, 2]], [2, 4], [1, 2])
        0
    """
    residuos = []

    for fila, b in zip(matriz, vector):
        residuos.append(abs(b - sum(a * x for a, x in zip(fila, solucion))))

    return max(residuos)


def gauss_seidel_estandarizado(entrenamiento, columnas):
    """
    Estandariza las variables, aplica Gauss-Seidel y devuelve los
    coeficientes en la escala original.

    Args:
        entrenamiento (pd.DataFrame): Datos de entrenamiento.
        columnas (list): Variables independientes del modelo.

    Returns:
        tuple: Coeficientes [c0, ..., ck] y numero de iteraciones.

    Example:
        >>> coeficientes, k = gauss_seidel_estandarizado(entrenamiento, ['T_C'])
    """
    medias = entrenamiento[columnas].mean()
    desviaciones = entrenamiento[columnas].std()
    estandarizados = (entrenamiento[columnas] - medias) / desviaciones

    matriz, vector = ecuaciones_normales(matriz_diseno(estandarizados, columnas),
                                         entrenamiento['Q_m3s'].tolist())
    z, iteraciones = gauss_seidel(matriz, vector)

    coeficientes = [z[0]]
    for j, columna in enumerate(columnas, start=1):
        coeficientes.append(z[j] / desviaciones[columna])
        coeficientes[0] -= z[j] * medias[columna] / desviaciones[columna]

    return coeficientes, iteraciones


def comparar_sistemas(entrenamiento, columnas):
    """
    Resuelve las ecuaciones normales con los tres metodos y los compara.

    Args:
        entrenamiento (pd.DataFrame): Datos de entrenamiento.
        columnas (list): Variables independientes del modelo.

    Returns:
        list: Coeficientes obtenidos con eliminacion de Gauss.

    Example:
        >>> coeficientes = comparar_sistemas(entrenamiento, ['T_C'])
    """
    matriz, vector = ecuaciones_normales(matriz_diseno(entrenamiento, columnas),
                                         entrenamiento['Q_m3s'].tolist())

    gauss = eliminacion_gauss(matriz, vector)
    jordan = gauss_jordan(matriz, vector)
    directo, k_directo = gauss_seidel(matriz, vector)
    estandar, k_estandar = gauss_seidel_estandarizado(entrenamiento, columnas)

    resultados = [('Gauss', gauss, '-'),
                  ('Gauss-Jordan', jordan, '-'),
                  ('Gauss-Seidel sin estandarizar', directo, k_directo),
                  ('Gauss-Seidel estandarizado', estandar, k_estandar)]

    for nombre, solucion, iteraciones in resultados:
        print(nombre)
        print('  Coeficientes:', [round(float(c), 4) for c in solucion])
        print('  Iteraciones:', iteraciones)
        print('  Residuo maximo:', f'{residuo_maximo(matriz, vector, solucion):.4e}')

    return gauss


def precipitacion_critica(entrenamiento, coeficientes):
    """
    Busca la lluvia diaria uniforme r con la que el Modelo A alcanza el
    percentil 95 del caudal, usando tres metodos de raices.

    Args:
        entrenamiento (pd.DataFrame): Datos de entrenamiento.
        coeficientes (list): Coeficientes [c0, c1, c2, c3, c4] del Modelo A.

    Returns:
        None: Imprime las raices, iteraciones y residuos.

    Example:
        >>> precipitacion_critica(entrenamiento, coeficientes)
    """
    c0, c1, c2, c3, c4 = coeficientes
    umbral = entrenamiento['Q_m3s'].quantile(0.95)
    temperatura = entrenamiento['T_C'].median()
    pendiente = 3 * c1 + 7 * c2 + 30 * c3

    def g(r):
        return c0 + pendiente * r + c4 * temperatura - umbral

    def derivada(r):
        return pendiente

    # Intervalo: desde no llover hasta el mayor P30 observado
    r_max = entrenamiento['P30_mm'].max() / 30

    print('Umbral Qc:', round(float(umbral), 4), 'm3/s')
    print('Temperatura mediana:', round(float(temperatura), 4), 'C')
    print('Intervalo: [0,', round(float(r_max), 4), ']')

    resultados = [('Biseccion', biseccion(g, 0, r_max)),
                  ('Newton-Raphson', newton_raphson(g, derivada, 0)),
                  ('Secante', secante(g, 0, r_max))]

    for nombre, (raiz, pasos) in resultados:
        print(nombre)
        print('  r* =', round(float(raiz), 4), 'mm/dia')
        print('  P critica =', round(float(30 * raiz), 4), 'mm en 30 dias')
        print('  Iteraciones:', len(pasos))
        print('  Residuo |g(r*)|:', f'{abs(g(raiz)):.4e}')


if __name__ == '__main__':
    datos = leer_datos('datos/datos_caudal_2004_2023.csv')
    entrenamiento, prueba = dividir_datos(datos)

    modelo_a = ['P3_mm', 'P7_mm', 'P30_mm', 'T_C']
    modelo_b = modelo_a + ['Q_prev']

    print('=== Modelo A ===')
    coeficientes_a = comparar_sistemas(entrenamiento, modelo_a)

    print('\n=== Modelo B ===')
    comparar_sistemas(entrenamiento, modelo_b)

    print('\n=== Precipitacion critica ===')
    precipitacion_critica(entrenamiento, coeficientes_a)
