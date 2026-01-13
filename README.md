![](imgs/egytp_logo.jpg)

# Aplicaciones de procesamiento del lenguaje natural en políticas públicas

**Por Elena Villalobos Nolasco**

- Otoño 2025.

## Generalidades de la clase: 

- Se impartirá de manera presencial en Mixcoac.
- Horario: 18:30 a 21:00.
	- Break de 19:40 a 19:50.
    - Salón 2.4.
	- Las clases se repartirán entre teóría y práctica, pero será una clase principalmente práctica.
- Todo el contenido del curso se mostrará en este repositorio.
- Las tareas se entregarán y calificarán en **canvas** pero se desarrollarán en el repositorio.
- Necesitas una computadora para la clase, no tablet. 

## Temario general

1. Introducción al procesamiento del lenguaje natural (NLP).
2. Preprocesamiento de texto
3. Modelado de texto básico
4. Embeddings 
5. Modelado de texto avanzado
6. Análisis de sentimientos y resumen automático
7. Categorización/clasificación de texto
8. Técnicas avanzadas de NLP 
9. Linkeo de entidades
10. Implicaciones éticas

## Calendario

| Clase | Tema                                          | Fecha            | Sede     |
| ----- | --------------------------------------------- | ---------------- | -------- |
| 01    | Introducción a NLP                            | [2026-01-14 Wed] | Mixcoac  |
| 02    | Preprocesamiento de texto                     | [2026-01-21 Wed] | Mixcoac  |
| 03    | Modelado de texto básico                      | [2026-01-28 Wed] | Mixcoac  |
| 04    | Embeddings                                    | [2026-02-04 Wed] | Mixcoac  |
| 05    | Modelado de texto avanzado                    | [2026-02-11 Wed] | Mixcoac  |
| 06    | Análisis de sentimientos y resumen automático | [2026-02-18 Wed] | Mixcoac  |
| 07    | Midterm evaluation                            | [2026-02-25 Wed] | Mixcoac  |
| 08    | Categorización/clasificación de texto         | [2026-03-04 Wed] | Mixcoac  |
| 09    | Técnicas avanzadas de NLP                     | [2026-03-11 Wed] | Mixcoac  |
| 10    | Linkeo de entidades                           | [2026-03-18 Wed] | Mixcoac  |
| 11    | Implicaciones éticas                          | [2026-03-25 Wed] | Mixcoac  |
| 12    | Evaluación final                              | [2026-04-08 Wed] | Mixcoac  |


## Políticas de la clase

- Enfoque muy práctico.
- Suposición de que quieres aprender:
	- Asistencia importante.
	- Si necesitas faltar avisar con anticipación y hacerte responsable de revisar el material visto.
	- **NO** se grabarán las clases.

- **NO** se permite el uso de teléfonos durante la clase.

- **NO SE CALIFICARÁN TAREAS EXTEMPORÁNEAS**


### Política de uso de modelos de lenguaje (LLMs) en la clase

Con el objetivo de fomentar habilidades de resolución de problemas, pensamiento crítico y lectura técnica, 
el uso de modelos de lenguaje (LLMs) como ChatGPT, Claude, Gemini, Copilot, entre otros, estará 
regulado bajo las siguientes pautas:

1. **NO** esta permitido durante el horario de clase.

2. Uso para propósitos de la clase fuera del horario de clase:
    - Antes de ir al uso de LLMs considera lo siguiente: 
        - Revisar documentación oficial.
        - Consultar recursos previamente compartidos (ej. notas del curso, cheatsheets, manuales, foros recomendados).
        - Si es para resolver un error de programación:
            - Revisar sintaxis detalladamente. 
            - **Leer detalladamente los errores o resultados que arrojen los programas.**
        - Hacer preguntas en clase o discutir con compañeros.

    - En caso de utilizar LLMs para resolver preguntas, errores o apoyo con tareas, el estudiante debe de escribir 
    y entregar el prompt exacto utilizado. 
        - El prompt debe ser planteado de manera crítica y una vez realizado el paso anterior.
        - Se deben evitar prompts genéricos del tipo “hazme el código de…” o “resuélveme esto”, y preferir en su lugar:
            - “¿Por qué este error aparece si estoy usando tal librería?”
            - “¿Cuál es la diferencia entre estos dos métodos?”
            - “¿Qué significa este mensaje en la documentación de pandas?”

3. Documentación del uso:

    - En cualquier entrega (scripts, notebooks, reportes) donde se haya consultado un LLM:
    - Se debe incluir al final una sección titulada “Consultas realizadas con LLMs” que contenga:
    - El prompt exacto usado.
    - Un resumen breve de la respuesta y cómo fue utilizada (o descartada)
    - Ejemplo: 
        - **Prompt:** Estoy limpiando nombres para un proceso de record linkage en Python, y ya normalicé mayúsculas y tildes. 
        Estoy utilizando `SequenceMatcher` para comparar nombres, pero me está fallando cuando hay diferencias menores como 
        un segundo nombre adicional. ¿Hay una mejor métrica que considere esto y que esté disponible en alguna librería estándar?
        - **Respuesta:** El LLM sugirió que `SequenceMatcher` no es la mejor opción para comparar nombres con estructuras distintas
         y que en estos casos es mejor usar `Jaro-Winkler` o `SoftTF-IDF`, ya que son más tolerantes a errores de inserción y 
         transposición. También sugirió usar `jellyfish` o `textdistance` como librerías de Python que implementan estas métricas.
        - **Uso:** Probé con `jellyfish.jaro_winkler_similarity()` y obtuve mejores resultados en pares con nombres compuestos.


4. Evaluación y ética: 
    - El uso no transparente de LLMs será considerado una falta a la honestidad académica.
    - El propósito de esta política no es prohibir herramientas, sino fomentar su uso ético, consciente y crítico.

## Evaluación

| Concepto                  | Porcentaje
| ------------------------  | ----------
| Tareas                    |  60
| Evaluación intermedia     |  20 
| Evaluación final          |  20


## Repositorio

- Las presentaciones para el curso están la carpeta de `slides`.
- La estructura de este repo es parte de lo que se enseña en este curso.


## Contacto
- villalobos_elena@tec.mx

## Office-hours
- A petición a mi correo 


### Referencias 
- Patel, A. A., & Arasanipalai, A. U. (2021). Applied natural language processing in the enterprise. " O'Reilly Media, Inc.".
- Vajjala, S., Majumder, B., Gupta, A., & Surana, H. (2020). Practical natural language processing: a comprehensive guide to building real-world NLP systems. O'Reilly Media.
- Jurafsky, D., & Martin, J. H. (2024) Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition.
- Lane, H., & Dyshel, M. (2025). Natural language processing in action. Simon and Schuster.
- Bird, S., Klein, E., & Loper, E. (2009). Natural language processing with Python: analyzing text with the natural language toolkit. " O'Reilly Media, Inc.".
- Sri, M. (2021). Practical natural language processing with Python: With case studies from industries using text data at scale. Apress.

