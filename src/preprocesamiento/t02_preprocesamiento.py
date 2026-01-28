import pandas as pd
import os


# paqueterías preprocesamiento de texto
import re as re
import nltk
from nltk.corpus import stopwords
import requests
from bs4 import BeautifulSoup

#nltk.download('stopwords')  # Use predefined list of stopwords from nltk
#stop_words_en = set(stopwords.words('english'))
#stop_words_sp = set(stopwords.words('spanish'))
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


# Función para lista de tokens
def lista_tokens(tokens, vocab_palabras):
    """
    Filtra una lista de tokens por aquellos que están presentes en un vocabulario dado.
    
    :param tokens: Lista de tokens
    :param vocab_palabras: Vocabulario de palabras
    :return: Lista de tokens filtrada
    """
    return [token for token in tokens if token in vocab_palabras]


