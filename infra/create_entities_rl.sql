set timezone = 'America/Mexico_City';

set role several_db_rw;

DROP TABLE IF EXISTS raw.entidades_rl;

CREATE TABLE raw.entidades_rl(
	id varchar
	,nombre varchar
	,primer_apellido varchar
	,segundo_apellido varchar
	,fecha_nacimiento varchar
	,lugar_nacimiento varchar

);

