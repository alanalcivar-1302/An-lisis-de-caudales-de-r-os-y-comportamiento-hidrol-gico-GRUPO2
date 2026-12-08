from datos import leer_datos
from metodos import (lagrange, ajuste_polinomial, evaluar_polinomio, error_absoluto, error_relativo, error_porcentual, rmse, coeficiente_determinacion)

def simular_faltantes(caudal, porcentaje=0.05):
    """
    Oculta un porcentaje de los caudales sin modificar la serie original.

    Args:
        caudal (pd.Series): Caudales diarios ordenados por fecha.
        porcentaje (float): Proporcion de datos que se ocultaran.

    Returns:
        tuple: Serie con datos faltantes y valores reales ocultados.

    Example:
        >>> incompletos, reales = simular_faltantes(datos['Q_m3s'])
        >>> len(reales)
        365
    """
    cantidad = round(len(caudal) * porcentaje)
    reales = caudal.iloc[1:-1].sample(n=cantidad, random_state=42)
    reales = reales.sort_index()

    incompletos = caudal.copy()
    incompletos.loc[reales.index] = float('nan')

    return incompletos, reales


def reconstruir_lagrange(incompletos):
    """
    Reconstruye los caudales faltantes con tres nodos cercanos.

    Args:
        incompletos (pd.Series): Caudales con valores faltantes,
            ordenados por dia y con los extremos disponibles.

    Returns:
        list: Caudales aproximados en orden cronologico.

    Example:
        >>> aproximados = reconstruir_lagrange(incompletos)
        >>> len(aproximados)
        365
    """
    disponibles = incompletos.dropna()
    faltantes = incompletos[incompletos.isna()].index
    aproximados = []

    for dia in faltantes:
        izquierda = disponibles.loc[:dia].tail(2).index.tolist()
        derecha = disponibles.loc[dia:].head(2).index.tolist()

        nodos = [izquierda[-1], derecha[0]]
        candidatos = izquierda[:-1] + derecha[1:]
        tercero = min(candidatos, key=lambda nodo: abs(nodo - dia))
        nodos.append(tercero)

        valores = disponibles.loc[nodos].tolist()
        aproximados.append(lagrange(nodos, valores, dia))

    return aproximados

def reconstruir_minimos_cuadrados(incompletos, grado=2, vecinos=6):
    """
    Reconstruye los caudales faltantes con un ajuste polinomico local.

    Args:
        incompletos (pd.Series): Caudales con valores faltantes,
            ordenados por dia y con los extremos disponibles.
        grado (int): Grado del polinomio local, menor que el numero de nodos.
        vecinos (int): Maximo de registros disponibles a cada lado del dia faltante.

    Returns:
        list: Caudales aproximados en orden cronologico.

    Example:
        >>> aproximados = reconstruir_minimos_cuadrados(incompletos)
        >>> len(aproximados)
        365
    """
    disponibles = incompletos.dropna()
    faltantes = incompletos[incompletos.isna()].index
    aproximados = []

    for dia in faltantes:
        izquierda = disponibles.loc[:dia].tail(vecinos).index.tolist()
        derecha = disponibles.loc[dia:].head(vecinos).index.tolist()

        nodos = izquierda + derecha
        x = [nodo - dia for nodo in nodos]
        y = disponibles.loc[nodos].tolist()

        coeficientes = ajuste_polinomial(x, y, grado)
        aproximados.append(evaluar_polinomio(coeficientes, 0))

    return aproximados

def evaluar_reconstruccion(reales, aproximados):
    """
    Muestra las metricas de error de los caudales reconstruidos.

    Args:
        reales (list): Caudales originales ocultados, positivos y no constantes.
        aproximados (list): Caudales reconstruidos en el mismo orden.

    Returns:
        None: Imprime las metricas de error.

    Example:
        >>> evaluar_reconstruccion(reales.tolist(), aproximados)
    """
    absolutos = []
    relativos = []
    porcentuales = []

    for real, aproximado in zip(reales, aproximados):
        absolutos.append(error_absoluto(real, aproximado))
        relativos.append(error_relativo(real, aproximado))
        porcentuales.append(error_porcentual(real, aproximado))

    n = len(reales)
    print('Error absoluto medio:', round(sum(absolutos) / n, 4))
    print('Error relativo medio:', round(sum(relativos) / n, 4))
    print('Error porcentual medio:', round(sum(porcentuales) / n, 4), '%')
    print('RMSE:', round(rmse(reales, aproximados), 4))
    print('R2:', round(coeficiente_determinacion(reales, aproximados), 4))


if __name__ == '__main__':
    datos = leer_datos('datos/datos_caudal_2004_2023.csv')
    incompletos, reales = simular_faltantes(datos['Q_m3s'])

    print('Registros originales:', len(datos))
    print('Registros ocultados:', len(reales))
    print('Registros disponibles:', incompletos.count())
    print('Valores faltantes simulados:', incompletos.isna().sum())
    print('Valores faltantes originales:', datos['Q_m3s'].isna().sum())

    aproximados = reconstruir_lagrange(incompletos)

    print('\nReconstruccion mediante Lagrange:')
    print('Registros reconstruidos:', len(aproximados))
    evaluar_reconstruccion(reales.tolist(), aproximados)
    
    aproximados_minimos = reconstruir_minimos_cuadrados(incompletos)

    print('\nReconstruccion mediante minimos cuadrados (polinomio local de grado 2):')
    print('Registros reconstruidos:', len(aproximados_minimos))
    evaluar_reconstruccion(reales.tolist(), aproximados_minimos)
