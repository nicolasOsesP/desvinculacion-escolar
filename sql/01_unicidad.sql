/*
    1.- contar filas y comparar con mruns
*/

-- Contar la cantidad total de filas y la cantidad de mrun distintos de la tabla metriculas 2024
-- total filas: 3.582.943 registros
-- total mruns: 3.582.943 registros
-- diferencia: 0 registros
-- Conclusión: la matricula es unica, la tabla posee un registro por estudiante
select 
  count(*) as filas_totales_matricula, 
  count(distinct MRUN) as mrun_distintos_matricula
from `educacion_raw.matricula_2024`;


-- Contar la cantidad total de filas y la cantidad de mrun distintos de la tabla rendimiento 2023
-- total filas: 3.584.330 registros
-- total mruns: 3.356.854 registros
-- diferencia: 227.476 registros
-- Conclusión: en rendimiento hay 227.476 filas de más (6,3%).
select 
  count(*) as filas_totales_rendimiento, 
  count(distinct MRUN) as mrun_distintos_rendimiento
from `educacion_raw.rendimiento_2023`;

/*
    2.- contar mruns que sean nulos.

    conclusión: no hay MRUN nulos en ninguna de las dos tablas. Entonces la diferencia de 227.476 filas se explica completa por estudiantes repetidos.
*/

-- contar cuantas filas no poseen un mrun asociado en la tabla matricula 2024
-- total filas sin mrun: 0
-- Conclusión: Todos los registros poseen un mrun asociado
select 
  countif(mrun is null) as mrun_null_matricula
from `educacion_raw.matricula_2024`;


-- contar cuantas filas no poseen un mrun asociado en la tabla rendimiento 2023
-- total filas sin mrun: 0
-- Conclusión: Todos los registros poseen un mrun asociado
select 
  countif(mrun is null) as mrun_null_rendimiento
from `educacion_raw.rendimiento_2023`;

/*
    3.- Conteo y analisis de los estudiantes repetidos
*/

-- Contar la cantidad de estudiantes que aparecen más de una vez en la tabla rendimiento 2023
-- Cantidad de estudiantes: 206.851
-- Conclusión: hay 206.851 estudiantes que aparecen más de 1 vez, pero hay 227.476 filas que se repiten. 
-- Hay una diferencia de 20.625 registros.
-- Podriamos concluir que hay 20.625 estudiantes que aparecen más de 2 veces (9,1%).
with repeticiones as (
  select 
    MRUN as mrun, count(MRUN) as conteo_mrun
  from `educacion_raw.rendimiento_2023`
  group by MRUN
)
select count(mrun) as cantidad_estudiantes_repetidos
from repeticiones
where conteo_mrun > 1


-- Contar cuantas veces se repite cada mrun en la tabla rendimiento 2023
-- Max apariciones: 11
-- Conclusión: encontramos un caso que podriamos considerar anomalo, de un mrun que se repite 11 veces,
-- además hay 4 mrun que se repiten 10 veces.
with repeticiones as (
  select 
    MRUN as mrun, count(MRUN) as conteo_mrun
  from `educacion_raw.rendimiento_2023`
  group by MRUN
)
select *
from repeticiones
where conteo_mrun > 1
order by conteo_mrun desc;


-- Contar la cantidad de estudiantes que aparecen n veces en la tabla rendimiento 2023
-- Conclusión: corroboramos la cantidad de estudiantes que hay cada n veces de repeticion
with repeticiones as (
  select 
    MRUN as mrun, count(MRUN) as conteo_mrun
  from `educacion_raw.rendimiento_2023`
  group by MRUN
)
select conteo_mrun, count(*) as estudiantes
from repeticiones
group by conteo_mrun
order by conteo_mrun;


-- caso extremo de 11 apariciones, cod_ense: 110, cod_ense2: 2, cod_grado: 6
-- el registro pertenece a la educacion basica de niños en 6to basico
-- sit_fin_r: P (promovido) en un recinto educativo y luego 10 recintos aparecen en T (trasladado)
-- ningun RBD se repite
select * from `educacion_raw.rendimiento_2023` where MRUN = '1042758';

/*
    4.- Conteo y analisis de estudiantes por situacion 
*/

-- Contar filas por combinación de estudiante y situación
-- La suma de conteo_mrun × estudiantes en todas las filas, da 3.584.330, exactamente el total de la tabla.
-- Las filas T explican casi toda la diferencia. 
-- Sumando solo las T: 10 + 36 + 80 + 91 + 156 + 240 + 736 + 4.857 + 32.592 + 188.560 = 227.358. 
-- La diferencia que buscábamos era 227.476, y faltan 118.
-- Conclusión: 227.358 + 118 = 227.476. 
-- Hipotesis: cada estudiante tiene exactamente una fila "real" (P, R, Y o vacía), y cada traslado agrega una fila T. 
-- La única excepción son 118 estudiantes promovidos dos veces.
-- 1.835 estudiantes tienen SIT_FIN_R = ' ', un espacio, no NULL. Es el "en blanco: sin información" que indica el PDF
with repeticiones as (
  select 
    MRUN as mrun, count(MRUN) as conteo_mrun, SIT_FIN_R as situacion
  from `educacion_raw.rendimiento_2023`
  group by MRUN, SIT_FIN_R
)
select conteo_mrun, situacion, count(*) as estudiantes
from repeticiones
group by conteo_mrun, situacion
order by conteo_mrun desc;


-- Contar cuantos estudiantes poseen solo una fila distintas a T (traslados) una fila por MRUN, la que tiene SIT_FIN_R != 'T'
-- 1 filas: 3.356.736
-- 2 filas: 118
-- No hay ningún estudiante con 0 filas reales, y 3.356.736 + 118 = 3.356.854, exactamente el total de MRUN distintos.
with por_estudiante as (
  select MRUN, countif(SIT_FIN_R != 'T') as filas_reales
  from `educacion_raw.rendimiento_2023`
  group by MRUN
)
select filas_reales, count(*) as estudiantes
from por_estudiante
group by filas_reales
order by filas_reales;


-- contar la cantidad de T, P, R, Y; cuando el mrun aparezca más de 1 vez
-- T: 227.358
-- P: 186.621
-- R:  12.087
-- Y:   8.261
-- entre los repetidos no hay ningún vacío (' '), así que los 1.835 sin información son todos estudiantes que aparecen una sola vez.
with repetidos as (
  select MRUN
  from `educacion_raw.rendimiento_2023`
  group by MRUN
  having count(*) > 1
)
select SIT_FIN_R, count(*) as filas
from `educacion_raw.rendimiento_2023`
where MRUN in (select MRUN from repetidos)
group by SIT_FIN_R
order by filas desc;


-- Contar la cantidad de estudiantes trasladados que fueron retirados o reprobados
-- total: 206.851
-- retirados: 8.261
-- reprodados: 12087
-- ratio_retirados: 3.99%
-- ratio_reprobados: 5.84%
with es_trasladado as (
  select 
    MRUN
  from `educacion_raw.rendimiento_2023`
  group by MRUN
  having count(*) > 1
)
select 
  count(distinct MRUN) as total_estudiantes,
  countif(SIT_FIN_R = 'Y') as estudiantes_retirados,
  countif(SIT_FIN_R = 'R') as estudiantes_reprobados,
  round(countif(SIT_FIN_R = 'Y') / count(distinct MRUN) * 100, 2) as ratio_retirados,
  round(countif(SIT_FIN_R = 'R') / count(distinct MRUN) * 100, 2) as ratio_reprobados
from `educacion_raw.rendimiento_2023` 
where mrun in (select mrun from es_trasladado);



-- Contar la cantidad de estudiantes NO trasladados que fueron retirados o reprobados
-- total: 3.150.003
-- retirados: 83.164
-- reprodados: 69.533
-- ratio_retirados: 2.64%
-- ratio_reprobados: 2.21%
with no_trasladado as (
  select 
    MRUN
  from `educacion_raw.rendimiento_2023`
  group by MRUN
  having count(*) = 1
)
select 
  count(distinct MRUN) as total_estudiantes,
  countif(SIT_FIN_R = 'Y') as estudiantes_retirados,
  countif(SIT_FIN_R = 'R') as estudiantes_reprobados,
  round(countif(SIT_FIN_R = 'Y') / count(distinct MRUN) * 100, 2) as ratio_retirados,
  round(countif(SIT_FIN_R = 'R') / count(distinct MRUN) * 100, 2) as ratio_reprobados
from `educacion_raw.rendimiento_2023` 
where mrun in (select mrun from no_trasladado);
