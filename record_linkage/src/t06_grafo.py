import pandas as pd


def build_connected_components(filtered_edges):
    """
    Encuentra componentes conectadas a partir de aristas filtradas.

    Parámetros
    ----------
    filtered_edges : pandas.DataFrame
        DataFrame con columnas:
        - node_left
        - node_right
        - match_score

    Regresa
    -------
    entity_members : pandas.DataFrame
        DataFrame con:
        - component_id
        - person_id

    entity_components : pandas.DataFrame
        DataFrame con:
        - component_id
        - component_size
        - component_members
    """
    # -----------------------------------------------------
    # 1. Construir lista de adyacencia
    # -----------------------------------------------------
    graph = {}

    for _, row in filtered_edges.iterrows():
        left = row["node_left"]
        right = row["node_right"]

        if left not in graph:
            graph[left] = set()
        if right not in graph:
            graph[right] = set()

        graph[left].add(right)
        graph[right].add(left)

    # -----------------------------------------------------
    # 2. Buscar componentes conectadas con DFS
    # -----------------------------------------------------
    visited = set()
    components = []
    component_id = 0

    for node in sorted(graph.keys()):
        if node in visited:
            continue

        component_id += 1
        stack = [node]
        current_component = []

        while stack:
            current_node = stack.pop()

            if current_node in visited:
                continue

            visited.add(current_node)
            current_component.append(current_node)

            for neighbor in graph[current_node]:
                if neighbor not in visited:
                    stack.append(neighbor)

        components.append(
            {
                "component_id": component_id,
                "component_members": sorted(current_component),
            }
        )

    # -----------------------------------------------------
    # 3. Tabla de membresía
    # -----------------------------------------------------
    member_rows = []

    for component in components:
        for person_id in component["component_members"]:
            member_rows.append(
                {
                    "component_id": component["component_id"],
                    "person_id": person_id,
                }
            )

    entity_members = pd.DataFrame(member_rows)

    # -----------------------------------------------------
    # 4. Tabla resumen de componentes
    # -----------------------------------------------------
    entity_components = pd.DataFrame(components)
    entity_components["component_size"] = entity_components["component_members"].apply(len)

    entity_components = entity_components[
        ["component_id", "component_size", "component_members"]
    ].sort_values(
        ["component_size", "component_id"],
        ascending=[False, True]
    ).reset_index(drop=True)

    return entity_members, entity_components


# Ejemplo de uso

entity_members, entity_components = build_connected_components(filtered_edges)

print(entity_members.head())
print(entity_components.head())

# Resumen general

summary = {
    "total_components": len(entity_components),
    "total_nodes": entity_components["component_size"].sum(),
    "largest_component": entity_components["component_size"].max(),
    "components_over_50": (entity_components["component_size"] > 50).sum(),
}

print(summary)

# Componentes más grandes

print(entity_components[["component_id", "component_size"]].head(10))

# Distribución por tamaño

size_distribution = (
    entity_components["component_size"]
    .value_counts()
    .sort_index(ascending=False)
    .reset_index()
)
size_distribution.columns = ["component_size", "number_of_components"]

print(size_distribution.head(15))
