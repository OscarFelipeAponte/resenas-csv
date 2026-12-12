# resenas-csv

Lee reseñas de clientes desde un archivo CSV y le pide a Gemini el problema principal y una acción concreta por producto. También calcula el costo aproximado en pesos de cada llamada (cerca de 0,4 COP con gemini-3.5-flash-lite).

## Cómo correrlo

1. Instala las librerías: pip install -r requirements.txt
2. Crea un archivo .env con tu clave de Google AI Studio (nunca lo subas a GitHub).
3. Ejecuta: python resumen_gemini.py

## Datos

resenas_excel.csv tiene las columnas producto y resena, separadas por punto y coma (formato de Excel en español). Las reseñas son inventadas, de ejemplo.
![Resultado de resumen_gemini.py](demo.png.png)
