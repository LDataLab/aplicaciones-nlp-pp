import pandas as pd


def build_connected_components(filtered_edges, blocking_base=None):
    """
    Encuentra componentes conectadas a partir de aristas filtradas.

    Parámetros
    ----------
    filtered_edges : pandas.DataFrame
        DataFrame con columnas:
        - node_left
        - node_right
        - match_score

    blocking_base : pandas.DataFrame, optional
        DataFrame con mapeo de person_id a original_id.
        Columnas esperadas:
        - person_id
        - original_id
        Si se proporciona, los component_members contendrán original_id.
        Si no, contendrán person_id.

    Regresa
    -------
    entity_members : pandas.DataFrame
        DataFrame con:
        - component_id
        - person_id
        - original_id (si blocking_base fue proporcionado)

    entity_components : pandas.DataFrame
        DataFrame con:
        - component_id
        - component_size
        - component_members (person_id o original_id según blocking_base)
        - component_members_original_id (si blocking_base fue proporcionado)
    """
    # Crear mapeo person_id -> original_id si se proporciona blocking_base
    person_to_original = None
    if blocking_base is not None:
        person_to_original = dict(
            zip(blocking_base["person_id"], blocking_base["original_id"])
        )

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

        sorted_component = sorted(current_component)

        # Mapear a original_id si está disponible
        if person_to_original is not None:
            original_ids = [
                person_to_original.get(pid) for pid in sorted_component
            ]
            components.append(
                {
                    "component_id": component_id,
                    "component_members": sorted_component,
                    "component_members_original_id": original_ids,
                }
            )
        else:
            components.append(
                {
                    "component_id": component_id,
                    "component_members": sorted_component,
                }
            )

    # -----------------------------------------------------
    # 3. Tabla de membresía
    # -----------------------------------------------------
    member_rows = []

    for component in components:
        for i, person_id in enumerate(component["component_members"]):
            row = {
                "component_id": component["component_id"],
                "person_id": person_id,
            }
            if person_to_original is not None:
                row["original_id"] = component["component_members_original_id"][i]
            member_rows.append(row)

    entity_members = pd.DataFrame(member_rows)

    # -----------------------------------------------------
    # 4. Tabla resumen de componentes
    # -----------------------------------------------------
    if person_to_original is not None:
        entity_components = pd.DataFrame(
            [
                {
                    "component_id": c["component_id"],
                    "component_members": c["component_members"],
                    "component_members_original_id": c["component_members_original_id"],
                }
                for c in components
            ]
        )
    else:
        entity_components = pd.DataFrame(components)

    entity_components["component_size"] = entity_components["component_members"].apply(len)

    entity_components = entity_components.sort_values(
        ["component_size", "component_id"],
        ascending=[False, True]
    ).reset_index(drop=True)

    return entity_members, entity_components


def run_graph_components(filtered_edges, blocking_base=None):
    """
    Wrapper que ejecuta la detección de componentes conectadas.

    Parámetros
    ----------
    filtered_edges : pandas.DataFrame
        Aristas filtradas con node_left, node_right, match_score

    blocking_base : pandas.DataFrame, optional
        Mapeo de person_id a original_id. Si no se proporciona,
        los componentes solo contendrán person_ids.

    Regresa
    -------
    dict
        Diccionario con:
        - entity_members
        - entity_components
    """
    entity_members, entity_components = build_connected_components(
        filtered_edges, blocking_base=blocking_base
    )

    return {
        "entity_members": entity_members,
        "entity_components": entity_components,
    }
