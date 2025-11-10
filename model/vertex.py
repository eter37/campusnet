# model/vertex.py
# model/vertex.py
# Clase simple que representa a un usuario (vértice)

class Vertex:
    def __init__(self, id, nombre: str, rol: str):
        self.id = id
        self.nombre = nombre
        self.rol = rol  # 'estudiante', 'profesor' o 'egresado'

    def __repr__(self):
        return f"Vertex(id={self.id}, nombre='{self.nombre}', rol='{self.rol}')"
