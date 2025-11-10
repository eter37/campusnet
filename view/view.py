# view/view.py

from typing import List, Tuple, Dict
from model.graph import Graph

def imprimir_lista_adyacencia(graph: Graph) -> None:
    print("\n--- Lista de adyacencia ---")
    for vid in sorted(graph.adj.keys(), key=str):
        vecinos = graph.adj.get(vid, [])
        label = graph.vertex_label(vid)
        vecinos_labels = [graph.vertex_label(v) for v in vecinos]
        print(f"{label} -> {vecinos_labels}")
    print(f"\nTotal vértices: {graph.vertices_count()}, Total aristas: {graph.edges_count()}")

def imprimir_bfs(start: str, order: List[str], alcanzados: int, graph: Graph) -> None:
    print(f"\nBFS desde {graph.vertex_label(start)}")
    print("Orden de visita:", [graph.vertex_label(v) for v in order])
    print("Cantidad alcanzada:", alcanzados)

def imprimir_dfs(discovery_order: List[str], ciclos: List[Tuple[str, str, str]], graph: Graph) -> None:
    print("\nDFS (recorrido completo)")
    print("Orden de descubrimiento:", [graph.vertex_label(v) for v in discovery_order])
    if ciclos:
        print("Ciclos detectados (representación simple):")
        for c in ciclos:
            # c como (v, u, v) aproximado
            print("  -> ".join([graph.vertex_label(x) for x in c]))
    else:
        print("No se detectaron ciclos dirigidos.")

def imprimir_consulta(titulo: str, items: List[Tuple[str, int]], graph: Graph) -> None:
    print(f"\n{titulo}")
    for vid, val in items:
        print(f"  {graph.vertex_label(vid)} -> {val}")

def imprimir_lista_simple(titulo: str, items: List[str], graph: Graph) -> None:
    print(f"\n{titulo}")
    if not items:
        print("  (ninguno)")
        return
    for vid in items:
        print(f"  {graph.vertex_label(vid)}")

def imprimir_mensaje(t: str) -> None:
    print("\n" + t)
