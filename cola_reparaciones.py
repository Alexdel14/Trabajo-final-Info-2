from __future__ import annotations


class NodoReparacion:
    """Nodo de la cola enlazada de reparaciones pendientes."""

    def __init__(self, identificador: str):
        self.identificador: str = identificador
        self.siguiente: NodoReparacion | None = None


class ColaReparaciones:
    """Cola FIFO implementada con nodos enlazados sin duplicados."""

    def __init__(self):
        self.frente: NodoReparacion | None = None
        self.final: NodoReparacion | None = None
        self.size: int = 0

    def vacia(self) -> bool:
        """Devuelve True si no hay nodos pendientes."""
        return self.size == 0

    def buscar(self, identificador: str) -> bool:
        """Recorre los nodos y comprueba si el identificador está en la cola."""
        actual = self.frente
        while actual is not None:
            if actual.identificador == identificador:
                return True
            actual = actual.siguiente
        return False

    def encolar(self, identificador: str) -> bool:
        """Añade un nodo al final y devuelve True; rechaza duplicados con False."""
        if self.buscar(identificador):
            return False

        nuevo = NodoReparacion(identificador)
        if self.final is None:
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

        self.size += 1
        return True

    def desencolar(self) -> str | None:
        """Extrae y devuelve el identificador del frente, o None si está vacía."""
        if self.frente is None:
            return None

        extraido = self.frente
        self.frente = extraido.siguiente
        extraido.siguiente = None
        self.size -= 1

        if self.frente is None:
            self.final = None

        return extraido.identificador
        

    def consultar_pendientes(self) -> list[str]:
        """Devuelve una lista nueva con los identificadores del frente al final."""
        pendientes: list[str] = []
        actual = self.frente
        while actual is not None:
            pendientes.append(actual.identificador)
            actual = actual.siguiente
        return pendientes