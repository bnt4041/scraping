# Documentación de Arquitectura

El sistema está diseñado como una aplicación web multicontenedor (Docker) orientada a la extracción, procesamiento (mediante IA local), almacenamiento y visualización de datos de precios de mercado de Vehículos de Ocasión (VO).

## Componentes Principales

1.  **Frontend (React + Vite)**
    *   **Propósito:** Interfaz de usuario para visualizar los vehículos escrapeados, ver estadísticas y gestionar el dashboard.
    *   **Tecnologías:** React, Tailwind CSS (para estilos rápidos y modernos), Recharts (para gráficos en el dashboard).

2.  **Backend (FastAPI)**
    *   **Propósito:** API RESTful que gestiona la comunicación entre el frontend, la base de datos, el scraper y el modelo LLM local.
    *   **Tecnologías:** FastAPI (Python), SQLAlchemy (ORM), Pydantic (Validación de datos).

3.  **Base de Datos (PostgreSQL)**
    *   **Propósito:** Almacenamiento persistente de los datos de vehículos extraídos (marca, modelo, año, precio, km, etc.) y de los análisis de IA.
    *   **Tecnologías:** PostgreSQL.

4.  **Servicio de Scraping**
    *   **Propósito:** Extraer datos públicos de portales de venta de VO.
    *   **Tecnologías:** Python (BeautifulSoup4 / Playwright o Selenium si requiere JS). Ejecutado a través de BackgroundTasks en FastAPI o como un script programado.

5.  **LLM Local (Ollama)**
    *   **Propósito:** Procesar texto no estructurado extraído de los anuncios (ej. "Coche en perfecto estado, siempre en garaje, un solo dueño") para extraer entidades estructuradas, evaluar el sentimiento o realizar análisis de precios comparativos.
    *   **Tecnologías:** Ollama ejecutándose en un contenedor (o en el host si hay dGPU) con modelos ligeros como `llama3` o `mistral`.

## Flujo de Datos

1.  El usuario (o un cron job) solicita iniciar un escaneo de VO a través del Frontend/API.
2.  El Backend encola la tarea de Scraper.
3.  El Scraper extrae anuncios (HTML/JSON) del portal objetivo.
4.  El Backend envía el texto de los anuncios al LLM Local (Ollama) para su limpieza y extracción de metadatos complejos.
5.  El Backend guarda el resultado limpio y estructurado en la Base de Datos PostgreSQL.
6.  El Frontend consulta la base de datos a través de FastAPI para mostrar el Dashboard actualizado de precios y tendencias de mercado de VO.
