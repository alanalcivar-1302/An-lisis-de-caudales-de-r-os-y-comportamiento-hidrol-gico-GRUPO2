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

