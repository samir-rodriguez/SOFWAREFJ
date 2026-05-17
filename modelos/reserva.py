class Reserva:

    def __init__(
        self,
        cliente,
        servicio,
        estado="Pendiente"
    ):

        self.cliente = cliente
        self.servicio = servicio
        self.estado = estado

    def confirmar(self):

        self.estado = "Confirmada"

    def cancelar(self):

        self.estado = "Cancelada"

    def mostrar_reserva(self):

        return f"""
Estado: {self.estado}

Servicio reservado:
{self.servicio.descripcion()}
"""