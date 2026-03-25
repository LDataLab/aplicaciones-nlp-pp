# Record Linkage: guía de ejecución

Este material muestra un pipeline básico de **record linkage** con dos opciones:

- **SQL**: recomendable correrlo por pasos separados
- **Python**: se puede correr de principio a fin en un solo script

La base de datos de trabajo se llama `several_db`. Por ahora puede estar vacía; la idea es dejar listo el código y después cargar una base para practicar.

---

## Estructura general del pipeline

El pipeline sigue estos pasos:

1. **Bloqueo**
   - Construir una tabla base limpia
   - Generar pares candidatos dentro de cada bloque

2. **Comparación**
   - Calcular similitudes entre nombres
   - Comparar género
   - Aproximar fecha de nacimiento a partir de edad y fecha de captura
   - Comparar fechas aproximadas de nacimiento

3. **Score**
   - Construir un score final por par candidato

4. **Filtrado de aristas**
   - Conservar solo pares con score alto
   - Mantener top-k vecinos por nodo
   - Conservar solo aristas mutuas

5. **Componentes conectadas**
   - Construir el grafo final
   - Identificar grupos de registros conectados

---

## Recomendación para SQL

En SQL es preferible correr cada paso por separado para poder:

- revisar resultados intermedios
- validar que las tablas se ven bien
- ajustar umbrales
- depurar fácilmente

### Orden sugerido en SQL

1. Crear funciones auxiliares
   - limpieza de texto
   - comparaciones

2. Crear tabla base para bloqueo
   - `rl.blocking_base`

3. Crear pares candidatos
   - `rl.blocking_candidate_pairs`

4. Crear variables de comparación
   - `rl.comparison_features`

5. Crear score final
   - `rl.match_scores`

6. Filtrar aristas
   - `rl.filtered_edges`

7. Encontrar componentes conectadas
   - `rl.entity_members`
   - `rl.entity_components`

---

## Recomendación para Python

En Python sí conviene correr todo como un solo pipeline, porque:

- el código queda más compacto
- ayuda a ver la lógica completa
- es útil para practicar fuera de SQL
- permite probar con un DataFrame pequeño

---

## Insumos esperados

El pipeline en Python espera un `DataFrame` con estas columnas:

- `name`
- `first_surname`
- `second_surname`
- `gender`
- `age`
- `capture_date`

Ejemplo:

| name | first_surname | second_surname | gender | age | capture_date |
|------|---------------|----------------|--------|-----|--------------|
| Ana  | López         | Pérez          | F      | 30  | 2024-01-15   |
| Anna | Lopez         | Perez          | F      | 31  | 2024-01-15   |

---

## Salidas principales del pipeline

### 1. `blocking_base`
Tabla limpia para bloqueo.

### 2. `blocking_candidate_pairs`
Pares candidatos generados por bloqueo.

### 3. `comparison_features`
Variables de comparación por par.

Columnas principales:

- `left_person_id`
- `right_person_id`
- `name_trigram_score`
- `name_levenshtein_score`
- `gender_match`
- `birth_date_difference`

### 4. `match_scores`
Score final por par.

Columnas:

- `left_person_id`
- `right_person_id`
- `match_score`

### 5. `filtered_edges`
Aristas filtradas del grafo.

Columnas:

- `node_left`
- `node_right`
- `match_score`

### 6. `entity_members`
Membresía de cada nodo a una componente.

Columnas:

- `component_id`
- `person_id`

### 7. `entity_components`
Resumen de componentes conectadas.

Columnas:

- `component_id`
- `component_size`
- `component_members`

---

## Parámetros importantes

### `k`
Número máximo de vecinos que se conservan por nodo después del score.

Ejemplo:
- `k = 3`

### `tau`
Umbral mínimo de score para conservar una arista.

Ejemplo:
- `tau = 0.95`

Estos parámetros dependen del problema y pueden ajustarse.

---

## Cómo correr el script de Python

Guardar el archivo como, por ejemplo:

```bash
python record_linkage_pipeline.py
```

Si se quiere usar desde otro notebook o script:

```
from record_linkage_pipeline import run_record_linkage_pipeline
```


y luego

```
results = run_record_linkage_pipeline(df_involved, k=3, tau=0.95)
```

Objeto de salida de Python:

La función principal regresa un diccionario con:

- blocking_base
- blocking_candidate_pairs
- comparison_features
- match_scores
- filtered_edges
- entity_members
- entity_components


Ejemplo:

```
results = run_record_linkage_pipeline(df_involved)

results["entity_components"].head()
```
