#!/bin/bash

# Pipeline de descarga de datos

# 2. Necesitamos crear primero la tabla antes de poblarla
psql -c "\i infra/create_entities_rl.sql"

# 3. Poblamos los datos con la base de datos descargada
psql -c "\copy raw.entidades_rl from data/entidades.csv with csv header delimiter ',';" 




