#!/bin/bash


curl -L \
  "https://data.cityofnewyork.us/api/v3/views/43nn-pn8j/query.csv?pageNumber=1&pageSize=2000&app_token=${APITOKEN}" \
  -o data/restaurant_inspections.csv

