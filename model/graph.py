# model/graph.py
from collections import defaultdict, deque
from typing import List, Dict, Tuple, Set, Optional
from model.vertex import Vertex

class Graph:
    def __init__(self):
        # adj: id -> list de ids a los que sigue (aristas dirigidas: A -> B significa A sigue a B)
        self.adj: Dict[str, List[str]] = defaultdict(list)
        # vertices: id -> Vertex
        self.vertices: Dict[str, Vertex] = {}

    # -----------------------
    # CRUD Vértices
    # -----------------------
    def add_vertex(self, v: Vertex) -> bool:
        """Añade un vértice. Devuelve True si se añadió, False si ya existía."""
        vid = str(v.id)
        if vid in self.vertices:
            return False
        self.vertices[vid] = v
        # asegurar la entrada en la lista de adyacencia
        if vid not in self.adj:
            self.adj[vid] = []
        return True

    def remove_vertex(self, vid: str) -> bool:
        """Elimina un vértice y todas sus aristas entrantes/salientes."""
        vid = str(vid)
        if vid not in self.vertices:
            return False
        # eliminar aristas entrantes
        for u in list(self.adj.keys()):
            if vid in self.adj[u]:
                self.adj[u] = [x for x in self.adj[u] if x != vid]
        # eliminar aristas salientes y el vértice
        if vid in self.adj:
            del self.adj[vid]
        del self.vertices[vid]
        return True

    def update_vertex(self, vid: str, nombre: Optional[str] = None, rol: Optional[str] = None) -> bool:
        """Actualiza nombre y/o rol; devuelve True si se actualizó."""
        vid = str(vid)
        if vid not in self.vertices:
            return False
        if nombre is not None:
            self.vertices[vid].nombre = nombre
        if rol is not None:
            self.vertices[vid].rol = rol
        return True

    # -----------------------
    # CRUD Aristas (relaciones)
    # -----------------------
    def add_edge(self, src: str, dst: str) -> bool:
        """Añade arista dirigida src -> dst. Evita duplicados y vértices inexistentes."""
        src = str(src); dst = str(dst)
        if src not in self.vertices or dst not in self.vertices:
            return False
        if dst in self.adj[src]:
            return False
        self.adj[src].append(dst)
        return True

    def remove_edge(self, src: str, dst: str) -> bool:
        src = str(src); dst = str(dst)
        if src not in self.adj:
            return False
        if dst not in self.adj[src]:
            return False
        self.adj[src] = [x for x in self.adj[src] if x != dst]
        return True

    # -----------------------
    # Métricas
    # -----------------------
    def out_degree(self, vid: str) -> int:
        vid = str(vid)
        return len(self.adj.get(vid, []))

    def in_degree(self, vid: str) -> int:
        vid = str(vid)
        count = 0
        for u, vecinos in self.adj.items():
            if vid in vecinos:
                count += 1
        return count

    def vertices_count(self) -> int:
        return len(self.vertices)

    def edges_count(self) -> int:
        total = sum(len(neis) for neis in self.adj.values())
        return total

    # -----------------------
    # BFS
    # -----------------------
    def bfs(self, start: str) -> Tuple[List[str], int]:
        """BFS desde 'start'. Devuelve orden de visita y cantidad alcanzada (incluye start)."""
        start = str(start)
        if start not in self.vertices:
            return [], 0
        visited: Set[str] = set()
        q = deque()
        q.append(start)
        visited.add(start)
        order: List[str] = []
        while q:
            u = q.popleft()
            order.append(u)
            for v in self.adj.get(u, []):
                if v not in visited:
                    visited.add(v)
                    q.append(v)
        return order, len(visited)

    # -----------------------
    # DFS completo (recorrido de todos los componentes dirigidos)
    # -----------------------
    def dfs_full(self) -> Tuple[List[str], List[Tuple[str, str, str]]]:
        """
        Ejecuta DFS sobre todos los vértices (por si hay componentes desconectados).
        Devuelve (orden_de_descubrimiento, lista_de_ciclos_detectados).
        Los ciclos devueltos como tuplas (inicio_del_ciclo, medio, vuelta) o representaciones simples.
        """
        WHITE, GRAY, BLACK = 0, 1, 2
        color: Dict[str, int] = {vid: WHITE for vid in self.vertices}
        discovery_order: List[str] = []
        cycles: List[Tuple[str, str, str]] = []
        parent: Dict[str, Optional[str]] = {vid: None for vid in self.vertices}

        def dfs_visit(u: str):
            color[u] = GRAY
            discovery_order.append(u)
            for v in self.adj.get(u, []):
                if color[v] == WHITE:
                    parent[v] = u
                    dfs_visit(v)
                elif color[v] == GRAY:
                    # ciclo detectado: reconstruir un ciclo simple u -> ... -> v -> u
                    # Para simplicidad devolver (v, ..., u) como (start, mid, end) aproximado
                    cycles.append((v, u, v))
            color[u] = BLACK

        for vid in list(self.vertices.keys()):
            if color[vid] == WHITE:
                dfs_visit(vid)

        # eliminar duplicados simples en ciclos
        unique_cycles = []
        seen = set()
        for c in cycles:
            key = tuple(c)
            if key not in seen:
                seen.add(key)
                unique_cycles.append(c)

        return discovery_order, unique_cycles

    # -----------------------
    # Alcanzabilidad
    # -----------------------
    def reachable(self, a: str, b: str) -> bool:
        """Devuelve True si b es alcanzable desde a (BFS)."""
        order, cnt = self.bfs(a)
        return str(b) in order

    # -----------------------
    # Consultas útiles
    # -----------------------
    def usuarios_sin_seguidores(self) -> List[str]:
        """Usuarios con in-degree 0 (nadie los sigue)."""
        res = []
        for vid in self.vertices:
            if self.in_degree(vid) == 0:
                res.append(vid)
        return res

    def usuarios_mas_influyentes(self) -> List[Tuple[str, int]]:
        """Usuarios con mayor in-degree (pueden ser varios si empate)."""
        max_in = -1
        arr: List[Tuple[str, int]] = []
        for vid in self.vertices:
            indeg = self.in_degree(vid)
            if indeg > max_in:
                max_in = indeg
                arr = [(vid, indeg)]
            elif indeg == max_in:
                arr.append((vid, indeg))
        return arr

    def usuarios_mas_activos(self) -> List[Tuple[str, int]]:
        """Usuarios con mayor out-degree (siguen a más gente)."""
        max_out = -1
        arr: List[Tuple[str, int]] = []
        for vid in self.vertices:
            outd = self.out_degree(vid)
            if outd > max_out:
                max_out = outd
                arr = [(vid, outd)]
            elif outd == max_out:
                arr.append((vid, outd))
        return arr

    # -----------------------
    # Helpers (texto)
    # -----------------------
    def vertex_label(self, vid: str) -> str:
        v = self.vertices.get(str(vid))
        if v:
            return f"{v.id} ({v.nombre}, {v.rol})"
        return str(vid)
