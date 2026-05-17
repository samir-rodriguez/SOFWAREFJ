from modelos.entidad import Entidad

class Cliente(Entidad):

    def __init__(self, id, nombre, correo):

        super().__init__(id)

        if not nombre.strip():
            raise ValueError("Nombre vacío")

        if "@" not in correo:
            raise ValueError("Correo inválido")

        self.__nombre = nombre
        self.__correo = correo

    def mostrar_info(self):

        return f"""
ID: {self._id}
Nombre: {self.__nombre}
Correo: {self.__correo}
"""