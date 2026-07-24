from abc import ABC, abstractmethod


class Servicio(ABC):
    """
    Clase abstracta que representa un servicio ofrecido por Software FJ.
    """

    def __init__(self, codigo, nombre, precio_base):
        self._codigo = codigo
        self._nombre = nombre
        self._precio_base = precio_base

    @property
    def codigo(self):
        return self._codigo

    @property
    def nombre(self):
        return self._nombre

    @property
    def precio_base(self):
        return self._precio_base

    @abstractmethod
    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        """
        Método abstracto para calcular el costo del servicio.
        """
        pass

    @abstractmethod
    def obtener_descripcion(self):
        """
        Método abstracto para obtener la descripción del servicio.
        """
        pass

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"