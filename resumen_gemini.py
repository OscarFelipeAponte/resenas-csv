import csv
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
client = genai.Client()
def leer_resenas(archivo, producto):
    resenas = []
    with open(archivo, encoding="utf-8-sig") as f:
        lector = csv.DictReader(f, delimiter=";")
        for fila in lector:
            if fila["producto"] == producto:
                resenas.append(fila["resena"])
    return resenas
resenas = leer_resenas("resenas_excel.csv", "tenis")
resenas_botas = leer_resenas("resenas_excel.csv", "botas")
def armar_texto(lista):
    texto = ""
    for resena in lista:
        texto = texto + "- " + resena + "\n"
    return texto


def resumir(lista):
    texto = armar_texto(lista)

    prompt = f"""Eres analista de TiendaAndina. Con estas reseñas,
identifica el problema principal y propón una acción concreta.
Responde exactamente en este formato, sin nada más:
Problema: <máximo 10 palabras>
Acción: <máximo 15 palabras>

{texto}"""


    respuesta = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.2)
    )
    return respuesta
def calcular_costo(uso):        # ← aquí, nueva
    usd_entrada = (uso.prompt_token_count / 1_000_000) * 0.30
    usd_salida = (uso.candidates_token_count / 1_000_000) * 2.50
    return (usd_entrada + usd_salida) * 3309.55

for lista in [resenas, resenas_botas]:
    respuesta = resumir(lista)
    print(respuesta.text)
    

    uso = respuesta.usage_metadata
    print("Entrada:", uso.prompt_token_count)
    print("Salida:", uso.candidates_token_count)
    print("Total:", uso.total_token_count)
    print("Costo aprox (COP):", round(calcular_costo(uso), 2))
    print("---")
