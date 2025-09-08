import spacy
import sys

# Cargar modelo de SpaCy en español
try:
    nlp = spacy.load("es_core_news_sm")
except:
    print("Por favor ejecuta en terminal: python -m spacy download es_core_news_sm")
    sys.exit(1)

# Función para tokenizar con spaCy
def obtener_tokens(texto):
    doc = nlp(texto.lower())
    return [token.text for token in doc]

# --- Temas de carros ---
temas_carro = [
    "carro", "automóvil", "auto", "vehículo", "coche",
    "motor", "llanta", "rueda", "freno", "volante",
    "gasolina", "diesel", "eléctrico", "híbrido",
    "batería", "aceite", "faro", "puerta", "seguridad",
    "mantenimiento", "velocidad", "marca", "ford", "toyota", "chevrolet"
]

def es_sobre_carro(tokens):
    return any(palabra in tokens for palabra in temas_carro)

# Variables de estado
saludo = False
pregunta_estado = False

print("ChatBot: Hola, soy tu asistente y solo hablo de carros. 🚗")

while True:
    entrada = input("Tú: ").strip()

    if not entrada:
        print("ChatBot: Por favor, escribe algo.")
        continue

    tokens = obtener_tokens(entrada)

    if not saludo:
        if "hola" in tokens:
            saludo = True
            pregunta_estado = True
            print("ChatBot: Hola, ¿cómo estás? (recuerda que solo hablo de carros 🚗)")
        else:
            print("ChatBot: Primero tienes que saludarme con 'hola'.")
        continue

    if pregunta_estado:
        if any(p in tokens for p in ["bien", "mal", "regular", "excelente", "feliz", "triste"]):
            pregunta_estado = False
            print("ChatBot: ¡Genial! Ahora dime, ¿qué quieres hablar de carros?")
        else:
            print("ChatBot: Por favor respóndeme, ¿cómo estás?")
        continue

    if "adios" in tokens or "chao" in tokens or ("hasta" in tokens and "luego" in tokens) or ("nos" in tokens and "vemos" in tokens):
        print("ChatBot: Adiós, ¡hasta luego! Fue un gusto hablar de carros 🚗")
        break

    if es_sobre_carro(tokens):
        if "motor" in tokens:
            print("ChatBot: Los motores pueden ser de combustión, eléctricos o híbridos.")
        elif "llanta" in tokens or "rueda" in tokens:
            print("ChatBot: Las llantas deben revisarse cada 6 meses por seguridad.")
        elif "gasolina" in tokens or "diesel" in tokens:
            print("ChatBot: Los autos de gasolina contaminan más que los eléctricos.")
        elif "eléctrico" in tokens or "híbrido" in tokens or "batería" in tokens:
            print("ChatBot: Los carros eléctricos son más ecológicos y silenciosos.")
        elif "aceite" in tokens:
            print("ChatBot: Debes cambiar el aceite cada 5,000 a 10,000 km según el carro.")
        elif "freno" in tokens:
            print("ChatBot: Los frenos deben revisarse periódicamente para evitar accidentes.")
        elif "velocidad" in tokens:
            print("ChatBot: Algunos carros deportivos alcanzan más de 400 km/h.")
        elif "marca" in tokens or "ford" in tokens or "toyota" in tokens or "chevrolet" in tokens:
            print("ChatBot: Hay muchas marcas famosas: Ford, Toyota, Chevrolet, BMW, Tesla, Mercedes, Ferrari.")
        else:
            print("ChatBot: Interesante tema de carros. ¿Quieres contarme más?")
    else:
        print("ChatBot: Lo siento, solo entiendo temas de carros. 🚗")
