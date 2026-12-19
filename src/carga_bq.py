import csv
from google.cloud import bigquery
from google.cloud import storage
from config import BUCKET_NAME, CARPETA_EXTRAIDO, PROJECT_ID, BQ_DATASET,crear_ruta
from fuentes import FUENTES


def generar_esquema(bucket_name, ruta_blob, cliente):
    
    bucket = cliente.bucket(bucket_name)
        
    blob = bucket.blob(ruta_blob)
    
    with blob.open("rt", encoding="utf-8-sig") as f:
        header = next(csv.reader(f, delimiter=";"))
        
        header = [col.strip() for col in header]
        
        if any(not col for col in header):
            raise ValueError(f"Existen nombres de columnas vacíos: {ruta_blob}")
        
        nombres = [col.casefold() for col in header]
        
        if len(nombres) != len(set(nombres)):
            raise ValueError(f"Existen columnas duplicadas: {ruta_blob}")
    
    schema = [
        bigquery.SchemaField(columna, "STRING")
        for columna in header
    ]

    return schema


def cargar_tabla(uri_gcs, tabla_id, schema, cliente_bq):
    
    job_config = bigquery.LoadJobConfig(
        schema=schema,
        source_format=bigquery.SourceFormat.CSV,
        field_delimiter=";",
        skip_leading_rows=1,
        write_disposition="WRITE_TRUNCATE",
    )
    
    cliente_bq.load_table_from_uri(uri_gcs, tabla_id, job_config=job_config).result()
    
    
if __name__ == '__main__':
    
    cliente_storage = storage.Client(project=PROJECT_ID)
    cliente_bq = bigquery.Client(project=PROJECT_ID)

    for (dataset, anio), _ in FUENTES.items():
        ruta_blob = crear_ruta(carpeta=CARPETA_EXTRAIDO, dataset=dataset, anio=anio, extension="csv")
        schema = generar_esquema(BUCKET_NAME, ruta_blob, cliente_storage)
        tabla_id = f"{PROJECT_ID}.{BQ_DATASET}.{dataset}_{anio}"
        uri_gcs = f"gs://{BUCKET_NAME}/{ruta_blob}"
        
        cargar_tabla(uri_gcs, tabla_id, schema, cliente_bq)
        
        tabla = cliente_bq.get_table(tabla_id)
        print(f"{tabla_id}: {tabla.num_rows:,} filas, {len(tabla.schema)} columnas")
        
        
            
