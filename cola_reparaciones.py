class NodoReparacion:
    """Nodo de una cola de reparaciones."""

    def __init__(self, identificador: str):
        self.identificador = identificador
        self.siguiente = None


class ColaReparaciones:
    """Cola FIFO implementada exclusivamente mediante nodos enlazados."""

    def __init__(self):
        self.frente = None
        self.final = None
        self.size = 0

    def encolar(self, identificador: str) -> bool:
        """Añade el identificador al final si no está pendiente."""
        if self.buscar(identificador):
            return False

        nuevo = NodoReparacion(identificador)

        if self.vacia():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

        self.size += 1
        return True

    def desencolar(self) -> str | None:
        """Extrae y devuelve el identificador situado al frente."""
        if self.vacia():
            return None

        identificador = self.frente.identificador
        self.frente = self.frente.siguiente
        self.size -= 1

        if self.frente is None:
            self.final = None

        return identificador

    def vacia(self) -> bool:
        return self.frente is None

    def buscar(self, identificador: str) -> bool:
        actual = self.frente

        while actual is not None:
            if actual.identificador == identificador:
                return True
            actual = actual.siguiente

        return False

    def consultar_pendientes(self) -> list[str]:
        pendientes = []
        actual = self.frente

        while actual is not None:
            pendientes.append(actual.identificador)
            actual = actual.siguiente

        return pendientes
