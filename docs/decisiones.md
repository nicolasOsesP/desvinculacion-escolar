**19/12/2026**
- El alcance de este proyecto abarca solamente educación básica y media regular. Esta decisión se basa en que la educación de adultos tiene otra dinámica de abandono.
- Usaremos el archivo .xlsx para comparar los valores obtenidos con SQL contra los datos oficiales entregados por MINEDUC en estos archivos.
- Los archivos PDF que se encuentran dentro de los archivos rar, serán cargados y almacenados dentro de la carpeta docs de este repositorio.

---

**20/12/2026**

- Deduplicaciones: No hay ningún estudiante con 0 filas reales (P, R, Y o vacía). 3.356.736 + 118 = 3.356.854, exactamente el total de MRUN distintos de la tabla rendimientos 2023. Por ende, se manejara cada registro como una fila por MRUN, la que tiene SIT_FIN_R != 'T'.
- Hay 118 registros con dos P, es decir que fueron promovidos 2 veces. Para estos registros no los consideraremos en este proyecto, dado que nuestro enfoque es poder predecir y analizar los estudiantes que abandonan su proceso escolar.
- Trataremos los datos en blanco ' ' como datos NULL, ya que según el PDF oficial de la información estos datos estan registrados como "en blanco: sin información".
- Tendremos especial atención al dato de cantidad de traslados (n_traslados), ya que puede ser una variable importante para el modelo de predicción de abandono escolar. 
- SIT_FIN = 'Y' (retirado durante 2023) probablemente predice casi perfecto que el estudiante no estará en la matrícula 2024. Es una variable válida, porque se conoce al cierre de 2023, pero puede hacer que el modelo parezca excelente solo por detectar a quienes ya se fueron.