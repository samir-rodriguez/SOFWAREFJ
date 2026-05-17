from servicios.servicio import Servicio


class AsesoriaEspecializada(Servicio):

    def __init__(
        self,
        nombre,
        precio_base,
        horas
    ):

        super().__init__(
            nombre,
            precio_base
        )

        if horas <= 0:
            raise ValueError(
                "Las horas deben ser mayores a 0"
            )

        self.horas = horas

    def calcular_costo(self):

        return (
            self._precio_base *
            self.horas
        )

    def descripcion(self):

        return f"""
Servicio: {self._nombre}
Horas de asesoría: {self.horas}
Costo: {self.calcular_costo()}
"""