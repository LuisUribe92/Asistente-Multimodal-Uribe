import os, logging, time, hmac
from flask import Flask, request, jsonify
from PIL import UnidentifiedImageError
from agente import coordinar

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

@app.get("/salud")
def salud():
    return jsonify(estado="ok"), 200

@app.post("/predecir")
def predecir():
    clave_servidor = os.environ.get("API_TOKEN", "")
    if not clave_servidor or not hmac.compare_digest(request.headers.get("X-API-Key", ""), clave_servidor):
        return jsonify(error="No autorizado"), 401

    texto = request.form.get("texto", "").strip()
    img = request.files.get("imagen")
    if not texto and not img:
        return jsonify(error="Falta una entrada"), 400

    try:
        r = coordinar(texto, img, float(os.environ.get("UMBRAL", "0.60")))
        return jsonify(r), 200
    except (UnidentifiedImageError, OSError):
        return jsonify(error="Imagen invalida"), 400
    except Exception as e:
        return jsonify(error=str(e)), 500
