from .entidad import Entidad


class Cliente(Entidad):
    """
    Representa a un cliente registrado en el sistema.
    """

    def __init__(self, identificador, nombre, correo, telefono):
        super().__init__(identificador)

        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del cliente no puede estar vacío.")

        if len(valor.strip()) < 3:
            raise ValueError(
                "El nombre debe tener al menos 3 caracteres."
            )

        self._nombre = valor.strip()

    @property
    def correo(self):
        return self._correo

    @correo.setter
    def correo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El correo no puede estar vacío.")

        if "@" not in valor or "." not in valor:
            raise ValueError("El correo electrónico no tiene un formato válido.")

        self._correo = valor.strip()

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El teléfono no puede estar vacío.")

        if not valor.strip().isdigit():
            raise ValueError("El teléfono solo debe contener números.")

        if len(valor.strip()) < 7:
            raise ValueError(
                "El teléfono debe tener al menos 7 dígitos."
            )

        self._telefono = valor.strip()

    def obtener_resumen(self):
        return (
            f"Cliente: {self.nombre} | "
            f"Correo: {self.correo} | "
            f"Teléfono: {self.telefono}"
        )

    def __str__(self):
        return self.obtener_resumen()