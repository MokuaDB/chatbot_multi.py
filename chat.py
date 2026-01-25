#!/usr/bin/env python3

import requests
import os

API_KEY = os.getenv("DEEPL_API_KEY")
if not API_KEY:
    raise RuntimeError("DEEPL_API_KEY no está definida")

API_URL = "https://api-free.deepl.com/v2/translate"

def traducir(texto, idioma_destino="ES"):
    parametros = {
        "auth_key": API_KEY,
        "text": texto,
        "target_lang": idioma_destino
    }

    try:
        response = requests.post(API_URL, data=parametros, timeout=10)
        print(response.status_code)
        print(response.text)

        response.raise_for_status()

        datos = response.json()["translations"][0]

        return {
            "texto_original": texto,
            "traduccion": datos["text"],
            "idioma_detectado": datos.get("detected_source_language", "desconocido"),
            "exito": True
        }

    except Exception as e:
        return {"exito": False, "error": str(e)}


def chatbot_respuesta(texto_es):
    """
    Simula una respuesta del chatbot.
    En un entorno real, aquí podría integrarse cualquier motor NLP/IA.
    """
    return f"Recibido: {texto_es}"


print("=== Mini Traductor / Chatbot Multilenguaje ===")
print("Escribe 'salir' para terminar\n")

while True:
    texto_usuario = input("Entrada (cualquier idioma): ")

    if texto_usuario.lower() == "salir":
        print("¡Hasta luego!")
        break

    # Traducir a español
    resultado = traducir(texto_usuario, idioma_destino="ES")

    if not resultado["exito"]:
        print(f"Error: {resultado['error']}\n")
        continue

    print(f"→ Idioma detectado: {resultado['idioma_detectado']}")
    print(f"→ Traducción a español: {resultado['traduccion']}")

    # Respuesta simulada del bot
    respuesta_es = chatbot_respuesta(resultado["traduccion"])

    # Traducir la respuesta de vuelta al idioma original
    resultado_respuesta = traducir(
        respuesta_es,
        idioma_destino=resultado["idioma_detectado"]
    )

    print(f"→ Respuesta del bot ({resultado['idioma_detectado']}): {resultado_respuesta['traduccion']}\n")
