from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
import time

from src.preprocesamiento.t02_preprocesamiento import *
from src.categorization.t02_utils_categorizacion import *

from sqlalchemy import create_engine
conn = create_engine("postgresql+psycopg://")

tic = time.time()

# CATALOGO HS
q = """
     select * from catalogos.hs
    """
catalogo = pd.read_sql(q, conn_db)


# ALGUNAS EDICIONES PARA COMODIDAD 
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
    select * from raw.dm
    """
df_dm = pd.read_sql(q, conn_db)
print('Base de datos leida')

# PREPROCESAMIENTO DE TEXTO
df_dm['descripcion_clean'] = limpieza_texto(df_dm,'descripcion_mercancia',meaningless_descripcion_mercancia)
print('Limpieza done')
# BUSQUEDA DE CAPITULOS CON REGEX
df_dm['capitulo_rgx'] = obtener_capitulo_manual(df_dm,'descripcion_clean')
print('Busqueda capitulos manual')
# QUITAMOS NUMEROS
df_dm['descripcion_clean'] = df_dm['descripcion_clean'].map(lambda s: re.sub(r'[0-9]', '', str(s)))
# HACEMOS TRADUCCION DE PALABRAS y quitando CODE
df_dm['descripcion_clean'] = traduccion(df_dm['descripcion_clean'])
print('Traducción palabras')
# QUITAMOS PALABRAS DE TAMANIO 3
df_dm['descripcion_clean'] = df_dm['descripcion_clean'].map(lambda s: re.sub(r'\b\w{1,3}\b', '', str(s)))

# OBTENEMOS TOKENS
df_dm['tokens'] = df_dm.apply(lambda row: nltk.word_tokenize(row['descripcion_clean']), axis=1)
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
df_dm['capitulo'] = df_dm['capitulo_rgx']
df_dm['capitulo'] = df_dm['capitulo'].fillna(df_dm['capitulo_tfdf'])

# Asegurar que sea numérico antes de convertir
df_dm['capitulo_num'] = pd.to_numeric(df_dm['capitulo'],errors='coerce').astype('int64')

# Reemplazar valores fuera de capítulo
df_dm['capitulo_num'] = df_dm['capitulo_num'].replace({98: 101, 99: 101, 0: 101})

# Obtención de seccion manual a partir del capitulo
df_dm['seccion'] = df_dm['capitulo_num'].apply(obtener_seccion_manual)

# Convertir capítulo final a string
df_dm['capitulo'] = df_dm['capitulo_num'].astype(str)

# Guardando base de datos
df = df_dm.reindex(columns=['descripcion','descripcion_clean','tokens', 'vocabu','capitulo','seccion'])

df.to_sql('clasificacion_dm', conn_db, if_exists='replace', index = False, schema='catalogo')
print('Categorizacion done, guardada en catalogo.clasificacion_dm \n alter table  catalogos.clasificacion_dm owner to several_db_rw;')

toc = time.time()
duration_seconds = toc-tic

# Convert the duration to hours, minutes, and seconds
hours = int(duration_seconds // 3600)
minutes = int((duration_seconds % 3600) // 60)
seconds = int(duration_seconds % 60)

print(f"Time taken: {hours} hours, {minutes} minutes, {seconds} seconds.")




