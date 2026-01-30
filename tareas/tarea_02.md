# Tarea 2
## Adquisición y preprocesamiento

El objetivo es construir un pipeline reproducible para adquirir, explorar y preprocesar dos bases históricas disponibles en:

```
s3://egobiernoytp-nlp/
```

### Datos: 

- Alimentos: carpeta `alimentos/` (2 archivos .csv)
- Restaurantes: carpeta `restaurantes/` (1 archivo .csv)
	
	- Revisen con: `aws s3 ls`

### Entregables

1. Código de descarga (bash o python) que:
	- Liste el contenido del bucket y descargue los .csv a una carpeta local (ej. data/raw/).
	- Sea reproducible (comandos claros o script ejecutable).

2. Exploración inicial (bash o python) para cada base:
	- Nombres de columnas.
	- Número de filas y columnas.
	- Ejemplos de registros (primeras 5–10 filas).

3. Preprocesamiento de texto
	- Definan la(s) columna(s) textual(es) que van a usar.
	- Apliquen pasos de limpieza y preprocesamiento (ej. minúsculas, manejo de acentos, signos, espacios, stopwords, tokenización, etc.).
	- Cada paso debe estar justificado: qué problema resuelve y por qué lo aplican.

4. Métricas exploratorias en 3 momentos

- Reporten métricas:
	- Antes del preprocesamiento
	- Después de limpieza básica
	- Después del preprocesamiento final

- Métricas mínimas sugeridas:
	- Tamaño del corpus
	- Longitud promedio del texto
	- Tamaño del vocabulario
	- Frecuencia de tokens
	- Hay texto vacíos? Muy cortos? Muy largos? 

5. README.md
	- Instrucciones para reproducir (cómo correr descarga + notebook/script).
	- Qué archivos revisar y dónde están los resultados.
	- Qué decisiones importantes tomaron (1–2 párrafos).

### Recomendación de estructura

- data/raw/ (descarga)
- data/processed/ (salidas limpias)
- notebooks/ o src/ (código)
- README.md


### Criterios de evaluación (guía)

- Todo se hace en su repositorio
- Reproducibilidad del pipeline (incluso si es con notebook)
- Exploración correcta y completa
- Preprocesamiento con justificación
- Métricas comparables en los 3 momentos
- Orden y claridad del repositorio

