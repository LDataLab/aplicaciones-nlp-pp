from src.utils.general import get_db_conn_sql_alchemy
from sqlalchemy import create_engine

import pandas as pd
from collections import defaultdict
import Levenshtein

import nltk
from nltk.corpus import names

import requests
import zipfile
from io import BytesIO
from Levenshtein import distance

#------------------------------------------------------------------------------------

# cargar credenciales de POSTGRESQL
conn_db = create_engine("postgresql+psycopg2://")

# obtener catálogo
q = """
    select
        *
    from
        catalogo.consignatarios;cd 
"""

# cargar catálogo en data frame
unique_df = pd.read_sql(q, conn_db)

#------------------------------------------------------------------------------------

# obtener listado de nombres propios y removerlos del catálogo
# NLTK
nltk.download('names')
all_names = set(names.words('male.txt')).union(set(names.words('female.txt')))

# Nombres recién nacidos EUA
try:
    baby_names_url = "https://www.ssa.gov/oact/babynames/names.zip"
    response = requests.get(baby_names_url)
    
    if response.status_code == 200:
        # Extraer nombres de archivos zip
        with zipfile.ZipFile(BytesIO(response.content)) as zip_ref:
            for file_name in zip_ref.namelist():
                if file_name.endswith('.txt') and 'yob' in file_name:
                    with zip_ref.open(file_name) as file:
                        df = pd.read_csv(file, header=None, names=['name', 'gender', 'count'])
                        all_names.update(set(name.lower() for name in df['name']))
    
    # Nombres de censo poblacional EUA
    surnames_url = "https://www2.census.gov/topics/genealogy/2010surnames/names.zip"
    response = requests.get(surnames_url)

    if response.status_code == 200:
        # Extraer nombres de archivos zip
        with zipfile.ZipFile(BytesIO(response.content)) as zip_ref:
            for file_name in zip_ref.namelist():
                if file_name.endswith('.csv') or file_name.endswith('.txt'):
                    with zip_ref.open(file_name) as file:
                        try:
                            df = pd.read_csv(file)
                            name_col = [col for col in df.columns if 'name' in col.lower()][0]
                            all_names.update(set(name.lower() for name in df[name_col]))
                        except:
                            file.seek(0)
                            content = file.read().decode('utf-8')
                            lines = content.splitlines()
                            all_names.update(set(line.split(',')[0].lower() for line in lines if ',' in line))
    
    print(f"Nombres en la lista: {len(all_names)}")
    
except Exception as e:
    print(f"Error: {e}")

# Todos los nombres a minúsculas
all_names_lower = set(name.lower() for name in all_names) 

#------------------------------------------------------------------------------------

# Remover nombres propios de la lista que coincidan con nombre de consignatarios más relevantes (de acuerdo al número de contenedores)
quitar = ['tetra', 'pak', 'audi', 'nestle', 'hillebrand', 'bimbo', 'kuehne', 'nagel', 'schenker', 'savino', 'bene', 'hellmann', 'michelin',
         'pirelli', 'henco', 'mondi', 'driveline', 'homs', 'pallets', 'ferrero', 'goodyear', 'nissan', 'mission', 'procter', 'hennes']
all_names = [name for name in all_names if name.lower() not in [q.lower() for q in quitar]]

len(all_names)

# Remover nombres propios de la columna de consignatario
def filter_company_names(company_names, ignore_list):
    ignore_list = set(map(lambda x: x.lower(), ignore_list))
    
    def process_name(name):
        words = name.split()

        # Remover nombres de la lista "quitar"
        filtered_words = [word for word in words if word.lower() not in ignore_list]

        return ' '.join(filtered_words)
    
    return company_names.apply(process_name)

#------------------------------------------------------------------------------------

# Crear nueva clasificacion con similarity 0.5
# Crear diccionario para guardar clasificaciones
classifications = {}
next_class_id = 0

# Obtener nombres únicos
unique_names = unique_df['consignatario_sin_nombres'].dropna().unique()

# Clasificar cada nombre
for name in unique_names:
    # Omitir si ya se ha clasificado
    if name in classifications:
        continue
        
    # Asignar un número diferente a cada nombre
    classifications[name] = next_class_id
    
    # Agrupar de acuerdo a similitud entre nombres
    for other_name in unique_names:
        if other_name not in classifications:
            # Calcular similarity a 0.5
            similarity = 1 - (distance(name, other_name) / max(len(name), len(other_name)))
            if similarity >= 0.5:
                classifications[other_name] = next_class_id
    
    next_class_id += 1

# Colocar nueva clasificación por entity_id
unique_df['nueva_clasificacion'] = unique_df['consignatario_sin_nombres'].map(classifications)

# En clasificación, colocar NaN como 0
unique_df['clasificacion'] = unique_df['clasificacion'].fillna(0).astype('int64')

# Eliminar columnas con nombres
consignatarios_clasificacion = unique_df.drop(['consignatario','consignatario_original', 'consignatario_sin_nombres'], axis=1)

# Crear archivo csv
consignatarios_clasificacion.to_csv('../docs/consignatarios_clasificacion/consignatarios_clasificacion.csv', index=False)
