def error_absoluto(real, aproximado):
    """
    Calcula el error absoluto.

    Args:
        real (float): Valor real.
        aproximado (float): Valor aproximado.

    Returns:
        float: Error absoluto.

    Example:
        >>> error_absoluto(50, 45)
        5
    """
    return abs(real - aproximado)


def error_relativo(real, aproximado):
    """
    Calcula el error relativo para un valor real distinto de cero.

    Args:
        real (float): Valor real.
        aproximado (float): Valor aproximado.

    Returns:
        float: Error relativo.

    Example:
        >>> error_relativo(50, 45)
        0.1
    """
    return error_absoluto(real, aproximado) / abs(real)


def error_porcentual(real, aproximado):
    """
    Calcula el error relativo porcentual.

    Args:
        real (float): Valor real distinto de cero.
        aproximado (float): Valor aproximado.

    Returns:
        float: Error porcentual.

    Example:
        >>> error_porcentual(50, 45)
        10.0
    """
    return error_relativo(real, aproximado) * 100


def rmse(reales, aproximados):
    """
    Calcula la raiz del error cuadratico medio.

    Args:
        reales (list): Valores reales, al menos uno.
        aproximados (list): Valores aproximados de igual longitud.

    Returns:
        float: Raiz del error cuadratico medio.

    Example:
        >>> round(rmse([10, 20, 30], [8, 22, 26]), 4)
        2.8284
    """
    n = len(reales)
    suma = 0

    for real, aproximado in zip(reales, aproximados):
        suma += (real - aproximado) ** 2

    return (suma / n) ** 0.5


def coeficiente_determinacion(reales, aproximados):
    """
    Calcula el coeficiente de determinacion R2.

    Args:
        reales (list): Valores reales no constantes.
        aproximados (list): Valores aproximados de igual longitud.

    Returns:
        float: Coeficiente de determinacion.

    Example:
        >>> coeficiente_determinacion([10, 20, 30], [8, 22, 26])
        0.88
    """
    media = sum(reales) / len(reales)
    suma_error = 0
    suma_total = 0

    for real, aproximado in zip(reales, aproximados):
        suma_error += (real - aproximado) ** 2
        suma_total += (real - media) ** 2

    return 1 - suma_error / suma_total


def lagrange(x, y, valor):
    """
    Evalua el polinomio de interpolacion de Lagrange.

    Args:
        x (list): Nodos distintos de interpolacion.
        y (list): Valores correspondientes a los nodos.
        valor (float): Punto donde se evalua el polinomio.

    Returns:
        float: Valor interpolado.

    Example:
        >>> lagrange([0, 1, 2], [1, 4, 9], 1.5)
        6.25
    """
    resultado = 0

    for i in range(len(x)):
        termino = y[i]
        for j in range(len(x)):
            if i != j:
                termino *= (valor - x[j]) / (x[i] - x[j])
        resultado += termino

    return resultado

def eliminacion_gauss(matriz, vector):
    """
    Resuelve un sistema lineal mediante eliminacion de Gauss con pivoteo parcial.

    Args:
        matriz (list): Matriz cuadrada no singular, como lista de filas.
        vector (list): Terminos independientes de igual longitud.

    Returns:
        list: Solucion del sistema.

    Example:
        >>> [round(valor, 4) for valor in eliminacion_gauss([[2, 1], [1, 3]], [3, 5])]
        [0.8, 1.4]
    """
    n = len(vector)
    a = []

    for i in range(n):
        a.append(list(matriz[i]) + [vector[i]])

    for k in range(n - 1):
        pivote = k
        for i in range(k + 1, n):
            if abs(a[i][k]) > abs(a[pivote][k]):
                pivote = i
        a[k], a[pivote] = a[pivote], a[k]

        for i in range(k + 1, n):
            factor = a[i][k] / a[k][k]
            for j in range(k, n + 1):
                a[i][j] -= factor * a[k][j]

    solucion = [0] * n

    for i in range(n - 1, -1, -1):
        suma = 0
        for j in range(i + 1, n):
            suma += a[i][j] * solucion[j]
        solucion[i] = (a[i][n] - suma) / a[i][i]

    return solucion


def ecuaciones_normales(a, y):
    """
    Construye las ecuaciones normales (A^T A) c = A^T y.

    Args:
        a (list): Matriz de diseno como lista de filas, con rango completo por columnas.
        y (list): Valores observados, uno por fila de la matriz.

    Returns:
        tuple: Matriz A^T A y vector A^T y.

    Example:
        >>> ecuaciones_normales([[1, 0], [1, 1], [1, 2]], [1, 3, 5])
        ([[3, 3], [3, 5]], [9, 13])
    """
    n = len(a)
    m = len(a[0])
    matriz = []
    vector = []

    for i in range(m):
        fila = []
        for j in range(m):
            suma = 0
            for k in range(n):
                suma += a[k][i] * a[k][j]
            fila.append(suma)
        matriz.append(fila)

        suma = 0
        for k in range(n):
            suma += a[k][i] * y[k]
        vector.append(suma)

    return matriz, vector


def minimos_cuadrados(a, y, resolver=eliminacion_gauss):
    """
    Calcula los coeficientes de minimos cuadrados resolviendo las ecuaciones normales.

    Args:
        a (list): Matriz de diseno como lista de filas, con rango completo por columnas.
        y (list): Valores observados, uno por fila de la matriz.
        resolver (function): Metodo que recibe (matriz, vector) y devuelve la solucion.

    Returns:
        list: Coeficientes que minimizan la suma de cuadrados de los residuos.

    Example:
        >>> [round(valor, 4) for valor in minimos_cuadrados([[1, 0], [1, 1], [1, 2]], [1, 3, 5])]
        [1.0, 2.0]
    """
    matriz, vector = ecuaciones_normales(a, y)
    return resolver(matriz, vector)


def ajuste_polinomial(x, y, grado):
    """
    Calcula el polinomio de minimos cuadrados de un grado dado.

    Args:
        x (list): Abscisas, con al menos grado + 1 valores distintos.
        y (list): Valores correspondientes a las abscisas.
        grado (int): Grado del polinomio, no negativo.

    Returns:
        list: Coeficientes [a0, a1, ..., agrado] en potencias crecientes.

    Example:
        >>> [round(valor, 4) for valor in ajuste_polinomial([0, 1, 2, 3], [1, 3, 7, 13], 2)]
        [1.0, 1.0, 1.0]
    """
    a = []

    for valor in x:
        fila = []
        for potencia in range(grado + 1):
            fila.append(valor ** potencia)
        a.append(fila)

    return minimos_cuadrados(a, y)


def evaluar_polinomio(coeficientes, valor):
    """
    Evalua un polinomio mediante el metodo de Horner.

    Args:
        coeficientes (list): Coeficientes [a0, a1, ..., an] en potencias crecientes.
        valor (float): Punto donde se evalua el polinomio.

    Returns:
        float: Valor del polinomio.

    Example:
        >>> evaluar_polinomio([1, 2, 3], 2)
        17
    """
    resultado = 0

    for i in range(len(coeficientes) - 1, -1, -1):
        resultado = resultado * valor + coeficientes[i]

    return resultado


def predecir(a, coeficientes):
    """
    Calcula los valores estimados de un modelo lineal, y = A c.

    Args:
        a (list): Matriz de diseno como lista de filas.
        coeficientes (list): Coeficientes del modelo, uno por columna.

    Returns:
        list: Valores estimados, uno por fila.

    Example:
        >>> predecir([[1, 2], [1, 3]], [5, 10])
        [25, 35]
    """
    estimados = []

    for fila in a:
        suma = 0
        for valor, coeficiente in zip(fila, coeficientes):
            suma += valor * coeficiente
        estimados.append(suma)

    return estimados
