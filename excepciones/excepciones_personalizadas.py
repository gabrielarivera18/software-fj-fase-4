class ErrorSistema(Exception):
    """
    Excepción base personalizada del sistema.
    """
    pass


class ClienteNoEncontradoError(ErrorSistema):
    """
    Se genera cuando no se encuentra un cliente.
    """
    pass


class ServicioNoEncontradoError(ErrorSistema):
    """
    Se genera cuando no se encuentra un servicio.
    """
    pass


class ReservaNoEncontradaError(ErrorSistema):
    """
    Se genera cuando no se encuentra una reserva.
    """
    pass


class ReservaInvalidaError(ErrorSistema):
    """
    Se genera cuando una reserva no puede realizarse.
    """
    pass


class DatosInvalidosError(ErrorSistema):
    """
    Se genera cuando los datos ingresados no son válidos.
    """
    pass