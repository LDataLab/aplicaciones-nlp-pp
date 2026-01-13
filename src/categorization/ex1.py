# Packages for consignatario clasification
from src.utils.general import get_db_conn_sql_alchemy
import pandas as pd
from collections import defaultdict

path_creds = "config/local/credentials.yaml"

conn_db = get_db_conn_sql_alchemy(path_creds)

q = """
    select 
        left_consignatario as n1,
        right_consignatario as n2
    from 
        catalogo.proceso_clasificacion_consigne_pairs
     where
         similarity >= 0.5
    """
df = pd.read_sql(q, conn_db)

print('df.shape: ',df.shape)
 # Acomoda el grafo en un diccionario con las correspondencias
# Agrupo todos los derechos en el izquierdo, y los pongo en un diccionario
graph = df.\
    groupby('n1')\
    .n2\
    .apply(list)\
    .reset_index()\
    .set_index('n1')\
    .to_dict()['n2']

print('len(graph): ',len(graph))

 # Diccionario vacío
connected_components = defaultdict(set)

def dfs(node):
    global connected_components, graph
    if node not in connected_components:
        # this is important, so neighbors won't try to traverse current node
        connected_components[node] = set()
        for next_ in graph.get(node, []):
            dfs(next_)
            # according the recursive assumption, connected_component of `next_` is also the one of `node`
            connected_components[node] = connected_components[next_]

        # all that's left is add the current node
        connected_components[node].add(node)


for node_ in graph:
    dfs(node_)

print('len(connected_components): ', len(connected_components))

unique_connected_components = set(map(tuple, connected_components.values()))

print(' len(unique_connected_components):',  len(unique_connected_components))

# To DF
matches_df = pd.DataFrame({'consigne_matches': list(unique_connected_components)})

# To list
matches_df['consigne_matches'] = matches_df.consigne_matches.apply(list)

# Adding the index for id (match)
matches_df['match'] = matches_df.index+1
matches_df = matches_df[['match', 'consigne_matches']]

# unnest the list 
matches_df = matches_df.explode(['consigne_matches'])

matches_df.to_sql('proceso_clasificacion_consigne_matches', conn_db, if_exists='replace', index = False, schema='catalogo')



print('clasificacion done')
