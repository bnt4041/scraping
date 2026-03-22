from fastapi import FastAPI, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database import get_db, engine, Base
from app.models.car import Car
from app.scraper.scraper import scrape_cars

# Crea las tablas (idealmente usaríamos Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="VO Market Pricing API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ScrapeRequest(BaseModel):
    target_url: str

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API VO Market Pricing"}

@app.post("/api/scrape")
def trigger_scrape(request: ScrapeRequest, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    background_tasks.add_task(scrape_cars, db, request.target_url)
    return {"message": "Scraping encolado correctamente."}

@app.get("/api/cars")
def get_cars(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    cars = db.query(Car).offset(skip).limit(limit).all()
    return cars

@app.get("/api/stats")
def get_stats(db: Session = Depends(get_db)):
    total = db.query(Car).count()
    prices = [c.price for c in db.query(Car).filter(Car.price.isnot(None)).all()]
    avg_price = sum(prices) / len(prices) if prices else 0
    return {
        "total_cars": total,
        "average_price": round(avg_price, 2)
    }
