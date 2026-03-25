# Record Linkage Pipeline

Este repositorio contiene una implementación modular de un pipeline de **record linkage** (vinculación de registros) en:

- SQL: ejecución paso a paso  
- Python: ejecución completa mediante un script orquestador  

El objetivo es entender el proceso completo: desde datos crudos hasta la identificación de posibles entidades duplicadas.

---

## Idea general

El pipeline sigue esta lógica:

1. Reducir comparaciones (bloqueo)  
2. Comparar registros (similitudes)  
3. Asignar un score  
4. Filtrar conexiones fuertes  
5. Construir un grafo  
6. Encontrar componentes conectadas  

Cada componente conectada representa un grupo de registros que podrían referirse a la misma entidad.

---

## Estructura del proyecto


```
sql/
t01_bloqueo.sql
t02_funciones_comparacion.sql
t03_comparaciones.sql
t04_creacion_score.sql
t05_scores_cercanos.sql
t06_grafo.sql

src/
t01_bloqueo.py
t02_funciones_comparacion.py
t03_comparaciones.py
t04_creacion_score.py
t05_scores_cercanos.py
t06_grafo.py
run_pipeline.py
```



---

## Pipeline (alto nivel)

| Paso | Descripción | Output principal |
|------|------------|----------------|
| 1 | Bloqueo | blocking_base, blocking_candidate_pairs |
| 2 | Comparaciones | comparison_features |
| 3 | Score | match_scores |
| 4 | Filtrado | filtered_edges |
| 5 | Grafo | entity_members, entity_components |

---

## Uso en SQL

En SQL se recomienda ejecutar cada archivo por separado.

### Orden sugerido

```
t02_funciones_comparacion.sql
t01_bloqueo.sql
t03_comparaciones.sql
t04_creacion_score.sql
t05_scores_cercanos.sql
t06_grafo.sql
```


### Por qué paso a paso

- Permite validar resultados intermedios  
- Facilita debugging  
- Hace visible la lógica del pipeline  

---

## Uso en Python

Para correr todo el pipeline:

```
python run_pipeline.py
```


O desde otro script o notebook:

```
from run_pipeline import run_record_linkage_pipeline

results = run_record_linkage_pipeline(df_involved, k=3, tau=0.95)
```


---

## Input esperado

El pipeline requiere un DataFrame con las siguientes columnas:

```
name
first_surname
second_surname
gender
age
capture_date
```


Ejemplo:

```
import pandas as pd

df = pd.DataFrame([
{
"name": "Ana",
"first_surname": "López",
"second_surname": "Pérez",
"gender": "F",
"age": 30,
"capture_date": "2024-01-15",
}
])
```


---

## Outputs principales

El pipeline regresa un diccionario con:


```
{
"blocking_base": ...,
"blocking_candidate_pairs": ...,
"comparison_features": ...,
"match_scores": ...,
"filtered_edges": ...,
"entity_members": ...,
"entity_components": ...
}
```


### Interpretación

- match_scores: similitud entre pares  
- filtered_edges: conexiones confiables  
- entity_members: pertenencia a grupo  
- entity_components: grupos finales  

---

## Parámetros clave

### k

Número máximo de vecinos por nodo:


```
k=3

```


### tau

Umbral mínimo de score:


```
tau = 0.95
```


---

## Lógica del pipeline

```
Datos originales
↓
Bloqueo
↓
Pares candidatos
↓
Comparaciones
↓
Score
↓
Filtrado (top-k + umbral)
↓
Grafo
↓
Componentes conectadas
↓
Grupos de registros
```


---

## Notas

- El score no es universal  
- Los pesos dependen del problema  
- Este pipeline es intencionalmente simple y transparente  
- En un caso real se recomienda:
  - validación manual  
  - datos etiquetados  
  - ajuste de umbrales  

---

## Resultado final

El pipeline transforma registros individuales en:

grupos de registros que probablemente representan la misma entidad




