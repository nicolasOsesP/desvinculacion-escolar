# ¿Qué estudiantes que terminan el año escolar no estarán matriculados al año siguiente?

Proyecto de análisis de datos enfocado en estudiar la desvinculación escolar en Chile, mediante el procesamiento y análisis de registros educativos oficiales del Ministerio de Educación. El objetivo es identificar a los estudiantes que interrumpen su trayectoria escolar entre dos períodos académicos y explorar patrones asociados a este fenómeno.

## Contexto

La desvinculación escolar es una problemática relevante para el sistema educativo chileno. Según cifras oficiales del Ministerio de Educación, **47.509** estudiantes matriculados en 2023 no continuaron en 2024 (tasa de **1,57%**). Esta es la cohorte que analiza este proyecto.

A partir de esta problemática, el proyecto busca identificar estudiantes que no continúan matriculados de un año a otro, utilizando datos históricos para construir indicadores y explorar patrones que permitan comprender mejor el fenómeno.

**Fuente:** [MINEDUC – Cifras de desvinculación escolar 2024](https://www.mineduc.cl/revinculacion-escolar-17-mil-estudiantes-volvieron-a-las-aulas-este-ano/).

## Datos

Se utilizan tres conjuntos de datos públicos del Ministerio de Educación de Chile (MINEDUC):

| Fuente | Registros / volumen de referencia | Descripción |
|---|---:|---|
| [Rendimiento 2023](https://datosabiertos.mineduc.cl/wp-content/uploads/2024/09/Rendimiento-2023.rar) | 3.584.330 registros | Información del rendimiento y situación académica final de los estudiantes durante 2023. |
| [Matrícula por estudiante 2024](https://datosabiertos.mineduc.cl/wp-content/uploads/2024/11/Matricula-por-estudiante-2024.rar) | 3.582.943 registros | Registros de estudiantes matriculados durante el año escolar 2024. |
| [Directorio de Establecimientos 2023](https://datosabiertos.mineduc.cl/wp-content/uploads/2024/07/Directorio-Oficial-EE-2023-1.rar) | 16.659 establecimientos | Información de establecimientos educacionales, utilizada para complementar y contextualizar los registros. |

### Definición del target

Se considera como estudiante potencialmente desvinculado a estudiantes que estén en educación básica y media regular y quienes cumplen las siguientes condiciones:

- Registra información en la base de Rendimiento 2023.
- No presenta un registro de matrícula en la base de Matrícula 2024.
- Se excluyen los estudiantes egresados de 4° medio, dado que finalizaron su trayectoria escolar regular.

Esta definición permite construir una variable objetivo (*target*) para identificar la ausencia de continuidad de matrícula entre ambos períodos.

## Arquitectura

El flujo de procesamiento de datos contempla las siguientes etapas:

**MINEDUC → Google Cloud Storage (raw → extraído) → BigQuery → Power BI**

- **Ingesta:** descarga y almacenamiento de las fuentes originales en Google Cloud Storage.
- **Extracción:** descompresión y organización de los archivos en la zona de datos extraídos.
- **Procesamiento y almacenamiento:** carga y preparación de los datos en BigQuery para su consulta y análisis.
- **Visualización:** desarrollo de dashboards en Power BI para explorar los resultados y comunicar los principales hallazgos.

## Stack

| Tecnología | Uso |
|---|---|
| Python | Automatización de descarga, extracción y procesamiento de datos. |
| Google Cloud Storage | Almacenamiento de archivos originales y extraídos. |
| Google BigQuery | Almacenamiento, consultas SQL y análisis de grandes volúmenes de datos. |
| SQL | Extracción, transformación y consulta de información. |
| Power BI | Construcción de dashboards, indicadores y visualizaciones. |
| Git / GitHub | Control de versiones y documentación del proyecto. |

## Estado

| Etapa | Estado |
|---|---|
| Ingesta de datos desde MINEDUC | ✅ Completado |
| Extracción y organización de archivos | ✅ Completado |
| Almacenamiento en Google Cloud Storage | ✅ Completado |
| Carga y procesamiento en BigQuery | ✅ Completado |
| Análisis exploratorio de datos (EDA) | 🔄 En desarrollo |
| Construcción de indicadores y análisis de resultados | ⏳ Pendiente |
| Dashboard en Power BI | ⏳ Pendiente |