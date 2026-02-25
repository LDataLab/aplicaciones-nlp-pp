import pandas as pd
import numpy as np

# Función de limpieza de texto definida en el módulo de preprocesamiento
from src.preprocesamiento.t02_preprocesamiento import *

from sqlalchemy import create_engine
conn = create_engine("postgresql+psycopg://")

print('Descarga la base')

# --- Archivos originales descargados desde S3 (bash)
# aws s3 cp s3://egobiernoytp-nlp/catalogos/HS_2002_20211012_022658.csv data/
# aws s3 cp s3://egobiernoytp-nlp/catalogos/HS_2002_20211012_022735.csv data/

# --- Crear schema de catalogos (psql)
# set role several_db_rw;
# create schema catalogos; 

# 1. Cargar archivos HS
hs5 = pd.read_csv('data/HS_2002_20211012_022735.csv')
hs3 = pd.read_csv('data/HS_2002_20211012_022658.csv')

# 2. Crear variable "capitulo"
#    Se obtiene a partir de Parent.1
hs5['capitulo'] = (round(hs5['Parent.1']*0.01,0))
hs5['capitulo']=hs5['capitulo'].astype('int32')

# 3. Crear tabla de clasificación sección-capítulo
clasificacion = hs3[['Parent.1','Code.1']]
clasificacion = clasificacion.rename(columns = {'Parent.1':'seccion','Code.1':'capitulo'})

# 4. Hacer merge para asociar textos con sección y capítulo
texto_seccion = hs5.merge(clasificacion, on='capitulo')
texto_class_seccion=texto_seccion[['Self-explanatory texts','seccion','capitulo']]
texto_class_seccion = texto_class_seccion.rename(columns=
                                                 {'Self-explanatory texts':
                                                  'text'})

# 5. Eliminar valores nulos
catalogo = texto_class_seccion.dropna().copy()

# 6. Limpieza de texto
meanlesswords = ['excl','noh']
catalogo.loc[:, 'text'] = limpieza_texto(catalogo, 'text', meanlesswords)
catalogo = catalogo.reset_index(drop=True)

# 7. Agregar categoría auxiliar "none category"
nueva_fila = pd.DataFrame([{
    'text': 'none category',
    'seccion': '101',
    'capitulo': '101'
}])

catalogo = pd.concat([catalogo, nueva_fila], ignore_index=True)

# Normalizar sección a minúsculas cuando sea string
catalogo.loc[:, 'seccion'] = catalogo['seccion'].apply(lambda s: s.lower() if isinstance(s, str) else s)

# 8. Agrupar por capítulo y sección
#    Se concatenan todos los textos del mismo capítulo
clean_hs_catalogo = (
    catalogo[['seccion','capitulo','text']]
    .groupby(['capitulo','seccion'])['text']
        .apply(lambda x: ' '.join(x)).reset_index())

# 9. Guardar resultado en base de datos
clean_hs_catalogo.to_sql('hs', conn, if_exists='replace', index = False, schema='catalogos')

print('Base colocada en catalogos.hs.\n Falta cambiar el role del usuario en la base: \n alter table  catalogos.hs owner to several_db_rw;')