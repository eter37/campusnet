# CampusNet - Grafo Dirigido (Python, MVC)

## Descripción
Proyecto para la asignatura Programación III: implementación de un grafo dirigido 

## Integrantes
- SANTIAGO RODRIGUEZ OSPINA


## Estructura del proyecto
campusnet/
├── model/
│ ├── vertex.py
│ └── graph.py
├── view/
│ └── view.py
├── controller/
│ └── controller.py
├── main.py
├── README.md


## Cómo ejecutar
Desde la raíz del proyecto:
bash
python main.py

- El programa construye automáticamente el grafo de ejemplo, ejecuta 3 BFS, 1 DFS, realiza consultas (usuarios influyentes, activos, sin seguidores), demuestra operaciones CRUD 

## 🧾 EVIDENCIAS – Checklist de pruebas mínimas

 - cada evidencia se muestra con el texto que sale en consola cuando se ejecuta el proyecto, se muestra por separado para un mayor orden. 

## ✅ 1. Grafo dirigido con ≥12 vértices y ≥18 aristas

  
- Salida en consola (extracto):
--- Lista de adyacencia ---
u1 (Ana, estudiante) -> ['u2', 'u4', 'u5', 'u6']
u2 (Beto, estudiante) -> ['u3', 'u4', 'u5', 'u6']
u3 (Carla, profesor) -> ['u1', 'u7']
u4 (Diego, egresado) -> ['u8']
u5 (Elena, estudiante) -> ['u8']
u6 (Fernando, profesor) -> ['u8']
u7 (Gabriela, egresado) -> ['u9']
u8 (Hector, estudiante) -> ['u9']
u9 (Iris, estudiante) -> ['u10']
u10 (Jorge, profesor) -> ['u11']
u11 (Karla, egresado) -> ['u12']
u12 (Luis, estudiante) -> []
✔️ Cumple los requisitos: 12 vértices, 18 aristas, sin duplicados.

## EVIDENCIA #2
## ✅ 2. Impresión de lista de adyacencia
El programa imprime automáticamente la lista de adyacencia completa en consola, mostrando quién sigue a quién y la cantidad total de vértices y aristas.

- Salida de consola 

Total vértices: 12, Total aristas: 18

## Evidencia #3

# ✅ 3. Tres recorridos BFS desde tres usuarios distintos
- salida de consola :
BFS desde u1 (Ana, estudiante)
Orden de visita: ['u1', 'u2', 'u4', 'u5', 'u6', 'u3', 'u8', 'u7', 'u9', 'u10', 'u11', 'u12']
Cantidad alcanzada: 12

BFS desde u4 (Diego, egresado)
Orden de visita: ['u4', 'u8', 'u9', 'u10', 'u11', 'u12']
Cantidad alcanzada: 6

BFS desde u9 (Iris, estudiante)
Orden de visita: ['u9', 'u10', 'u11', 'u12']
Cantidad alcanzada: 4
- ✔️ Cumple con 3 BFS distintos y muestra orden + cantidad alcanzada.

# Evidencia 4
## ✅ 4. Un recorrido DFS completo
- salida consola :
DFS (recorrido completo)
Orden de descubrimiento: ['u1', 'u2', 'u3', 'u7', 'u9', 'u10', 'u11', 'u12', 'u4', 'u8', 'u5', 'u6']
Ciclos detectados:
  u1 (Ana) -> u2 (Beto) -> u3 (Carla) -> u1 (Ana)
- ✔️ Detecta el ciclo dirigido exigido (u1 → u2 → u3 → u1).
- ✔️ Se muestra el orden de descubrimiento.

# Evidencia 5
# ✅ 5. Consultas sociales
- Salida consola
Usuarios sin seguidores (grado de entrada 0):
u12 (Luis, estudiante)
u13 (Mariana, estudiante)
Usuarios más influyentes (mayor in-degree):
u8 (Hector, estudiante) -> 3
Usuarios más activos (mayor out-degree):
u1 (Ana, estudiante) -> 4
u2 (Beto, estudiante) -> 4
✔️ Cumple los tres tipos de consultas solicitadas.

# Evidencia 6
## ✅ 6. Ciclo dirigido detectable
- salida consola
Detectado automáticamente durante el DFS:
Ciclos detectados:
  u1 -> u2 -> u3 -> u1
✔️ Se cumple el requisito de al menos un ciclo dirigido.

# Evidencia 7
## ✅ 7. Tres operaciones CRUD funcionales
- Salida
Durante la ejecución automática se muestran las siguientes operaciones:
Demostración CRUD - estado inicial:

Agregar usuario u13 -> True
Agregar relación u13 -> u1 -> True
Actualizar usuario u5 -> True
Eliminar relación u11 -> u12 -> True
Eliminar usuario u12 -> True
- Cada paso imprime la lista de adyacencia actualizada.
- ✔️ Se demuestran agregar, actualizar y eliminar vértices y aristas.

# Evidencia 8

# ✅ 8. Verificación de alcanzabilidad
- salida consola:
¿u1 (Ana) puede llegar a u10 (Jorge)? -> True
¿u4 (Diego) puede llegar a u12 (Luis)? -> True
¿u12 (Luis) puede llegar a u1 (Ana)? -> False
✔️ Muestra correctamente los resultados de alcanzabilidad con BFS.

# Análisis general del grafo
- El grafo implementado representa una red social académica dirigida, donde cada usuario puede seguir a otros.

# Durante la ejecución se observó que:
- Existen 12 vértices y 18 aristas, cumpliendo el tamaño mínimo solicitado.
- Los usuarios u1 (Ana) y u2 (Beto) presentan un grado de salida ≥ 4, por lo que son los más activos.
- El usuario u8 (Héctor) posee el mayor grado de entrada, siendo el más influyente.
- El ciclo dirigido u1 → u2 → u3 → u1 confirma la existencia de un subgrupo cerrado dentro de la red.
- los usuarios u12 y u13 no tienen seguidores (in-degree 0), cumpliendo el requisito de nodos sin seguidores.

# Interpretación de los recorridos
- Los recorridos BFS muestran el alcance potencial de cada usuario en la red, es decir, cuántos puede visitar siguiendo relaciones de seguimiento.
- El DFS permite observar la profundidad de las conexiones y detectar ciclos de retroalimentación, como los de grupos que se siguen mutuamente.