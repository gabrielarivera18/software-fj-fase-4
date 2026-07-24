from .servicio import Servicio


class ReservaSala(Servicio):
    """
    Servicio de reserva de una sala de trabajo.
    """

    def __init__(self, codigo, nombre, precio_base, capacidad):
        super().__init__(codigo, nombre, precio_base)

        if capacidad <= 0:
            raise ValueError("La capacidad debe ser mayor que cero.")

        self._capacidad = capacidad

    @property
    def capacidad(self):
        return self._capacidad

    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        if duracion <= 0:
            raise ValueError("La duración debe ser mayor que cero.")

        if descuento < 0 or descuento > 100:
            raise ValueError(
                "El descuento debe estar entre 0 y 100."
            )

        if impuesto < 0 or impuesto > 100:
            raise ValueError(
                "El impuesto debe estar entre 0 y 100."
            )

        subtotal = self.precio_base * duracion
        valor_descuento = subtotal * (descuento / 100)
        subtotal_descuento = subtotal - valor_descuento
        valor_impuesto = subtotal_descuento * (impuesto / 100)

        return subtotal_descuento + valor_impuesto

    def obtener_descripcion(self):
        return (
            f"{self.nombre} | "
            f"Capacidad: {self.capacidad} personas | "
            f"Precio por hora: ${self.precio_base:,.2f}"
        )