
def build_match_scores(comparison_features):
    """
    Calcula un score final de similitud para cada par candidato.

    Parámetros
    ----------
    comparison_features : pandas.DataFrame
        DataFrame con:
        - left_person_id
        - right_person_id
        - name_trigram_score
        - name_levenshtein_score
        - gender_match
        - birth_date_difference

    Regresa
    -------
    pandas.DataFrame
        DataFrame con:
        - left_person_id
        - right_person_id
        - match_score
    """
    scores = comparison_features.copy()

    scores["match_score"] = (
        0.45 * scores["name_trigram_score"].fillna(0)
        + 0.45 * scores["name_levenshtein_score"].fillna(0)
        + 0.05 * scores["gender_match"].fillna(False).astype(int)
        + scores["birth_date_difference"].apply(
            lambda x: 0.05 if pd.notna(x) and x == 0
            else 0.03 if pd.notna(x) and x <= 1
            else 0
        )
    ).round(4)

    scores = scores[
        ["left_person_id", "right_person_id", "match_score"]
    ].copy()

    return scores


# Ejemplo de uso


match_scores = build_match_scores(comparison_features)

high_score_pairs = match_scores[
    match_scores["match_score"] >= 0.85
].sort_values("match_score", ascending=False)

print(high_score_pairs)
