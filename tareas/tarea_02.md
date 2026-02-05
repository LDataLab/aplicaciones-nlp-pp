# Tarea 2
## Adquisición y preprocesamiento

El objetivo es construir un pipeline reproducible para adquirir, explorar y preprocesar dos bases históricas disponibles en:

```
s3://egobiernoytp-nlp/
```

### Datos: 

- Alimentos: carpeta `alimentos/` (2 archivos .csv) [Contexto de la base](https://ensanut.insp.mx/encuestas/ensanutcontinua2022/descargas.php)
- Restaurantes: carpeta `restaurantes/` (1 archivo .csv) [Contexto de la base](https://data.cityofnewyork.us/Health/DOHMH-New-York-City-Restaurant-Inspection-Results/43nn-pn8j/about_data)
	
	- Revisen con: `aws s3 ls`

### Entregables

En su repositorio, tienen que **elegir una base** y hacer los siguientes puntos. 

1. Código de descarga (bash o python) que:
	- Liste el contenido del bucket y descargue los .csv a una carpeta local (ej. data/raw/).
	- Sea reproducible (comandos claros o script ejecutable).

2. Exploración inicial (bash o python) para cada base:
	- Nombres de columnas.
	- Número de filas y columnas.
	- Ejemplos de registros (primeras 5–10 filas).

3. Preprocesamiento de texto (python)
	- Definan la(s) columna(s) textual(es) que van a usar.
	- Apliquen pasos de limpieza y preprocesamiento (ej. minúsculas, manejo de acentos, signos, espacios, stopwords, tokenización, etc.).
	- Cada paso debe estar justificado: qué problema resuelve y por qué lo aplican.

4. Métricas exploratorias en 3 momentos

- Reporten métricas:
	- Antes del preprocesamiento
	- Después de limpieza básica
	- Después del preprocesamiento final

- Métricas a revisar:
	- Tamaño del corpus
	- Longitud promedio del texto
	- Tamaño del vocabulario
	- Frecuencia de tokens
	- Hay texto vacíos? Muy cortos? Muy largos? 
	- Sean curiosos

5. En su README.md debe de venir:
	- Instrucciones para reproducir los puntos antes mencionados.
		- Ya sea sí es en bash o un notebook
	- Qué archivos revisar y dónde están los resultados.
	- Descripción de qué decisiones importantes tomaron.



### Criterios de evaluación (guía)

- Todo se hace en sus repositorios y se entrega de nuevo solo el link
- Reproducibilidad del pipeline (incluso las partes con notebooks)
- Exploración correcta y completa
- Preprocesamiento con justificación
- Métricas comparables en los 3 momentos
- Orden y claridad del repositorio

:)
