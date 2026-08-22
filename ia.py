# ia.py

import json
import os
from cryptography.fernet import Fernet
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


ARCHIVO_MEMORIA = "memoria.enc"
ARCHIVO_CLAVE = "clave.key"



def generar_clave():
    if not os.path.exists(ARCHIVO_CLAVE):
        clave = Fernet.generate_key()
        with open(ARCHIVO_CLAVE, "wb") as f:
            f.write(clave)


def cargar_clave():
    with open(ARCHIVO_CLAVE, "rb") as f:
        return f.read()


def cifrar_datos(datos):
    clave = cargar_clave()
    f = Fernet(clave)
    datos_json = json.dumps(datos).encode("utf-8")
    return f.encrypt(datos_json)


def descifrar_datos(datos_encriptados):
    """Descifra bytes y devuelve un diccionario."""
    clave = cargar_clave()
    f = Fernet(clave)
    datos_json = f.decrypt(datos_encriptados)
    return json.loads(datos_json.decode("utf-8"))


def guardar_memoria(pares):
    datos_enc = cifrar_datos(pares)
    with open(ARCHIVO_MEMORIA, "wb") as f:
        f.write(datos_enc)


def cargar_memoria():
    if not os.path.exists(ARCHIVO_MEMORIA):
        return []

    try:
        with open(ARCHIVO_MEMORIA, "rb") as f:
            datos_enc = f.read()
        return descifrar_datos(datos_enc)
    except:
        print("Error al descifrar memoria. Probablemente la clave no coincide.")
        return []



class SimpleBot:
    def __init__(self, pairs=None):
        
        if pairs is None:
            pairs = []

        self.pairs = pairs
        self._build_vectorizer()

    def _build_vectorizer(self):
        preguntas = [p["pregunta"] for p in self.pairs]

        if len(preguntas) == 0:
            self.vectorizer = TfidfVectorizer()
            self.q_tfidf = np.zeros((0, 0))
            return

        self.vectorizer = TfidfVectorizer(lowercase=True)
        self.q_tfidf = self.vectorizer.fit_transform(preguntas)

    def add_pair(self, pregunta, respuesta, categoria, rebuild=True, autosave=True):
        self.pairs.append({
            "pregunta": pregunta,
            "respuesta": respuesta,
            "categoria": categoria
        })

        if autosave:
            guardar_memoria(self.pairs)

        if rebuild:
            self._build_vectorizer()

    def find_best(self, texto_usuario):
        if self.q_tfidf.shape[0] == 0:
            return None, 0.0

        texto_vec = self.vectorizer.transform([texto_usuario])
        sims = cosine_similarity(texto_vec, self.q_tfidf).flatten()
        idx = np.argmax(sims)
        return idx, float(sims[idx])

    def get_response(self, texto_usuario, threshold=0.35):
        idx, score = self.find_best(texto_usuario)

        if idx is None or score < threshold:
            return (
                "No conozco esa pregunta. ¿Quieres enseñármela? (sí/no)"
            ), score, False

        data = self.pairs[idx]
        respuesta = data["respuesta"]
        categoria = data["categoria"]

        return f"{respuesta}  (categoría: {categoria})", score, True



def main():

    # Generar clave si no existe
    generar_clave()

    # Cargar memoria cifrada
    memoria = cargar_memoria()

    # Base inicial
    ejemplos = [
        {
            "pregunta": "hola",
            "respuesta": "¡Hola! ¿En qué puedo ayudarte?",
            "categoria": "saludo"
        },
        {
            "pregunta": "¿qué puedes hacer?",
            "respuesta": "Puedo aprender preguntas nuevas y organizarlas en categorías.",
            "categoria": "info"
        }
    ]

    conocimiento = ejemplos + memoria

    bot = SimpleBot(conocimiento)

    print("\n Chatbot con memoria cifrada + categorías")
    print("Escribe 'salir' para terminar.\n")

    while True:
        entrada = input("Tú: ").strip()

        if entrada.lower() in ("salir", "exit", "quit"):
            print("Bot: ¡Adiós!")
            break

        respuesta, score, known = bot.get_response(entrada)
        print(f"Bot: {respuesta}  (score={score:.2f})")

        if not known:
            confirmar = input("¿Deseas enseñarle esta pregunta al bot? (sí/no): ").strip().lower()
            if confirmar in ("si", "sí", "s"):
                nueva_resp = input("Escribe la respuesta: ").strip()
                categoria = input("¿A qué categoría pertenece?: ").strip().lower()

                bot.add_pair(entrada, nueva_resp, categoria)
                print("Bot: ¡Aprendido y guardado de forma cifrada!")
            else:
                print("Bot: Entendido, no lo guardaré.")


if __name__ == "__main__":
    main()