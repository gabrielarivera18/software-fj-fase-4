from .entidad import Entidad


class Reserva(Entidad):
    """
    Representa una reserva realizada por un cliente.
    """

    ESTADOS_VALIDOS = [
        "Pendiente",
        "Confirmada",
        "Cancelada"
    ]

    def __init__(
        self,
        identificador,
        cliente,
        servicio,
        duracion
    ):
        super().__init__(identificador)

        if duracion <= 0:
            raise ValueError(
                "La duración de la reserva debe ser mayor que cero."
            )

        self._cliente = cliente
        self._servicio = servicio
        self._duracion = duracion
        self._estado = "Pendiente"

    @property
    def cliente(self):
        return self._cliente

    @property
    def servicio(self):
        return self._servicio

    @property
    def duracion(self):
        return self._duracion

    @property
    def estado(self):
        return self._estado

    def confirmar(self):
        if self._estado == "Cancelada":
            raise ValueError(
                "No se puede confirmar una reserva cancelada."
            )

        self._estado = "Confirmada"

    def cancelar(self):
        if self._estado == "Cancelada":
            raise ValueError(
                "La reserva ya se encuentra cancelada."
            )

        self._estado = "Cancelada"

    def calcular_costo(
        self,
        descuento=0,
        impuesto=0
    ):
        return self.servicio.calcular_costo(
            self.duracion,
            descuento,
            impuesto
        )

    def obtener_resumen(self):
        return (
            f"Reserva: {self.identificador} | "
            f"Cliente: {self.cliente.nombre} | "
            f"Servicio: {self.servicio.nombre} | "
            f"Duración: {self.duracion} horas | "
            f"Estado: {self.estado}"
        )

    def __str__(self):
        return self.obtener_resumen()