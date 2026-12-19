from google.cloud import storage
from pathlib import Path
from config import BUCKET_NAME, PROJECT_ID, crear_ruta, CARPETA_RAW, CARPETA_EXTRAIDO
from fuentes import FUENTES
import tempfile
import rarfile


def descargar_rar_desde_gcs(bucket_name, source_blob_name, destination_file_name, cliente):
    
    bucket = cliente.bucket(bucket_name)
    
    blob = bucket.blob(source_blob_name)
    
    blob.download_to_filename(destination_file_name)
    
    print(f"Archivo {source_blob_name} descargado correctamente en {destination_file_name}.")
    

def extraer_csv(ruta_rar: Path, carpeta: Path) -> Path:
    
    with rarfile.RarFile(ruta_rar) as rar:
        rar.extractall(carpeta)
    
    csvs = [p for p in carpeta.iterdir() if p.suffix.lower() == ".csv"]
    
    if len(csvs) != 1:
        raise ValueError(f"Se esperaba 1 CSV en {ruta_rar.name}, se encontraron {len(csvs)}: {csvs}")
    
    return csvs[0]


def subir_a_gcs(bucket_name, ruta_local, ruta_blob, cliente):
    
    bucket = cliente.bucket(bucket_name)
    
    blob = bucket.blob(ruta_blob)
    
    blob.upload_from_filename(ruta_local, content_type="text/csv")
    
    print(f"Subido a gs://{bucket_name}/{ruta_blob}")
    

if __name__ == '__main__':
    
    cliente_storage = storage.Client(project=PROJECT_ID)

    for (dataset, anio), _ in FUENTES.items():
        
        with tempfile.TemporaryDirectory() as tmp:
            ruta = crear_ruta(carpeta=CARPETA_RAW, dataset=dataset, anio=anio, extension="rar")
        
            destino = Path(tmp) / Path(ruta).name
            
            descargar_rar_desde_gcs(BUCKET_NAME, ruta, destino, cliente_storage)
            
            ruta_csv = extraer_csv(destino, Path(tmp))
            
            ruta_blob = crear_ruta(carpeta=CARPETA_EXTRAIDO, dataset=dataset, anio=anio, extension="csv")
            
            subir_a_gcs(BUCKET_NAME, ruta_local=ruta_csv, ruta_blob=ruta_blob, cliente=cliente_storage)
            
            