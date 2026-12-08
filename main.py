from datos import leer_datos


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


if __name__ == '__main__':
    datos = leer_datos('datos/datos_caudal_2004_2023.csv')
    incompletos, reales = simular_faltantes(datos['Q_m3s'])

    print('Registros originales:', len(datos))
    print('Registros ocultados:', len(reales))
    print('Registros disponibles:', incompletos.count())
    print('Valores faltantes simulados:', incompletos.isna().sum())
    print('Valores faltantes originales:', datos['Q_m3s'].isna().sum())
