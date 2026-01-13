import pandas as pd
import os


# paqueterías preprocesamiento de texto
import re as re
import nltk
#from nltk.tokenize import sent_tokenize, word_tokenize
#from nltk.stem import PorterStemmer
from nltk.corpus import stopwords
#from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
#from collections import Counter

nltk.download('stopwords')  # Use predefined list of stopwords from nltk
stop_words_en = set(stopwords.words('english'))
stop_words_sp = set(stopwords.words('spanish'))
nltk.download('punkt')


# Función para eliminar caracteres no ASCII
def quitar_nonascii(phrase):
    """
    Elimina los caracteres no ASCII de una cadena.
    
    :param phrase: Cadena de texto
    :return: Cadena de texto sin caracteres no ASCII
    """
    return phrase.encode('ascii', errors='ignore').decode('utf-8')

# Función para eliminar stopwords
def remove_stopwords(phrase):
    """
    Elimina las stopwords en inglés y español de una cadena de texto.
    
    :param phrase: Cadena de texto
    :return: Cadena de texto sin stopwords
    """
    return ' '.join(word.lower() for word in phrase.split() if word.lower() not in stop_words_en and word.lower() not in stop_words_sp)

# Función para eliminar palabras sin significado
def remove_extra_words(phrase, meaningless_list):
    """
    Elimina las palabras sin significado de una cadena de texto.
    
    :param phrase: Cadena de texto
    :param meaningless_list: Lista de palabras sin significado elegidas manualmente
    :return: Cadena de texto sin palabras sin significado
    """
    return ' '.join(word.lower() for word in phrase.split() if word.lower() not in meaningless_list)

# Función para limpiar texto
def limpieza_texto(datos, variable, meaningless_list):
    """
    Aplica una serie de pasos de limpieza de texto a una columna de un DataFrame.
    
    :param datos: DataFrame
    :param variable: Nombre de la columna que contiene texto
    :return: Columna de texto limpia
    """
    # Minsculas
    datos[variable] = datos[variable].apply(lambda s: s.lower() if isinstance(s, str) else s)
    # Remueve stopwords
    datos[variable] = datos[variable].map(lambda s: remove_stopwords(str(s)))
    # Remueve palabras de dos caracteres
    datos[variable] = datos[variable].map(lambda s: re.sub(r'\b\w{1,2}\b', '', str(s)))
    # Quitando espacios adicionales
    datos[variable] = datos[variable].map(lambda s: re.sub(' +', ' ', str(s)))
    # Quitando caracteres especiales
    datos[variable] = datos[variable].map(lambda s: re.sub('[^A-Za-z0-9]+', ' ', str(s)))
    # Codificacion utf8
    datos[variable] = datos[variable].map(quitar_nonascii)
    # Quitar lista de palabras sin sentido para el analisis
    datos[variable] = datos[variable].map(lambda s: remove_extra_words(s, meaningless_list))
    
    return datos[variable]

# Limpia repeticiones sin sentido menos la rr y la ll
def clean_meaningless_repetitions(text):
    # Define a regular expression pattern to match repeated characters (2 or more repetitions)
    pattern = re.compile(r'(\w)(?!(?:r{2}|l{2}))\1{1,}')

    # Replace repeated characters with a single instance
    cleaned_text = re.sub(pattern, r'\1', text)

    return cleaned_text


# Función para traducción
def traduccion(texto_var):
    """
    Traduce ciertas palabras en español a inglés en una columna de un DataFrame.
    
    :param texto_var: Columna de texto a traducir (pandas Series)
    :return: Columna de texto con traducción aplicada
    """
    translation_dict = {
        'papel': 'paper', 'car': 'cars', 
        'automotive': 'vehicle motor', 'automobile': 'vehicle motor', 'vehiculos': 'vehicle motor', 
        'crysler': 'vehicle motor', 'volvo': 'vehicle motor', 'chasis': 'vehicle motor',
        'omnibus': 'vehicle motor', 'piezas': 'vehicle motor', 'mtqautomotive': 'vehicle motor',
        'automovil': 'vehicle motor', 'auto': 'vehicle motor', 'spare': 'vehicle motor', 'autopart': 'vehicle motor',
        'glicerina': 'glycerin', 'repuestos': 'vehicle motor', 'chrysler': 'vehicle motor', 'wastepaper': 'paper',
        'madera': 'wood', 'pinus': 'wood', 'pine': 'wood', 'elliotti': 'wood', 
        'pino': 'wood', 'elliotis': 'wood',
        'neumaticos': 'pneumatic tyre', 'neumatico': 'pneumatic tyre', 'arroz': 'rice',
        'sales': 'salt', 'aluminio': 'aluminium', 'modelo': 'model',
        'vino': 'wine', 'acero': 'steel', 'vidrio': 'glass',
        'llantas': 'tyres', 'cacao': 'cocoa', 'fertilizante': 'fertilizer',
        'bobina': 'coil', 'bobinas': 'coil', 'oliva': 'coil', 'olive': 'coil', 
        'maquina': 'machine', 'fiber': 'fibre', 'fibra': 'fibre', 'vehiculo': 'vehicle motor', 
        'queso': 'cheese', 'leche': 'milk', 'descremada': 'milk',
        'whisky': 'whiskies', 'scotch': 'wine', 'newsprint': 'paper',
        'resina': 'resin', 'etileno': 'ethylene', 'dove': 'soap'
    }

    for key, value in translation_dict.items():
        texto_var = texto_var.str.replace(rf'\b{key}\b', value, regex=True)
    texto_var = texto_var.str.replace('code', '', regex=False)
    
    return texto_var


# Funciones para obtener capítulo y sección manualmente
def obtener_capitulo_manual(base, variable):
    """
    Funcion para obtener el capitulo buscando
    dos dígitos después de la palabra code

    :asig: df['capitulo'] = obtener_capitulo_manual(df,'descripcion_mercancia')
    :param base: database
    :param variable: text_variable_name
    :return: columna de capitulos en enteros
    """
    capitulo_rgx = base[variable].map(lambda s: re.findall(r'code\D*(\d{2})?', str(s)))
    capitulo_rgx = capitulo_rgx.str[0]
    capitulo_rgx = pd.to_numeric(capitulo_rgx)
    return capitulo_rgx

def obtener_seccion_manual(x):
    """
    Funcion para que a partir del capitulo obtenido con rgx
    obtenga la seccion
    :asig: df['seccion'] = [obtener_seccion_manual(x) for x in df.capitulo]
    :param x: variable con capitulo
    :return: columna de seccion
    """
    if 1 <= x <= 5:
        return 'i'
    elif 6 <= x <= 14:
        return 'ii'
    elif x == 15:
        return 'iii'
    elif 16 <= x <= 24:
        return 'iv'
    elif 25 <= x <= 27:
        return 'v'
    elif 28 <= x <= 38:
        return 'vi'
    elif 39 <= x <= 40:
        return 'vii'
    elif 41 <= x <= 43:
        return 'viii'
    elif 44 <= x <= 46:
        return 'ix'
    elif 47 <= x <= 49:
        return 'x'
    elif 50 <= x <= 63:
        return 'xi'
    elif 64 <= x <= 67:
        return 'xii'
    elif 68 <= x <= 70:
        return 'xiii'
    elif x == 71:
        return 'xiv'
    elif 72 <= x <= 83:
        return 'xv'
    elif 84 <= x <= 85:
        return 'xvi'
    elif 86 <= x <= 89:
        return 'xvii'
    elif 90 <= x <= 92:
        return 'xviii'
    elif x == 93:
        return 'xix'
    elif 94 <= x <= 96:
        return 'xx'
    elif x == 97:
        return 'xxi'
    else:
        return '101'


# Función para lista de tokens
def lista_tokens(tokens, vocab_palabras):
    """
    Filtra una lista de tokens por aquellos que están presentes en un vocabulario dado.
    
    :param tokens: Lista de tokens
    :param vocab_palabras: Vocabulario de palabras
    :return: Lista de tokens filtrada
    """
    return [token for token in tokens if token in vocab_palabras]

# Función para reemplazar vectores vacíos
def reemplazo(vector):
    """
    Reemplaza un vector vacío con una categoría especial.
    
    :param vector: Vector a evaluar
    :return: Vector reemplazado o 'none_category' si el vector estaba vacío
    """
    return vector if vector else ['none_category']

def get_relevance(tokens, top, id_vocabulario, matriz_tfidf, catalogo_hs):
    """
    Obtiene la relevancia de un conjunto de tokens en base a un modelo TF-IDF y una matriz de documentos término.  
    :param tokens: Lista de tokens que pertenecen a una solo fila
    :param top: Número de elementos más relevantes a considerar
    :param eleccion: Columna de la que extraer la relevancia en el catálogo
    :param tfidf_m: todelo TF-IDF
    :param dtm: Matriz de documentos término
    :param catalogo_hs: Catálogo de datos
    :return: Relevancia calculada
    """
    # Si encuentra none_category asigna la 101
    if tokens == ['none_category']:
        clasificacion = '101'
        
    else:
        # Por cada elemento de una descripcion busca su id en el vocabulario de tfidf
        id_columns = {element: id_vocabulario[element] for element in tokens}
        
        # Selecciona las columnas que corresponden a los id de columnas
        # Tendrás tantas columnas como keywords
        tfidf_columns = matriz_tfidf[:, list(id_columns.values())].todense()
        
        # Lo haces data frame para facilidad
        tfidf_columns_df = pd.DataFrame(tfidf_columns)
        
        # Selecciono solo los renglones/capitulos que son mayores a cero 
        # en cualquiera de las columnas del vocabulario
        just_rows_with_values = tfidf_columns_df[(tfidf_columns_df != 0).any(axis=1)]
        
        # Sumo por renglón y obtengo el que tenga más tfidf
        # el top_n_relevance nos da la posicion en el catalogo donde es más relevante el conjunto de palabras
        top_n_relevance = just_rows_with_values.apply(lambda x: x.sum(), axis=1).sort_values(ascending=False).head(top).index[0]
        
        # Solo obtengo la posicion del renglón
        clasificacion = catalogo_hs.iloc[top_n_relevance]['capitulo']
        
    return clasificacion
