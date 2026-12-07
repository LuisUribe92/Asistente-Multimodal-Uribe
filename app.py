import streamlit as st
import requests

st.set_page_config(page_title="Asistente para proceso de Conformal", page_icon="🤖", layout="centered")
st.title("Asistente Inteligente Para Proceso De Aplicacion De Conformal Y Maquinas Nordson Asymtek SL-940")
st.caption("Orientación técnica de mantenimiento y detección óptica de defectos en PCB.")
st.caption("Desarrollada por Ing.Luis Uribe.")

# 1. Inicializar contador de reinicio en session_state
if "reset_id" not in st.session_state:
    st.session_state.reset_id = 0

# Función para incrementar el ID y forzar la limpieza de los inputs
def limpiar_formulario():
    st.session_state.reset_id += 1

# 2. Usar llaves dinámicas vinculadas al reset_id
texto = st.text_input(
    "Consulta técnica del equipo:",
    placeholder="Ej. La válvula tiene goteo constante...",
    key=f"texto_{st.session_state.reset_id}"
)

img = st.file_uploader(
    "Adjunta fotografía del defecto presente en la PCB:",
    type=["jpg", "jpeg", "png"],
    key=f"img_{st.session_state.reset_id}"
)

if img:
    st.image(img, caption="Vista previa de inspección", width=280)

# 3. Colocar botones de Analizar y Reiniciar lado a lado
col_btn1, col_btn2 = st.columns([1, 1])
analizar = col_btn1.button("🔍 Analizar", type="primary", use_container_width=True)
col_btn2.button("🔄 Nueva consulta / Limpiar", on_click=limpiar_formulario, use_container_width=True)

if analizar:
    if not texto.strip() and img is None:
        st.warning("Escribe una consulta o adjunta una foto.")
    elif img and img.size > 4 * 1024 * 1024:
        st.warning("Usa una imagen menor de 4 MB.")
    else:
        archivos = {"imagen": (img.name, img.getvalue(), img.type)} if img else None
        try:
            with st.spinner("Analizando con Agente Multimodal..."):
                r = requests.post(
                    st.secrets["API_URL"] + "/predecir",
                    data={"texto": texto},
                    files=archivos,
                    headers={"X-API-Key": st.secrets["API_TOKEN"]},
                    timeout=60
                )
                r.raise_for_status()
                d = r.json()
                st.success(d["respuesta"])
                col1, col2 = st.columns(2)
                if "intencion" in d:
                    col1.metric("Intención NLP", d["intencion"])
                if "clase" in d:
                    col2.metric("Diagnóstico Visual PCB", d["clase"], f"{d['confianza']*100:.1f}%")
        except Exception as e:
            st.error(f"Error al procesar la solicitud: {e}")
