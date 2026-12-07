from inferencia import predecir_texto, predecir_imagen

RESPUESTAS_EQUIPO = {
    "saludo": "Hola. Asistente Nordson SL-940 activo. Describe el problema del equipo o adjunta una foto de la PCB.",
    "falla_goteo": "[Equipo - Goteo en Válvula]: 1. Purga el aire atrapado. 2. Revisa aguja o asiento de sello. 3. Verifica presión de cierre.",
    "falla_bloqueo": "[Equipo - Boquilla Obstruida]: 1. Limpia punta con solvente. 2. Revisa curado prematuro. 3. Valida presión del tanque.",
    "falla_burbujas": "[Equipo - Burbujas / Aire]: 1. Reduce presión del tanque. 2. Desgasifica el material. 3. Revisa acoples rápidos.",
    "presion_tanque": "[Equipo - Presión de Tanque]: 1. Valida suministro principal (mínimo 80 psi). 2. Revisa regulador y sensor.",
    "falla_temperatura": "[Equipo - Sistema Térmico]: 1. Revisa termopar y calefactor. 2. Verifica setpoint en EasyCoat.",
    "falla_ejes": "[Equipo - Sistema de Movimiento]: 1. Revisa obstrucciones en rieles X/Y/Z. 2. Ejecuta Homing.",
    "despedida": "Sesión finalizada. Documenta la intervención en Digital Factory. ¡Buen turno!"
}

DIAGNOSTICO_PCB = {
    "Componentes_manchados-Exceso_conformal": "Defecto visual: Exceso de Conformal Coating / Componentes manchados. Reduce tiempo de apertura de válvula, aumenta velocidad de desplazamiento o verifica el corte limpio (tailing) en zonas de exclusión.",
    "Falta_de_conformal-Componentes_sin_cubrir": "Defecto visual: Falta de recubrimiento / Área sin cubrir (De-wetting). Verifica trayectoria en EasyCoat, sube presión de fluido o revisa contaminación en la superficie de la PCB.",
    "Splashes-Salpicado-Burbujas": "Defecto visual: Salpicaduras (Splashes) o Burbujas atrapadas. Reduce presión de atomización o del tanque, desgasifica el material y ajusta la altura Z de la válvula."
}

def coordinar(texto: str, imagen, umbral: float) -> dict:
    resultado = {}
    tiene_texto = bool(texto and texto.strip())
    tiene_imagen = imagen is not None

    if not tiene_texto and not tiene_imagen:
        resultado["respuesta"] = "Escribe una consulta sobre la SL-940 o adjunta una foto de la PCB."
        return resultado

    if tiene_texto:
        resultado["intencion"] = predecir_texto(texto)

    if tiene_imagen:
        clase, confianza = predecir_imagen(imagen)
        resultado["clase"] = clase
        resultado["confianza"] = round(confianza, 4)

        if confianza < umbral:
            aviso = f"Confianza visual insuficiente ({confianza*100:.1f}% < umbral {umbral*100:.0f}%). Toma otra foto más nítida."
            resultado["respuesta"] = f"{RESPUESTAS_EQUIPO.get(resultado['intencion'], '')}\n\n[Aviso]: {aviso}" if tiene_texto else aviso
            return resultado

    if tiene_texto and tiene_imagen:
        resp_txt = RESPUESTAS_EQUIPO.get(resultado["intencion"], "Consulta registrada.")
        resp_vis = DIAGNOSTICO_PCB.get(resultado["clase"], f"Clase visual: {resultado['clase']}")
        resultado["respuesta"] = f"{resp_txt}\n\n{resp_vis}\n\n[COORDINACIÓN MULTIMODAL]: Validación cruzada completada."
    elif tiene_imagen:
        resultado["respuesta"] = DIAGNOSTICO_PCB.get(resultado["clase"], f"Clase visual: {resultado['clase']}")
    else:
        resultado["respuesta"] = RESPUESTAS_EQUIPO.get(resultado["intencion"], "Describe la falla con mayor detalle.")

    return resultado
