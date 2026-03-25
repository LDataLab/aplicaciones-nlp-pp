import pandas as pd

from t01_bloqueo import run_blocking
from t03_comparaciones import run_comparison_features
from t04_creacion_score import run_match_scores
from t05_scores_cercanos import run_filtered_edges
from t06_grafo import run_graph_components


def run_record_linkage_pipeline(df_involved: pd.DataFrame, k: int = 3, tau: float = 0.95) -> dict:
    """
    Corre todo el pipeline de record linkage usando los módulos ya separados.

    Parámetros
    ----------
    df_involved : pandas.DataFrame
        DataFrame con columnas:
        - name
        - first_surname
        - second_surname
        - gender
        - age
        - capture_date

    k : int, default=3
        Número máximo de vecinos por nodo.

    tau : float, default=0.95
        Umbral mínimo de score para conservar una arista.

    Regresa
    -------
    dict
        Diccionario con resultados intermedios y finales.
    """

    # -----------------------------------------------------
    # 1. Bloqueo
    # -----------------------------------------------------
    blocking_results = run_blocking(df_involved)

    blocking_base = blocking_results["blocking_base"]
    blocking_candidate_pairs = blocking_results["blocking_candidate_pairs"]

    # -----------------------------------------------------
    # 2. Comparaciones
    # -----------------------------------------------------
    comparison_features = run_comparison_features(
        blocking_candidate_pairs=blocking_candidate_pairs,
        blocking_base=blocking_base,
    )

    # -----------------------------------------------------
    # 3. Score final
    # -----------------------------------------------------
    match_scores = run_match_scores(comparison_features)

    # -----------------------------------------------------
    # 4. Filtrado de aristas
    # -----------------------------------------------------
    filtered_edges = run_filtered_edges(
        match_scores=match_scores,
        k=k,
        tau=tau,
    )

    # -----------------------------------------------------
    # 5. Componentes conectadas
    # -----------------------------------------------------
    graph_results = run_graph_components(filtered_edges)

    entity_members = graph_results["entity_members"]
    entity_components = graph_results["entity_components"]

    return {
        "blocking_base": blocking_base,
        "blocking_candidate_pairs": blocking_candidate_pairs,
        "comparison_features": comparison_features,
        "match_scores": match_scores,
        "filtered_edges": filtered_edges,
        "entity_members": entity_members,
        "entity_components": entity_components,
    }


if __name__ == "__main__":
    # Ejemplo mínimo para probar que el pipeline corre
    df_example = pd.DataFrame(
        [
            {
                "name": "Ana",
                "first_surname": "López",
                "second_surname": "Pérez",
                "gender": "F",
                "age": 30,
                "capture_date": "2024-01-15",
            },
            {
                "name": "Anna",
                "first_surname": "Lopez",
                "second_surname": "Perez",
                "gender": "F",
                "age": 31,
                "capture_date": "2024-01-15",
            },
            {
                "name": "Juan",
                "first_surname": "Martínez",
                "second_surname": "García",
                "gender": "M",
                "age": 40,
                "capture_date": "2024-01-15",
            },
            {
                "name": "Juán",
                "first_surname": "Martinez",
                "second_surname": "Garcia",
                "gender": "M",
                "age": 40,
                "capture_date": "2024-01-15",
            },
            {
                "name": "Luisa",
                "first_surname": "Torres",
                "second_surname": "Reyes",
                "gender": "F",
                "age": 28,
                "capture_date": "2024-01-15",
            },
        ]
    )

    results = run_record_linkage_pipeline(df_example, k=3, tau=0.95)

    print("\n=== blocking_base ===")
    print(results["blocking_base"].head())

    print("\n=== blocking_candidate_pairs ===")
    print(results["blocking_candidate_pairs"].head())

    print("\n=== comparison_features ===")
    print(results["comparison_features"].head())

    print("\n=== match_scores ===")
    print(results["match_scores"].head())

    print("\n=== filtered_edges ===")
    print(results["filtered_edges"].head())

    print("\n=== entity_members ===")
    print(results["entity_members"].head())

    print("\n=== entity_components ===")
    print(results["entity_components"].head())
