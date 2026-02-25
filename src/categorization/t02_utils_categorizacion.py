import re
import pandas as pd

import nltk
#nltk.download('punkt_tab')

meaningless_descripcion_mercancia = ['weight', 'contain', 'said', 'pallets', 'freight', 'packages', 'kgs', 'lbs', 'like',
                                       'bags', 'container', 'total', 'containing', 'prepaid', 'gross', 'total', 'net',
                                       'package', 'mexico', 'invoice', 'seal', 'port', 'boxes', 'veracruz', 'number', 'load',
                                       'containers', 'loaded', 'free', 'list', 'attached', 'marks', 'cont', 'order', 'pallet',
                                       'bundles', 'shipper', 'class', 'discharge', 'days', 'cajas', 'pkgs', 'shippers',
                                       'packing', 'shipped', 'vessel', 'listattached', 'voyage', 'description', 'bill',
                                       'collect', 'origin', 'grade', 'units', 'measur', 'packed', 'bales', 'cargo', 'time',
                                       'destination', 'neto', 'tare', 'status', 'conteniendo', 'onto', 'delivery', 'size',
                                       'standard', 'count', 'used', 'peso', 'case', 'paquetes', 'purchase', 'contenedor',
                                       'type', 'brazilian', 'applicable', 'brand', 'exporter', 'contract', 'tons', 'factura',
                                       'customs', 'express', 'demurrage', 'cara', 'name', 'document', 'certified', 'detention',
                                       'hundred', 'bolsas', 'covered', 'sacos', 'flete', 'shipment', 'spain', 'measurement',
                                       'nuevos', 'accesorios', 'product', 'orders', 'declares', 'commercial', 'tariff',
                                       'paletas', 'appliances', 'shipping', 'phone', 'mrku', 'personal', 'group', 'temp',
                                       'largo', 'household', 'contact', 'consignee', 'stowed', 'trucks', 'master', 'terms',
                                       'reference', 'marca', 'original', 'payable', 'combined', 'notify', 'automated', 'numbers',
                                       'variedad', 'line', 'panel', 'date', 'service', 'msku', 'degrees', 'produccion', 'stowage',
                                       'cntr', 'crates', 'sorted', 'packaging', 'bultos', 'zcsu', 'paso', 'kilos', 'competent',
                                       'authorization', 'made', 'file', 'elaborado', 'bundle', 'country', 'lading', 'governmental',
                                       'bruto', 'thousand', 'customer', 'requested', 'excl', 'incl', 'whether', 'articles',
                                       'parts', 'products', 'materials', 'rolled', 'thereof', 'width', 'preparations', 'weighing',
                                       'kind', 'retail', 'sale', 'apparatus', 'principally', 'without', 'predominantly', 'worked',
                                       'pile', 'base', 'mixed', 'solely', 'prepared', 'derivatives', 'forms', 'cross', 'working',
                                       'rolls', 'otherwise', 'self', 'form', 'side', 'ecsc', 'accessories', 'other', '1x20dc',
                                       '1x40hc', '1x40', '0000', '2017', '2016', '2018', '2019', '2020', '1x40dc', '1000',
                                       '2x40hc', 'cartons', 'carton', 'similar', 'heading', 'non', 'inn', 'put', 'one', 'purposes',
                                       'single', 'primary', 'use', 'semi', 'spp', 'state', 'incorporating', 'material', 'mixtures',
                                       'merely', 'four', 'high', 'three', 'density', 'operated', 'different', 'designed', 'reduced',
                                       'obtained', 'per', 'chapter', 'cases', 'based', 'added', 'measuring', 'sets', 'long',
                                       'external', 'pieces', 'already', 'section', 'length', 'sections', 'specified', 'etc', 'purpose',
                                       'processing', 'process', 'only', 'making', 'controlled', 'consisting', 'patent', 'output',
                                       'supported', 'red', 'unit', 'agents', 'two', 'note']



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

