import pandas as pd
import os


# paqueterías preprocesamiento de texto
import re as re
import nltk
from nltk.corpus import stopwords
import requests
from bs4 import BeautifulSoup
from collections import Counter


#nltk.download('stopwords')  # Use predefined list of stopwords from nltk
stop_words_en = set(stopwords.words('english'))
stop_words_sp = set(stopwords.words('spanish'))
#nltk.download('punkt')


def extraer_citas(url):
    """Extrae todas las citas de una URL"""
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'lxml')
    quotes = soup.find_all('div', class_='quote')
    
    datos = []
    for quote in quotes:
        datos.append({
            'texto': quote.find('span', class_='text').get_text(),
            'autor': quote.find('small', class_='author').get_text(),
            'tags': [tag.get_text() for tag in quote.find_all('a', class_='tag')]
        })
    
    return datos

# Función para eliminar caracteres no ASCII
def quitar_nonascii(phrase):
    """
    Elimina los caracteres no ASCII de una cadena.
    :param phrase: Cadena de texto
    :return: Cadena de texto sin caracteres no ASCII
    """
    if not isinstance(phrase, str):
        return phrase
    return phrase.encode('ascii', errors='ignore').decode('utf-8')

# Función para eliminar stopwords
def remove_stopwords(phrase):
    """
    Elimina las stopwords en inglés y español de una cadena de texto.
    :param phrase: Cadena de texto
    :return: Cadena de texto sin stopwords
    """
    if not isinstance(phrase, str):
        return phrase
    return ' '.join(word.lower() for word in phrase.split() 
                    if word.lower() not in stop_words_en and word.lower() not in stop_words_sp)


# Función para eliminar palabras sin significado
def remove_extra_words(phrase, meaningless_list):
    """
    Elimina las palabras sin significado de una cadena de texto.
    :param phrase: Cadena de texto
    :param meaningless_list: Lista de palabras sin significado elegidas manualmente
    :return: Cadena de texto sin palabras sin significado
    """
    if not isinstance(phrase, str):
        return phrase
    return ' '.join(word.lower() for word in phrase.split() 
                    if word.lower() not in meaningless_list)


# Función para limpiar texto
def limpieza_texto(datos, variable, meaningless_list):
    """
    Aplica una serie de pasos de limpieza de texto a una columna de un DataFrame.
    :param datos: DataFrame
    :param variable: Nombre de la columna que contiene texto
    :param meaningless_list: Lista de palabras sin significado
    :return: Serie con la columna limpia (para asignar a una nueva columna)
    """
    # Trabajar sobre una copia de la columna
    texto = datos[variable].copy()
    
    # Minúsculas - usar .str para operaciones vectorizadas
    texto = texto.str.lower()
    
    # Remueve stopwords
    texto = texto.apply(remove_stopwords)
    
    # Remueve palabras de dos caracteres - usar .str para regex
    texto = texto.str.replace(r'\b\w{1,2}\b', '', regex=True)
    
    # Quitando espacios adicionales
    texto = texto.str.replace(r' +', ' ', regex=True)
    
    # Quitando caracteres especiales
    texto = texto.str.replace(r'[^A-Za-z0-9]+', ' ', regex=True)
    
    # Codificacion utf8
    texto = texto.apply(quitar_nonascii)
    
    # Quitar lista de palabras sin sentido para el análisis
    texto = texto.apply(lambda s: remove_extra_words(s, meaningless_list))
    
    # Limpiar espacios al inicio y final
    texto = texto.str.strip()
    
    return texto

# Limpia repeticiones sin sentido menos la rr y la ll
def clean_meaningless_repetitions(text):
    """
    Limpia repeticiones de caracteres excepto 'rr' y 'll'.
    """
    if not isinstance(text, str):
        return text
    # Patrón más simple y claro
    pattern = r'(\w)(?!r|l)\1+'
    cleaned_text = re.sub(pattern, r'\1', text)
    return cleaned_text




def metricas_corpus(df, variable, remove_words=None, clean=True):

    if remove_words is None:
        remove_words = []
    
    if clean:
        df['clean'] = limpieza_texto(df, variable, remove_words)
    else:
        df['clean'] = df[variable]
        
    # tokenización
    df["tokens"] = df['clean'].apply(lambda x: x.split() if x else [])
    
    # tokens totales
    tokens_corpus = [tok for doc in df["tokens"] for tok in doc]
    
    # métricas básicas
    n_docs = df.shape[0]
    n_tokens = len(tokens_corpus)
    
    print(f"Número de documentos: {n_docs}")
    print(f"Número total de tokens: {n_tokens}")
    
    # longitudes
    doc_lengths = df["tokens"].apply(len)
    
    print(f"Longitud promedio (tokens): {doc_lengths.mean():.2f}")
    print(f"Mediana de longitud: {doc_lengths.median():.2f}")
    print(f"Mínimo: {doc_lengths.min()}")
    print(f"Máximo: {doc_lengths.max()}")
    
    # vocabulario
    vocab = set(tokens_corpus)
    print(f"Tamaño del vocabulario: {len(vocab)}")
    
    # frecuencias
    token_freq = Counter(tokens_corpus)
    print("\nTop 10 tokens:")
    print(token_freq.most_common(10))
    
    return df, doc_lengths, token_freq



# Función para traducción
def traduccion(texto_var):
    """
    Traduce ciertas palabras en español a inglés en una columna de un DataFrame.
    :param texto_var: Columna de texto a traducir (pandas Series)
    :return: Columna de texto con traducción aplicada
    """
    translation_dict = {
        'papel': 'paper',
        'car': 'cars',
        'automotive': 'vehicle motor',
        'automobile': 'vehicle motor',
        'vehiculos': 'vehicle motor',
        'crysler': 'vehicle motor',
        'volvo': 'vehicle motor',
        'chasis': 'vehicle motor',
        'omnibus': 'vehicle motor',
        'piezas': 'vehicle motor',
        'mtqautomotive': 'vehicle motor',
        'automovil': 'vehicle motor',
        'auto': 'vehicle motor',
        'spare': 'vehicle motor',
        'autopart': 'vehicle motor',
        'glicerina': 'glycerin',
        'repuestos': 'vehicle motor',
        'chrysler': 'vehicle motor',
        'wastepaper': 'paper',
        'madera': 'wood',
        'pinus': 'wood',
        'pine': 'wood',
        'elliotti': 'wood',
        'pino': 'wood',
        'elliotis': 'wood',
        'neumaticos': 'pneumatic tyre',
        'neumatico': 'pneumatic tyre',
        'arroz': 'rice',
        'sales': 'salt',
        'aluminio': 'aluminium',
        'modelo': 'model',
        'vino': 'wine',
        'acero': 'steel',
        'vidrio': 'glass',
        'llantas': 'tyres',
        'cacao': 'cocoa',
        'fertilizante': 'fertilizer',
        'bobina': 'coil',
        'bobinas': 'coil',
        'oliva': 'coil',
        'olive': 'coil',
        'maquina': 'machine',
        'fiber': 'fibre',
        'fibra': 'fibre',
        'vehiculo': 'vehicle motor',
        'queso': 'cheese',
        'leche': 'milk',
        'descremada': 'milk',
        'whisky': 'whiskies',
        'scotch': 'wine',
        'newsprint': 'paper',
        'resina': 'resin',
        'etileno': 'ethylene',
        'dove': 'soap'
    }
    
    # Crear un patrón regex único para mayor eficiencia
    pattern = r'\b(' + '|'.join(map(re.escape, translation_dict.keys())) + r')\b'
    
    resultado = texto_var.str.replace(pattern, lambda m: translation_dict[m.group(0)], regex=True)
    resultado = resultado.str.replace('code', '', regex=False)
        
    return resultado


# Funciones para obtener capítulo 
def obtener_capitulo_manual(base, variable):
    """
    Función para obtener el capítulo buscando dos dígitos después de la palabra code
    :param base: database
    :param variable: text_variable_name
    :return: columna de capítulos en enteros
    """
    # Usar .str.extract es más eficiente que map + findall
    capitulo_rgx = base[variable].str.extract(r'code\D*(\d{2})?', expand=False)
    capitulo_rgx = pd.to_numeric(capitulo_rgx, errors='coerce')



# Función para lista de tokens
def lista_tokens(tokens, vocab_palabras):
    """
    Filtra una lista de tokens por aquellos que están presentes en un vocabulario dado.
    :param tokens: Lista de tokens
    :param vocab_palabras: Vocabulario de palabras
    :return: Lista de tokens filtrada
    """
    # Convertir vocab a set para búsquedas O(1)
    vocab_set = set(vocab_palabras) if not isinstance(vocab_palabras, set) else vocab_palabras
    return [token for token in tokens if token in vocab_set]

