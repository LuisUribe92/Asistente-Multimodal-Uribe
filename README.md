# Asistente Inteligente Multimodal - Procesos de Aplicacion de Conformal y Maquinas Nordson Asymtek SL-940
**Desarrollado por:** Ing. Luis Uribe

Sistema de apoyo al diagnóstico de mantenimiento y detección óptica de defectos en procesos de aplicacion de conformal sobre PCBs (Conformal Coating) .

## Estructura del Proyecto
- `app.py`: Interfaz web en Streamlit.
- `api.py`: Servicio REST en Flask (`/salud` y `/predecir`).
- `agente.py`: Agente reactivo de coordinación multimodal.
- `inferencia.py`: Carga y ejecución de modelos NLP (TF-IDF + SVM) y Visión (MobileNetV2).
- `modelos/`: Modelos entrenados (`pipeline.joblib` y `vision.keras`).
- `clases.json`: Etiquetas visuales en orden exacto de entrenamiento.

## Ejecución Local
1. Instalar dependencias API: `pip install -r requirements-api.txt`
2. Configurar variables de entorno (`API_TOKEN` y `UMBRAL=0.60`) y levantar Flask: `python -m flask --app api run --port 5000`
3. Instalar dependencias Frontend: `pip install -r requirements.txt`
4. Ejecutar Streamlit: `streamlit run app.py`
