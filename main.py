from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db, Base, engine
import models
import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI()

# ------------------ SEASONS ------------------

@app.get("/seasons", response_model=list[schemas.SeasonOut])
def get_seasons(db: Session = Depends(get_db)):
    return db.query(models.Season).all()

@app.post("/seasons", response_model=schemas.SeasonOut)
def create_season(season: schemas.SeasonBase, db: Session = Depends(get_db)):
    new_season = models.Season(**season.dict())
    db.add(new_season)
    db.commit()
    db.refresh(new_season)
    return new_season

# ------------------ CIRCUITS ------------------

@app.get("/circuits", response_model=list[schemas.CircuitOut])
def get_circuits(db: Session = Depends(get_db)):
    return db.query(models.Circuit).all()

@app.post("/circuits", response_model=schemas.CircuitOut)
def create_circuit(circuit: schemas.CircuitBase, db: Session = Depends(get_db)):
    new_circuit = models.Circuit(**circuit.dict())
    db.add(new_circuit)
    db.commit()
    db.refresh(new_circuit)
    return new_circuit

# ------------------ RACES ------------------

@app.get("/races", response_model=list[schemas.RaceOut])
def get_races(db: Session = Depends(get_db)):
    return db.query(models.Race).all()

@app.post("/races", response_model=schemas.RaceOut)
def create_race(race: schemas.RaceBase, db: Session = Depends(get_db)):
    new_race = models.Race(**race.dict())
    db.add(new_race)
    db.commit()
    db.refresh(new_race)
    return new_race
