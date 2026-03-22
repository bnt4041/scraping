# VO Market Pricing Dashboard

Proyecto para extraer, procesar mediante IA local y visualizar datos de precios de mercado de coches de Vehículos de Ocasión (VO).

## Requisitos
- Docker y Docker Compose
- Node.js (opcional para desarrollo local del frontend)
- Python 3.10+ (opcional para desarrollo local del backend)

## Estructura del Proyecto
- `frontend/`: Aplicación React (Vite).
- `backend/`: API FastAPI que gestiona scraping y conexión a BBDD/LLM.
- `docs/`: Documentación del proyecto.
- `docker-compose.yml`: Orquestación de contenedores (Frontend, Backend, BBDD, Ollama).

## Cómo iniciar con Docker
1. Asegúrate de tener Docker corriendo.
2. Ejecuta en la raíz del proyecto:
   ```bash
   docker-compose up -d --build
   ```
3. El frontend estará disponible en `http://localhost:3000`.
4. La API (Backend) en `http://localhost:8000`.
5. La documentación de la API en `http://localhost:8000/docs`.

## Modelos Locales IA (Ollama)
El servicio usa Ollama para procesar los datos. Puedes necesitar descargar el modelo inicial si usas el contenedor de ollama por primera vez:
```bash
docker exec -it ollama ollama run llama3
```
