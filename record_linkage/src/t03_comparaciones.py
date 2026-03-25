import pandas as pd


# =========================================================
# RECORD LINKAGE: COMPARACIÓN DE PARES CANDIDATOS
# =========================================================

def build_comparison_features(blocking_candidate_pairs, blocking_base):
    """
    Calcula variables de comparación sobre los pares candidatos.

    Parámetros
    ----------
    blocking_candidate_pairs : pandas.DataFrame
        DataFrame con:
        - left_person_id
        - right_person_id

    blocking_base : pandas.DataFrame
        DataFrame con:
        - person_id
        - full_name_clean
        - gender
        - age
        - capture_date

    Regresa
    -------
    pandas.DataFrame
        DataFrame con variables de comparación:
        - left_person_id
        - right_person_id
        - name_trigram_score
        - name_levenshtein_score
        - gender_match
        - birth_date_difference
    """
    left_base = blocking_base.rename(columns={
        "person_id": "left_person_id",
        "full_name_clean": "left_full_name_clean",
        "gender": "left_gender",
        "age": "left_age",
        "capture_date": "left_capture_date",
    })

    right_base = blocking_base.rename(columns={
        "person_id": "right_person_id",
        "full_name_clean": "right_full_name_clean",
        "gender": "right_gender",
        "age": "right_age",
        "capture_date": "right_capture_date",
    })

    comparison_features = (
        blocking_candidate_pairs
        .merge(left_base, on="left_person_id", how="left")
        .merge(right_base, on="right_person_id", how="left")
        .copy()
    )

    comparison_features["name_trigram_score"] = comparison_features.apply(
        lambda row: compare_names_trigram(
            row["left_full_name_clean"],
            row["right_full_name_clean"]
        ),
        axis=1
    )

    comparison_features["name_levenshtein_score"] = comparison_features.apply(
        lambda row: compare_names_levenshtein(
            row["left_full_name_clean"],
            row["right_full_name_clean"]
        ),
        axis=1
    )

    comparison_features["gender_match"] = comparison_features.apply(
        lambda row: compare_gender(
            row["left_gender"],
            row["right_gender"]
        ),
        axis=1
    )

    comparison_features["birth_date_difference"] = comparison_features.apply(
        lambda row: compare_birth_date(
            estimate_birth_date(row["left_age"], row["left_capture_date"]),
            estimate_birth_date(row["right_age"], row["right_capture_date"])
        ),
        axis=1
    )

    comparison_features = comparison_features[
        [
            "left_person_id",
            "right_person_id",
            "name_trigram_score",
            "name_levenshtein_score",
            "gender_match",
            "birth_date_difference",
        ]
    ].reset_index(drop=True)

    return comparison_features



# Ejemplo mínimo de uso

comparison_features = build_comparison_features(
    blocking_candidate_pairs=blocking_candidate_pairs,
    blocking_base=blocking_base
)

print(comparison_features.head())


# Ejemplo equivalente al filtro en sql


most_likely_pairs = comparison_features[
    (comparison_features["name_trigram_score"] > 0.7) &
    (comparison_features["gender_match"] == True) &
    (comparison_features["birth_date_difference"] <= 2)
].copy()

print(most_likely_pairs)


