import pandas as pd


def build_filtered_edges(match_scores, k=3, tau=0.95):
    """
    Filtra pares con score alto, conserva top-k vecinos por nodo
    y deja solo aristas mutuas.

    Parámetros
    ----------
    match_scores : pandas.DataFrame
        DataFrame con:
        - left_person_id
        - right_person_id
        - match_score

    k : int
        Número máximo de vecinos por nodo.

    tau : float
        Umbral mínimo del score para conservar una arista.

    Regresa
    -------
    pandas.DataFrame
        DataFrame con:
        - node_left
        - node_right
        - match_score
    """
    high_score_edges = match_scores[
        match_scores["match_score"] >= tau
    ].copy()

    edges_forward = high_score_edges.rename(
        columns={
            "left_person_id": "node_left",
            "right_person_id": "node_right",
        }
    )[
        ["node_left", "node_right", "match_score"]
    ]

    edges_reverse = high_score_edges.rename(
        columns={
            "left_person_id": "node_right",
            "right_person_id": "node_left",
        }
    )[
        ["node_left", "node_right", "match_score"]
    ]

    edges = pd.concat([edges_forward, edges_reverse], ignore_index=True)

    edges = edges.sort_values(
        ["node_left", "match_score"],
        ascending=[True, False]
    ).copy()

    edges["neighbor_rank"] = (
        edges.groupby("node_left").cumcount() + 1
    )

    top_k_edges = edges[
        edges["neighbor_rank"] <= k
    ][["node_left", "node_right", "match_score"]].copy()

    mutual_edges = top_k_edges.merge(
        top_k_edges,
        left_on=["node_left", "node_right"],
        right_on=["node_right", "node_left"],
        suffixes=("_a", "_b")
    )

    mutual_edges = mutual_edges[
        ["node_left_a", "node_right_a", "match_score_a"]
    ].rename(
        columns={
            "node_left_a": "node_left",
            "node_right_a": "node_right",
            "match_score_a": "match_score",
        }
    ).sort_values(["node_left", "node_right"]).reset_index(drop=True)

    return mutual_edges


def run_filtered_edges(match_scores, k=3, tau=0.95):
    """
    Wrapper que ejecuta el filtrado de aristas.
    """
    return build_filtered_edges(match_scores, k, tau)
