from flask import Flask, request, jsonify, render_template
import spacy
import sys

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


# Cargar modelo de SpaCy en español
try:
    nlp = spacy.load("es_core_news_sm")
except:
    print("Por favor ejecuta en terminal: python -m spacy download es_core_news_sm")
    sys.exit(1)

# Lista de palabras clave relacionadas con carros
temas_carro = [
    "carro", "automóvil", "auto", "vehículo", "coche",
    "motor", "llanta", "rueda", "freno", "volante",
    "gasolina", "diesel", "eléctrico", "híbrido",
    "batería", "aceite", "faro", "puerta", "seguridad",
    "mantenimiento", "velocidad", "marca", "ford", "toyota", "chevrolet"
]

def obtener_tokens(texto):
    doc = nlp(texto.lower())
    return [token.text for token in doc]

# Lógica de respuestas del chatbot
def chatbot_respuesta(entrada):
    tokens = obtener_tokens(entrada)

    if "hola" in tokens:
        return "Hola, ¿cómo estás? (recuerda que solo hablo de carros 🚗)"
    if "adios" in tokens or "chao" in tokens or ("hasta" in tokens and "luego" in tokens):
        return "Adiós, ¡hasta luego! 🚗"

    if any(p in tokens for p in temas_carro):
        if "motor" in tokens:
            return "Los motores pueden ser de combustión, eléctricos o híbridos."
        elif "llanta" in tokens or "rueda" in tokens:
            return "Las llantas deben revisarse cada 6 meses por seguridad."
        elif "gasolina" in tokens or "diesel" in tokens:
            return "Los autos de gasolina contaminan más que los eléctricos."
        elif "eléctrico" in tokens or "híbrido" in tokens or "batería" in tokens:
            return "Los carros eléctricos son más ecológicos y silenciosos."
        elif "aceite" in tokens:
            return "Debes cambiar el aceite cada 5,000 a 10,000 km."
        elif "freno" in tokens:
            return "Los frenos deben revisarse periódicamente."
        elif "marca" in tokens or "ford" in tokens or "toyota" in tokens:
            return "Marcas famosas: Ford, Toyota, Chevrolet, Tesla..."
        else:
            return "Interesante tema de carros. ¿Quieres contarme más?"
    else:
        return "Lo siento, solo entiendo temas de carros. 🚗"

# Ruta para el chat
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    mensaje = data.get("mensaje", "")
    respuesta = chatbot_respuesta(mensaje)
    return jsonify({"respuesta": respuesta})

if __name__ == "__main__":
    app.run(debug=True)
