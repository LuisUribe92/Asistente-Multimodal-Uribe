import json
import unicodedata
import numpy as np
from pathlib import Path
from PIL import Image
import joblib
from tensorflow import keras
import nltk
from nltk.tokenize import RegexpTokenizer
from nltk.stem import SnowballStemmer
from nltk.corpus import stopwords

try:
    stopwords_es = set(stopwords.words("spanish"))
except LookupError:
    nltk.download("stopwords", quiet=True)
    stopwords_es = set(stopwords.words("spanish"))

BASE = Path(__file__).resolve().parent
texto_modelo = joblib.load(BASE / "modelos" / "pipeline.joblib")
vision_modelo = keras.models.load_model(BASE / "modelos" / "vision.keras")
clases_visuales = json.loads((BASE / "clases.json").read_text(encoding="utf-8"))

tokenizador = RegexpTokenizer(r"\w+")
stemmer = SnowballStemmer("spanish")

def limpiar_texto(texto: str) -> str:
    texto = texto.lower()
    texto = "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")
    tokens = tokenizador.tokenize(texto)
    return " ".join([stemmer.stem(t) for t in tokens if t not in stopwords_es])

def predecir_texto(texto: str) -> str:
    texto_limpio = limpiar_texto(texto)
    if not texto_limpio.strip():
        return "desconocida"
    return str(texto_modelo.predict([texto_limpio])[0])

def predecir_imagen(archivo) -> tuple[str, float]:
    with Image.open(archivo) as im:
        im = im.convert("RGB").resize((224, 224))
        lote = np.asarray(im, dtype=np.float32)[None, ...]
    predicciones = vision_modelo.predict(lote, verbose=0)[0]
    indice = int(np.argmax(predicciones))
    return clases_visuales[indice], float(predicciones[indice])
