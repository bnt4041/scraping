FROM python:3.10-slim

WORKDIR /app

# Install dependencies for scraping (Playwright/Chrome might need some system dependencies, but we'll start with BeautifulSoup which is simpler)
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
