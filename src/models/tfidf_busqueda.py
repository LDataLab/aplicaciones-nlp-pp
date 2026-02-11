"""
TF-IDF para Búsqueda de Documentos Relevantes
==================================================================

Este script demuestra cómo usar TF-IDF (Term Frequency-Inverse Document Frequency)
para encontrar documentos relevantes basados en consultas de texto.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
import numpy as np



def construir_modelo_tfidf(titulares):
    """
    Construye el modelo TF-IDF y la matriz documento-término.
    
    TF-IDF combina:
    - TF (Term Frequency): Frecuencia del término en el documento
    - IDF (Inverse Document Frequency): Importancia del término en el corpus
    
    Args:
        titulares: Serie de pandas con los textos a procesar
        
    Returns:
        tuple: (vectorizador, matriz_dtm, vocabulario)
    """
    print("Construyendo modelo TF-IDF...")
    
    # Configuración del vectorizador TF-IDF
    vectorizador = TfidfVectorizer(
        lowercase=True,          # Convertir a minúsculas
        analyzer="word",         # Analizar por palabras
        stop_words="english",    # Eliminar palabras vacías en inglés
        use_idf=True,           # Usar ponderación IDF
        max_features=None       # Sin límite de características
    )
    
    # Ajustar el modelo y transformar los documentos
    matriz_dtm = vectorizador.fit_transform(titulares)
    
    # Extraer vocabulario (mapeo palabra -> índice de columna)
    vocabulario = vectorizador.vocabulary_
    
    print(f"Modelo construido")
    print(f"Dimensiones de la matriz: {matriz_dtm.shape}")
    print(f"   - {matriz_dtm.shape[0]} documentos")
    print(f"   - {matriz_dtm.shape[1]} términos únicos\n")
    
    return vectorizador, matriz_dtm, vocabulario


# =============================================================================
# PASO 3: BÚSQUEDA DE DOCUMENTOS RELEVANTES
# =============================================================================

def buscar_documentos_relevantes(query, titulares, matriz_dtm, vocabulario, top_n=5):
    """
    Encuentra los documentos más relevantes para una consulta.
    
    Proceso:
    1. Tokenizar la consulta (extraer palabras clave)
    2. Filtrar términos que existen en nuestro vocabulario
    3. Extraer vectores TF-IDF para esos términos
    4. Sumar scores TF-IDF por documento
    5. Ordenar y retornar los top N más relevantes
    
    Args:
        query: Lista con la(s) consulta(s) a procesar
        titulares: Serie con todos los titulares
        matriz_dtm: Matriz documento-término TF-IDF
        vocabulario: Diccionario término -> índice
        top_n: Número de resultados a retornar
        
    Returns:
        tuple: (titulares_relevantes, scores_relevancia)
    """
    print(f"\n{'='*80}")
    
    print(f"Procesando consulta: '{query[0]}'")
    
    # Paso 1: Tokenizar la consulta
    tokenizador = CountVectorizer(lowercase=True, stop_words='english')
    tokenizador.fit(query)
    tokens_query = tokenizador.get_feature_names_out()
    
    print(f"Tokens extraídos de la consulta: {list(tokens_query)}")
    
    # Paso 2: Mapear tokens a índices de columnas en la DTM
    indices_columnas = {}
    tokens_encontrados = []
    tokens_no_encontrados = []
    
    for token in tokens_query:
        if token in vocabulario:
            indices_columnas[token] = vocabulario[token]
            tokens_encontrados.append(token)
        else:
            tokens_no_encontrados.append(token)
    
    if tokens_no_encontrados:
        print(f"Tokens no encontrados en el vocabulario: {tokens_no_encontrados}")
    
    if not indices_columnas:
        print("Ningún token de la consulta existe en el corpus")
        return pd.Series(), pd.Series()
    
    print(f"Tokens encontrados en el corpus: {tokens_encontrados}")
    
    # Paso 3: Extraer submatriz con solo las columnas relevantes
    indices_lista = list(indices_columnas.values())
    submatriz_dtm = matriz_dtm[:, indices_lista].todense()
    
    # Paso 4: Calcular relevancia por documento (suma de TF-IDF)
    # Cada fila representa un documento, sumamos sus valores TF-IDF
    df_submatriz = pd.DataFrame(submatriz_dtm)
    scores_por_documento = df_submatriz.sum(axis=1)
    
    print(f"Documentos con score > 0: {(scores_por_documento > 0).sum()}")
    
    # Paso 5: Ordenar y obtener top N
    top_indices = scores_por_documento.sort_values(ascending=False).head(top_n)
    
    resultados_titulares = titulares[top_indices.index]
    resultados_scores = top_indices
    
    return resultados_titulares, resultados_scores


def mostrar_resultados(titulares, scores, numero_query):
    """
    Muestra los resultados de manera formateada.
    
    Args:
        titulares: Serie con los titulares encontrados
        scores: Serie con los scores de relevancia
        numero_query: Número de la consulta (para etiquetado)
    """

    print(f"RESULTADOS DE LA BÚSQUEDA #{numero_query}")
  
    
    if len(titulares) == 0:
        print("No se encontraron resultados relevantes.\n")
        return
    
    for i, (idx, titular) in enumerate(titulares.items(), 1):
        score = scores[idx]
        print(f"{i}. [Score: {score:.4f}]")
        print(f"   {titular}")
        print()
    
    print(f"{'='*80}\n")
    
