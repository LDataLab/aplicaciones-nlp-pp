# Tarea 1: Set up

1. Cada equipo debe crear un repositorio en GitLab.
	- Agregarme como Maintainer.
	- La estructura inicial del repo debe ser igual a la del repositorio de la clase.
	- El archivo `README.md` debe incluir los nombres de los integrantes.

2. Asegúrate de tener lo siguiente:
	- Tu archivo `.envrc` con las especificaciones adecuadas para el proyecto.
	- Tu archivo `.secrets` local (NUNCA SE SUBE AL REPOSITORIO).
		- Verfica que esté en tu `.gitignore`
	- Conexión individual a la base de datos `several_db`

3. Revisar herramientas: 
	- En la carpeta de `docs` se encuentran instrucciones de uso de aws cli. 
		- OJO: En **bastión** ya está instalado: solo deben configurar sus credenciales. 
		- Les enviaré las credenciales de forma personal a sus correos. 
	
	- Instalar `uv` de manera personal en bastión:
		```
		curl -LsSf https://astral.sh/uv/install.sh | sh
		```
		- Para instalar en otros sistemas operativos: https://docs.astral.sh/uv/getting-started/installation/


¡Saludos!
