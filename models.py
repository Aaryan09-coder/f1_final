from sqlalchemy import Column, BigInteger, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Season(Base):
    __tablename__ = "Season"

    seasonId = Column(BigInteger, primary_key=True, index=True)
    no_of_races = Column(Integer, nullable=False)
    season_start_date = Column(Date, nullable=False)
    season_end_date = Column(Date, nullable=False)

    races = relationship("Race", back_populates="season")


class Circuit(Base):
    __tablename__ = "Circuit"

    circuitId = Column(BigInteger, primary_key=True, index=True)
    circuitName = Column(String(100), nullable=False)
    raceLocation = Column(String(100), nullable=False)
    circuitLength = Column(DECIMAL(6,2), nullable=False)

    races = relationship("Race", back_populates="circuit")


class Race(Base):
    __tablename__ = "Race"

    raceId = Column(BigInteger, primary_key=True, index=True)
    seasonId = Column(BigInteger, ForeignKey("Season.seasonId"))
    circuitId = Column(BigInteger, ForeignKey("Circuit.circuitId"))
    raceDate = Column(Date, nullable=False)

    season = relationship("Season", back_populates="races")
    circuit = relationship("Circuit", back_populates="races")
