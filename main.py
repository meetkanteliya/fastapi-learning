from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import Base, Band
from middleware import register_middleware
from cors import register_cors
from background_tasks import router as bg_router    

app = FastAPI()

register_cors(app)
register_middleware(app)

app.include_router(bg_router)    

Base.metadata.create_all(bind=engine)

# DB session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/bands")
def create_band(name: str, genre: str, db: Session = Depends(get_db)):
    band = Band(name=name, genre=genre)
    db.add(band)
    db.commit()
    db.refresh(band)
    return band

@app.get("/bands")
def get_bands(db: Session = Depends(get_db)):
    return db.query(Band).all()
