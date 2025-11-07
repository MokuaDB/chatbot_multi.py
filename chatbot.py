#!/usr/bin/env python3

import requests

API_KEY = "23e0e25a-9140-401f-9673-75e055335a87:fx"
API_URL = "https://api-free.deepl.com/v2/translate"

#def detectar_idioma(texto):
#    """Detecta el idioma"""
#    # DeepL puede autodetectar
#    return "auto"

def traducir(texto, idioma_origen="auto", idioma_destino="ES"):
    """Traduce texto usando Deepl"""
    parametros = {
        "auth_key": API_KEY,
        "text": texto,
        "target_lang": idioma_destino
    }

    if idioma_origen != "auto":
        parametros["source_lang"] = idioma_origen

    try:
        response = requests.post(API_URL, data=parametros, timeout=20)
        response.raise_for_status()

        resultado = response.json()
        texto_traducido = resultado["translations"][0]["text"]
        idioma_detectado = resultado["translations"][0].get("detected_source_language", "desconocido")

        return {
            "traduccion": texto_traducido,
            "idioma_detectado": idioma_detectado,
            "exito": True
        }
    except Exception as e:
        return {
            "error": str(e),
            "exito": False
        }


# Programa principal
print("==== Mini Traductor ====")
print("Escribe 'salir' para terminar\n")

while True:
    texto = input("Escribe tu texto: ")

    if texto.lower() == "salir":
        print("¡Hasta luego!")
        break

    # Traducir al español
    resultado = traducir(texto, idioma_destino="ES")

    if resultado["exito"]:
        print(f"Idioma detectado: {resultado['idioma_detectado']}")
        print(f"Traducción: {resultado['traduccion']}\n")
    else:
        print(f"Error: {resultado['error']}\n")
