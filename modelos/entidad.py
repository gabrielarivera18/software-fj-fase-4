from abc import ABC, abstractmethod


class Entidad(ABC):
    """
    Clase abstracta base para las entidades principales del sistema.
    """

    def __init__(self, identificador):
        self._identificador = identificador

    @property
    def identificador(self):
        return self._identificador

    @abstractmethod
    def obtener_resumen(self):
        """
        Método abstracto que debe ser implementado
        por las clases que hereden de Entidad.
        """
        pass