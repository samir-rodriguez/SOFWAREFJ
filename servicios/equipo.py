from servicios.servicio import Servicio

class AlquilerEquipo(Servicio):

    def __init__(
        self,
        nombre,
        precio_base,
        dias
    ):

        super().__init__(
            nombre,
            precio_base
        )

        if dias <= 0:
            raise ValueError(
                "Los días deben ser mayores a 0"
            )

        self.dias = dias

    def calcular_costo(self):

        return (
            self._precio_base *
            self.dias
        )

    def descripcion(self):

        return f"""
Servicio: {self._nombre}
Días: {self.dias}
Costo: {self.calcular_costo()}
"""