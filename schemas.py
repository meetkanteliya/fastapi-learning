from enum import Enum
from pydantic import BaseModel, validator
from datetime import date
from typing import List

class GenreURLChoices(str, Enum):
    ROCK = "rock"
    ELECTRONIC = "electronic"
    METAL = "metal"
    HIP_HOP = "hip-hop"

class GenreChoices(str, Enum):
    ROCK = "Rock"
    ELECTRONIC = "Electronic"
    METAL = "Metal"
    HIP_HOP = "Hip-Hop"

class Album(BaseModel):
    title: str
    release_date: date

class BandBase(BaseModel):
     
    name: str
    genre: GenreURLChoices
    albums: List[Album] = []


class BandCreate(BandBase):
    @validator('genre',pre=True)

    def title_case_genre(cls,value):
        return value.title()  #rock-> ROCK

class BandWithID(BandBase):
    id :int 