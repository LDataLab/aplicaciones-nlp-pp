# Record Linkage

## Proyecto final individual

El objetivo de este proyecto es que **modifiques y mejores el pipeline de record linkage** a partir de análisis, experimentación e investigación.

No se trata solo de ejecutar código, sino de:
- proponer mejoras,
- probar alternativas,
- y validar si realmente funcionan mejor.

---

## Estructura del pipeline

El pipeline está organizado en 6 fases:

```
1. BLOQUEO            -> record_linkage/src/t01_bloqueo.py
   Reduce el número de pares a comparar

2. SIMILITUD          -> record_linkage/src/t02_funciones_comparacion.py
   Define métricas de comparación entre registros

3. COMPARACIONES      -> record_linkage/src/t03_comparaciones.py
   Calcula similitud para todos los pares candidatos

4. SCORING            -> record_linkage/src/t04_creacion_score.py
   Combina métricas en un score final

5. FILTROS            -> record_linkage/src/t05_scores_cercanos.py
   Selecciona los pares más prometedores

6. EMPAREJAMIENTO     -> record_linkage/src/t06_grafo.py
   Agrupa registros en componentes conectadas
```

El notebook:

```
notebooks/t10_record_linkage.ipynb
```

orquesta todo el pipeline.

---

## ¿Qué puedes modificar?

Puedes intervenir en **cualquiera de las etapas del pipeline**. Algunas ideas:

### Bloqueo
- Probar diferentes estrategias (más estrictas o más laxas)
- Evaluar cómo cambia el número de pares candidatos

### Similitud
- Probar métricas adicionales (ej. Jaro-Winkler, Levenshtein, etc.)
- Incorporar nuevas variables (edad, reglas específicas, etc.)

### Scoring
- Ajustar pesos de las métricas
- Probar diferentes combinaciones

### Filtros
- Experimentar con thresholds (`tau`)
- Cambiar `k` en vecinos cercanos

### Emparejamiento (grafos)
- Comparar métodos (DFS, BFS, DSU)
- Analizar cómo cambian las componentes

### Datos
La base original está en:

```
raw.entidades_rl
```

Puedes usarla para crear nuevas variables o reglas.

---

## Explora y analiza los resultados

No basta con correr el pipeline. Es importante **entender qué está pasando**.

Algunas sugerencias:

- Visualizar la distribución de scores
- Identificar thresholds razonables
- Comparar resultados antes vs después de tus cambios
- Analizar componentes grandes
- Detectar:
  - falsos positivos
  - falsos negativos

---

## ¿Cómo trabajar?

1. Trabaja de forma individual en una nueva rama:

```
rl_<tu_nombre>
```

2. Genera uno o más notebooks:

```
notebooks/t10_record_linkage_<tu_nombre>.ipynb
```

3. Para modificar el código:
   - crea una copia en:

```
record_linkage/src_<tu_nombre>/
```

   - o mejora funciones existentes  
   - mantén el código limpio y documentado

4. Al finalizar, crea un **merge request** hacia la rama:

```
rl
```

---

## Experimenta

- Ejecuta el pipeline múltiples veces con distintos parámetros
- Compara resultados
- Visualiza datos
- Analiza casos específicos
- Mantén tu trabajo ordenado

---

## Propón y valida mejoras

Cuando identifiques una posible mejora:

1. Implementa el cambio  
2. Explica por qué debería funcionar mejor  
3. Valida los resultados en tu notebook  
4. Compara antes vs después  

---

## Sé curioso

Este proyecto es un espacio para explorar:

- prueba combinaciones distintas  
- cuestiona los resultados  
- revisa documentación  
- documenta lo que aprendes  

No hay una única solución correcta.  
Lo importante es que **justifiques tus decisiones con evidencia**.

---

## Evaluación

Se evaluará:

1. **Calidad del código**  
   (limpio, claro, documentado)

2. **Análisis**  
   (evidencia de experimentación)

3. **Resultados**  
   (los cambios tienen sentido)

4. **Documentación**  
   (explicas qué hiciste y por qué)

5. **Historial de commits**  
   (claros, frecuentes y bien descritos)

---

## Importante

Este es un **proyecto individual**.  
El trabajo debe reflejar tus propias decisiones y análisis.

Realiza commits claros, por ejemplo:

```
git add notebooks/t10_record_linkage.ipynb record_linkage/src/t02_funciones_comparacion.py
git commit -m "Agrega métrica Jaro-Winkler para similitud de nombres"
```