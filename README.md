# Chatbot Multi-idioma con IA

Chatbot funcional que soporta comunicación en 29 idiomas mediante traducción automática bidireccional.

## 🚀 Características

- ✅ Detección automática de idioma
- ✅ Traducción bidireccional (entrada y salida)
- ✅ Soporte para 29 idiomas vía DeepL API
- ✅ Manejo robusto de errores con reintentos
- ✅ Arquitectura modular lista para integración

## 🛠️ Tecnologías

- Python 3
- DeepL API
- Requests library

## 📦 Instalación
```bash
pip install -r requirements.txt
```

## 🎯 Uso
```bash
python chatbot.py
```

## 🏗️ Arquitectura

El chatbot implementa una arquitectura de traducción bidireccional:

1. **Entrada**: Detecta idioma del usuario
2. **Procesamiento**: Traduce a idioma base (español)
3. **Respuesta**: Genera respuesta en idioma base
4. **Salida**: Traduce respuesta al idioma del usuario

Diseñado para fácil integración con plataformas MLOps.

## 👤 Autor

Antonio Bermúdez Álvarez
```

**requirements.txt:**
```
requests==2.31.0
```
