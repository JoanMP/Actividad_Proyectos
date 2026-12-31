import statistics

MIN_DATOS_REGRESION = 5


class RegresionLineal:
    def __init__(self, pares_km_precio, min_datos=MIN_DATOS_REGRESION):
        self.min_datos = min_datos
        self.pendiente = None
        self.ordenada = None
        self.listaChollos = []
        self.calcular(pares_km_precio)

    def calcular(self, pares_km_precio):
        self.pendiente = None
        self.ordenada = None

        if len(pares_km_precio) < self.min_datos:
            return None

        kms = [km for km, _ in pares_km_precio]
        precios = [precio for _, precio in pares_km_precio]

        try:
            resultado = statistics.linear_regression(kms, precios)
        except statistics.StatisticsError:
            return None

        self.pendiente = resultado.slope
        self.ordenada = resultado.intercept
        return self.pendiente, self.ordenada

    def estimar_precio(self, km):
        if self.pendiente is None:
            return None
        return self.pendiente * km + self.ordenada

    def detectar_chollos(self, anuncios, factor_chollo):
        self.listaChollos = []
        if self.pendiente is None:
            return None

        for fila in anuncios:
            km = fila["kilometros"]
            precio_real = fila["precio_actual"]
            if km is None or precio_real is None:
                continue

            precio_estimado = self.estimar_precio(km)
            if precio_estimado <= 0:
                continue

            descuento_pct = ((precio_estimado - precio_real) / precio_estimado) * 100

            if descuento_pct >= factor_chollo:
                self.listaChollos.append(fila)

        return self.listaChollos