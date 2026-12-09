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


def gauss_jordan(matriz, vector):
    """
    Resuelve un sistema lineal mediante Gauss-Jordan con pivoteo parcial.

    Args:
        matriz (list): Matriz cuadrada no singular, como lista de filas.
        vector (list): Terminos independientes de igual longitud.

    Returns:
        list: Solucion del sistema.

    Example:
        >>> [round(valor, 4) for valor in gauss_jordan([[2, 1], [1, 3]], [3, 5])]
        [0.8, 1.4]
    """
    n = len(vector)
    a = []

    for i in range(n):
        a.append(list(matriz[i]) + [vector[i]])

    for k in range(n):
        pivote = k
        for i in range(k + 1, n):
            if abs(a[i][k]) > abs(a[pivote][k]):
                pivote = i
        a[k], a[pivote] = a[pivote], a[k]

        divisor = a[k][k]
        for j in range(n + 1):
            a[k][j] /= divisor

        for i in range(n):
            if i != k:
                factor = a[i][k]
                for j in range(n + 1):
                    a[i][j] -= factor * a[k][j]

    return [a[i][n] for i in range(n)]


def gauss_seidel(matriz, vector, tolerancia=1e-6, max_iteraciones=1000):
    """
    Resuelve un sistema lineal mediante el metodo iterativo de Gauss-Seidel.
    Se detiene cuando el mayor cambio entre dos iteraciones es menor
    que la tolerancia. La aproximacion inicial es el vector cero.

    Args:
        matriz (list): Matriz cuadrada con diagonal distinta de cero.
        vector (list): Terminos independientes de igual longitud.
        tolerancia (float): Criterio de parada.
        max_iteraciones (int): Limite de iteraciones.

    Returns:
        tuple: Solucion aproximada y numero de iteraciones.

    Raises:
        ValueError: Si no converge dentro del limite de iteraciones.

    Example:
        >>> x, k = gauss_seidel([[4, 1], [1, 3]], [1, 2])
        >>> [round(valor, 4) for valor in x]
        [0.0909, 0.6364]
    """
    n = len(vector)
    x = [0.0] * n

    for iteracion in range(1, max_iteraciones + 1):
        cambio = 0

        for i in range(n):
            suma = 0
            for j in range(n):
                if j != i:
                    suma += matriz[i][j] * x[j]

            nuevo = (vector[i] - suma) / matriz[i][i]
            cambio = max(cambio, abs(nuevo - x[i]))
            x[i] = nuevo

        if cambio < tolerancia:
            return x, iteracion

    raise ValueError('Gauss-Seidel no convergio')


def biseccion(f, a, b, tolerancia=1e-6, max_iteraciones=100):
    """
    Busca una raiz de f en [a, b] dividiendo el intervalo a la mitad.

    Args:
        f (function): Funcion continua.
        a (float): Extremo izquierdo.
        b (float): Extremo derecho, con f(a) y f(b) de signo contrario.
        tolerancia (float): Se detiene cuando la mitad del intervalo es menor.
        max_iteraciones (int): Limite de iteraciones.

    Returns:
        tuple: Raiz aproximada y lista con la aproximacion de cada iteracion.

    Raises:
        ValueError: Si no hay cambio de signo o no converge.

    Example:
        >>> raiz, pasos = biseccion(lambda x: x ** 2 - 2, 0, 2)
        >>> round(raiz, 4)
        1.4142
    """
    if f(a) * f(b) > 0:
        raise ValueError('No hay cambio de signo en el intervalo')

    pasos = []

    for _ in range(max_iteraciones):
        medio = (a + b) / 2
        pasos.append(medio)

        if f(medio) == 0 or (b - a) / 2 < tolerancia:
            return medio, pasos

        if f(a) * f(medio) < 0:
            b = medio
        else:
            a = medio

    raise ValueError('Biseccion no convergio')


def newton_raphson(f, derivada, x0, tolerancia=1e-6, max_iteraciones=100):
    """
    Busca una raiz de f mediante el metodo de Newton-Raphson.

    Args:
        f (function): Funcion.
        derivada (function): Derivada de f, distinta de cero en las iteraciones.
        x0 (float): Aproximacion inicial.
        tolerancia (float): Se detiene cuando el cambio es menor.
        max_iteraciones (int): Limite de iteraciones.

    Returns:
        tuple: Raiz aproximada y lista con la aproximacion de cada iteracion.

    Raises:
        ValueError: Si no converge.

    Example:
        >>> raiz, pasos = newton_raphson(lambda x: x ** 2 - 2, lambda x: 2 * x, 1)
        >>> round(raiz, 4)
        1.4142
    """
    pasos = []

    for _ in range(max_iteraciones):
        x1 = x0 - f(x0) / derivada(x0)
        pasos.append(x1)

        if abs(x1 - x0) < tolerancia:
            return x1, pasos

        x0 = x1

    raise ValueError('Newton-Raphson no convergio')


def secante(f, x0, x1, tolerancia=1e-6, max_iteraciones=100):
    """
    Busca una raiz de f mediante el metodo de la secante.

    Args:
        f (function): Funcion.
        x0 (float): Primera aproximacion.
        x1 (float): Segunda aproximacion, con f(x1) distinto de f(x0).
        tolerancia (float): Se detiene cuando el cambio es menor.
        max_iteraciones (int): Limite de iteraciones.

    Returns:
        tuple: Raiz aproximada y lista con la aproximacion de cada iteracion.

    Raises:
        ValueError: Si no converge.

    Example:
        >>> raiz, pasos = secante(lambda x: x ** 2 - 2, 1, 2)
        >>> round(raiz, 4)
        1.4142
    """
    pasos = []

    for _ in range(max_iteraciones):
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        pasos.append(x2)

        if abs(x2 - x1) < tolerancia:
            return x2, pasos

        x0, x1 = x1, x2

    raise ValueError('Secante no convergio')
