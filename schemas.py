from pydantic import BaseModel
from datetime import date

class SeasonBase(BaseModel):
    no_of_races: int
    season_start_date: date
    season_end_date: date

class SeasonOut(SeasonBase):
    seasonId: int

    class Config:
        orm_mode = True


class CircuitBase(BaseModel):
    circuitName: str
    raceLocation: str
    circuitLength: float

class CircuitOut(CircuitBase):
    circuitId: int

    class Config:
        orm_mode = True


class RaceBase(BaseModel):
    seasonId: int
    circuitId: int
    raceDate: date

class RaceOut(RaceBase):
    raceId: int

    class Config:
        orm_mode = True
