from fuentes import FUENTES
from google.cloud import storage
from dotenv import load_dotenv
import requests
import os

load_dotenv()

FALTANTES = [v for v in ("PROJECT_ID", "BUCKET_NAME", "CARPETA") if not os.getenv(v)]
if FALTANTES:
    raise SystemExit(f"Faltan variables en .env: {FALTANTES}")

PROJECT_ID = os.getenv("PROJECT_ID")
BUCKET_NAME = os.getenv("BUCKET_NAME")
CARPETA = os.getenv("CARPETA")


def crear_ruta(dataset: str, anio: int) -> str:
    if not dataset or not anio:
        raise ValueError(f"Argumentos inválidos: dataset={dataset}, anio={anio}")
        
    ruta = f"{CARPETA}/{dataset}/{anio}/{dataset}-{anio}.rar"
    return ruta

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
        ruta = crear_ruta(dataset, anio)
        print(ruta)
        
        transferir_a_gcs(url, ruta, cliente_storage)
