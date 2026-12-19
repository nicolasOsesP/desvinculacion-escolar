from dotenv import load_dotenv
import rarfile
import os

load_dotenv()

FALTANTES = [v for v in ("PROJECT_ID", "BUCKET_NAME", "CARPETA_RAW", "CARPETA_EXTRAIDO", "BQ_DATASET") if not os.getenv(v)]
if FALTANTES:
    raise SystemExit(f"Faltan variables en .env: {FALTANTES}")

if os.getenv("UNRAR_TOOL"):
    rarfile.UNRAR_TOOL = os.getenv("UNRAR_TOOL")

PROJECT_ID = os.getenv("PROJECT_ID")
BUCKET_NAME = os.getenv("BUCKET_NAME")
CARPETA_RAW = os.getenv("CARPETA_RAW")
CARPETA_EXTRAIDO = os.getenv("CARPETA_EXTRAIDO")
BQ_DATASET = os.getenv("BQ_DATASET")


def crear_ruta(carpeta:str, dataset: str, anio: int, extension: str) -> str:
    if not dataset or not anio:
        raise ValueError(f"Argumentos inválidos: dataset={dataset}, anio={anio}")
        
    ruta = f"{carpeta}/{dataset}/{anio}/{dataset}-{anio}.{extension}"
    return ruta