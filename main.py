from modelos.cliente import Cliente
from modelos.reserva import Reserva

from servicios.sala import ReservaSala
from servicios.equipo import AlquilerEquipo
from servicios.asesoria import AsesoriaEspecializada

from utilidades.logger import registrar_log

clientes = []


try:

    cliente1 = Cliente(
        1,
        "Samir",
        "samir@gmail.com"
    )

    clientes.append(cliente1)

    print(cliente1.mostrar_info())

    registrar_log(
        "Cliente registrado correctamente"
    )

    sala1 = ReservaSala(
        "Sala de juntas",
        50000,
        3
    )

    print(sala1.descripcion())

    registrar_log(
        "Servicio de sala creado correctamente"
    )

    equipo1 = AlquilerEquipo(
        "VideoBeam",
        80000,
        2
    )

    print(equipo1.descripcion())

    registrar_log(
        "Equipo alquilado correctamente"
    )

    asesoria1 = AsesoriaEspecializada(
        "Asesoría Python",
        120000,
        2
    )

    print(asesoria1.descripcion())

    registrar_log(
        "Asesoría creada correctamente"
    )

    reserva1 = Reserva(
        cliente1,
        sala1
    )

    reserva1.confirmar()

    print(
        reserva1.mostrar_reserva()
    )

    registrar_log(
        "Reserva confirmada"
    )

except Exception as e:

    registrar_log(
        f"Error: {e}"
    )

    print(
        f"Error controlado: {e}"
    )


# OPERACIONES INVÁLIDAS

try:

    cliente_invalido = Cliente(
        2,
        "",
        "correo_malo"
    )

except Exception as e:

    registrar_log(
        f"Cliente inválido: {e}"
    )

    print(f"Error controlado: {e}")


try:

    sala_error = ReservaSala(
        "Sala pequeña",
        40000,
        -2
    )

except Exception as e:

    registrar_log(
        f"Error en sala: {e}"
    )

    print(f"Error controlado: {e}")


try:

    equipo_error = AlquilerEquipo(
        "Computador",
        60000,
        0
    )

except Exception as e:

    registrar_log(
        f"Error en equipo: {e}"
    )

    print(f"Error controlado: {e}")


try:

    asesoria_error = AsesoriaEspecializada(
        "Asesoría BD",
        100000,
        -1
    )

except Exception as e:

    registrar_log(
        f"Error en asesoría: {e}"
    )

    print(f"Error controlado: {e}")


print("Sistema funcionando correctamente")