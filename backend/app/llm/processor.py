import os
import json
import httpx

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

async def process_car_data(car_data: dict, description: str) -> dict:
    """
    Usa el LLM local para evaluar el anuncio de forma estructurada.
    Extrae sentimiento del anuncio y posibles características adicionales.
    """
    prompt = f"""
    Actúa como un experto tasador de vehículos de ocasión. Analiza los siguientes datos de un coche y la descripción del vendedor.
    Retorna ÚNICAMENTE un objeto JSON válido con las claves: "sentiment" (bargain, fair, overpriced), "estimated_value" (número estimado en base a los datos, si es que lo ves claro o similar al precio inicial), y "features" (lista de características extras encontradas en la descripción).

    Coche: {car_data['brand']} {car_data['model']} {car_data['year']}, {car_data['mileage']}km. Precio: {car_data['price']}€
    Descripción del anuncio: "{description}"
    """
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{OLLAMA_URL}/api/generate",
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False,
                    "format": "json"
                },
                timeout=30.0
            )
            response.raise_for_status()
            data = response.json()
            
            # The LLM should return a JSON format inside the response text
            result_json = data.get("response", "{}")
            return json.loads(result_json)
    except Exception as e:
        print(f"Error procesando LLM: {e}")
        return {
            "sentiment": "unknown",
            "estimated_value": car_data.get("price"),
            "features": "[]"
        }
