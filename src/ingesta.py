from fuentes import FUENTES
from google.cloud import storage
from config import crear_ruta, BUCKET_NAME, PROJECT_ID, CARPETA_RAW
import requests


def transferir_a_gcs(url: str, ruta: str, cliente):
    bucket = cliente.bucket(BUCKET_NAME)
    blob = bucket.blob(ruta)
    
    with requests.get(url, stream=True, timeout=60) as respuesta:
        respuesta.raise_for_status()
        
        with blob.open("wb") as archivo_gcs:
            for chunk in respuesta.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    archivo_gcs.write(chunk)
    
    print(f"Transferencia completada en gs://{BUCKET_NAME}/{ruta}")
    
    
if __name__ == "__main__":

    cliente_storage = storage.Client(project=PROJECT_ID)
    
    for (dataset, anio), url in FUENTES.items():
        ruta = crear_ruta(carpeta=CARPETA_RAW, dataset=dataset, anio=anio, extension="rar")
        print(ruta)
        
        transferir_a_gcs(url, ruta, cliente_storage)
