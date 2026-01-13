from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
import time
from src.utils.general import get_db_conn_sql_alchemy
from src.utils.lists_meaningless_words import meaningless_descripcion_mercancia
from src.utils.procesamiento_texto import *


path_creds = "config/local/credentials.yaml"
conn_db = get_db_conn_sql_alchemy(path_creds)

tic = time.time()

# CATALOGO HS
q = """
    select 
        *
    from
        catalogo.harmonized_system_capitulos
    """
catalogo = pd.read_sql(q, conn_db)

meanlesswords =['excl','noh']
catalogo['text'] = limpieza_texto(catalogo,'text',meanlesswords)
# ALGUNAS EDICIONES PARA COMODIDAD
catalogo = catalogo.reset_index(drop=True)
catalogo = catalogo.append({'text': 'none category', 'seccion': '101', 'capitulo': '101'}, ignore_index=True)
catalogo['seccion'] = catalogo['seccion'].apply(lambda s: s.lower() if type(s) == str else s)
# QUITAMOS NUMEROS DE TEXTO
catalogo['text'] = catalogo['text'].map(lambda s: re.sub(r'[0-9]', '', str(s)))

# TFIDF
textos = catalogo['text']
tfidf_vectorizador = TfidfVectorizer(use_idf=True) 
tfidf_texto = tfidf_vectorizador.fit(textos)
matriz_tfidf = tfidf_texto.transform(textos)
id_vocabulario = tfidf_texto.vocabulary_
vocabulario = list(id_vocabulario.keys())

# DESCRIPCION DE LA MERCANCIA = df_dm
q = """
    select 
        consecutivo,
        fecha_entrada_contenedor::date,
        descripcion_mercancia as descripcion_mercancia_original,
        descripcion_mercancia
    from
        clean.contenedores
    group by
        consecutivo,
        fecha_entrada_contenedor,
        descripcion_mercancia
    """
df_dm = pd.read_sql(q, conn_db)
print('Base de datos leida')

# PREPROCESAMIENTO DE TEXTO
df_dm['descripcion_mercancia'] = limpieza_texto(df_dm,'descripcion_mercancia',meaningless_descripcion_mercancia)
print('Limpieza done')
# BUSQUEDA DE CAPITULOS CON REGEX
df_dm['capitulo'] = obtener_capitulo_manual(df_dm,'descripcion_mercancia')
print('Busqueda capitulos manual')
# QUITAMOS NUMEROS
df_dm['descripcion_mercancia'] = df_dm['descripcion_mercancia'].map(lambda s: re.sub(r'[0-9]', '', str(s)))
# HACEMOS TRADUCCION DE PALABRAS y quitando CODE
df_dm['descripcion_mercancia'] = traduccion(df_dm['descripcion_mercancia'])
print('Traducción palabras')
# QUITAMOS PALABRAS DE TAMANIO 3
df_dm['descripcion_mercancia'] = df_dm['descripcion_mercancia'].map(lambda s: re.sub(r'\b\w{1,3}\b', '', str(s)))

# OBTENEMOS TOKENS
df_dm['tokens'] = df_dm.apply(lambda row: nltk.word_tokenize(row['descripcion_mercancia']), axis=1)
print('Tokens done')
# VOCABULARIO DE TOKENS
df_dm['vocabu'] = df_dm.tokens.apply(lambda x: lista_tokens(x,vocabulario))
print('Vocabulario done')
# Quitamos repeticiones de palabras
df_dm['vocabu'] = df_dm.vocabu.apply(lambda x: sorted(set(x)))
# Reemplazo de vector vacio por categoria 
df_dm['vocabu'] = df_dm.vocabu.apply(lambda x: reemplazo(x))

# Funcion para obtener capitulo a partir de tfdf
df_dm['capitulo_tfdf'] = df_dm.vocabu.apply(lambda x: get_relevance(x,
                                                                  top=1,
                                                                  id_vocabulario=id_vocabulario,
                                                                  matriz_tfidf=matriz_tfidf,
                                                                  catalogo_hs=catalogo))

print('Relevancia para capitulos')

# Algunas ediciones para obtener bien las categorias
df_dm['capitulo'].fillna(df_dm['capitulo_tfdf'], inplace=True)
df_dm['capitulo_num'] = df_dm['capitulo'].astype('int64')
# reemplazando valores que no entran en capitulos
df_dm['capitulo_num']=df_dm['capitulo_num'].replace(98,101)
df_dm['capitulo_num']=df_dm['capitulo_num'].replace(99,101)
df_dm['capitulo_num']=df_dm['capitulo_num'].replace(0,101)

# Obtención de seccion manual a partir del capitulo
df_dm['seccion'] = [obtener_seccion_manual(x) for x in df_dm.capitulo_num]
df_dm['capitulo'] = df_dm['capitulo_num'].astype('str')

# Guardando base de datos
df = df_dm.reindex(columns=['consecutivo', 'fecha_entrada_contenedor',
                           'descripcion_mercancia_original', 
                           'tokens', 'vocabu','capitulo','seccion'])

df.to_sql('mercancia', conn_db, if_exists='replace', index = False, schema='catalogo')
print('Categorizacion done, guardada en catalogo.mercancia')

toc = time.time()
duration_seconds = toc-tic

# Convert the duration to hours, minutes, and seconds
hours = int(duration_seconds // 3600)
minutes = int((duration_seconds % 3600) // 60)
seconds = int(duration_seconds % 60)

print(f"Time taken: {hours} hours, {minutes} minutes, {seconds} seconds.")




