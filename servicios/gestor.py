import logging

from modelos.cliente import Cliente
from modelos.reserva import Reserva

from excepciones.excepciones_personalizadas import (
    ClienteNoEncontradoError,
    ServicioNoEncontradoError,
    ReservaNoEncontradaError,
    ReservaInvalidaError,
    DatosInvalidosError
)


class GestorSistema:
    """
    Clase encargada de gestionar clientes, servicios y reservas.
    """

    def __init__(self):
        self._clientes = []
        self._servicios = []
        self._reservas = []

        logging.info("Sistema iniciado correctamente.")

    # -------------------------------------------------
    # CLIENTES
    # -------------------------------------------------

    def registrar_cliente(
        self,
        identificador,
        nombre,
        correo,
        telefono
    ):
        try:
            cliente = Cliente(
                identificador,
                nombre,
                correo,
                telefono
            )

            if any(
                c.identificador == identificador
                for c in self._clientes
            ):
                raise DatosInvalidosError(
                    "Ya existe un cliente con ese identificador."
                )

            self._clientes.append(cliente)

            logging.info(
                f"Cliente registrado: {identificador}"
            )

            return cliente

        except ValueError as error:
            logging.error(
                f"Error al registrar cliente: {error}"
            )

            raise DatosInvalidosError(
                "No fue posible registrar el cliente."
            ) from error

    def buscar_cliente(self, identificador):
        for cliente in self._clientes:
            if cliente.identificador == identificador:
                return cliente

        raise ClienteNoEncontradoError(
            f"No se encontró el cliente {identificador}."
        )

    # -------------------------------------------------
    # SERVICIOS
    # -------------------------------------------------

    def registrar_servicio(self, servicio):
        if any(
            s.codigo == servicio.codigo
            for s in self._servicios
        ):
            raise DatosInvalidosError(
                "Ya existe un servicio con ese código."
            )

        self._servicios.append(servicio)

        logging.info(
            f"Servicio registrado: {servicio.codigo}"
        )

    def buscar_servicio(self, codigo):
        for servicio in self._servicios:
            if servicio.codigo == codigo:
                return servicio

        raise ServicioNoEncontradoError(
            f"No se encontró el servicio {codigo}."
        )

    # -------------------------------------------------
    # RESERVAS
    # -------------------------------------------------

    def crear_reserva(
        self,
        identificador_reserva,
        identificador_cliente,
        codigo_servicio,
        duracion
    ):
        try:
            cliente = self.buscar_cliente(
                identificador_cliente
            )

            servicio = self.buscar_servicio(
                codigo_servicio
            )

            if any(
                r.identificador == identificador_reserva
                for r in self._reservas
            ):
                raise ReservaInvalidaError(
                    "Ya existe una reserva con ese identificador."
                )

            reserva = Reserva(
                identificador_reserva,
                cliente,
                servicio,
                duracion
            )

            self._reservas.append(reserva)

            logging.info(
                f"Reserva creada: {identificador_reserva}"
            )

            return reserva

        except (
            ClienteNoEncontradoError,
            ServicioNoEncontradoError
        ) as error:

            logging.error(
                f"Error al crear reserva: {error}"
            )

            raise ReservaInvalidaError(
                "No fue posible crear la reserva debido "
                "a que el cliente o servicio no existe."
            ) from error

    def buscar_reserva(self, identificador):
        for reserva in self._reservas:
            if reserva.identificador == identificador:
                return reserva

        raise ReservaNoEncontradaError(
            f"No se encontró la reserva {identificador}."
        )

    def confirmar_reserva(self, identificador):
        reserva = self.buscar_reserva(
            identificador
        )

        reserva.confirmar()

        logging.info(
            f"Reserva confirmada: {identificador}"
        )

    def cancelar_reserva(self, identificador):
        reserva = self.buscar_reserva(
            identificador
        )

        reserva.cancelar()

        logging.info(
            f"Reserva cancelada: {identificador}"
        )

    # -------------------------------------------------
    # CONSULTAS
    # -------------------------------------------------

    def obtener_clientes(self):
        return self._clientes.copy()

    def obtener_servicios(self):
        return self._servicios.copy()

    def obtener_reservas(self):
        return self._reservas.copy()

    # -------------------------------------------------
    # CÁLCULO DE COSTOS
    # -------------------------------------------------

    def calcular_costo_reserva(
        self,
        identificador_reserva,
        descuento=0,
        impuesto=0
    ):
        reserva = self.buscar_reserva(
            identificador_reserva
        )

        return reserva.calcular_costo(
            descuento,
            impuesto
        )