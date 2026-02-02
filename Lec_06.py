from fastapi import FastAPI, HTTPException ,Path
from schemas import GenreURLChoices, BandCreate, BandWithID
from typing import Annotated

app = FastAPI()

BANDS = [
    {"id": 1, "name": "The Kinks", "genre": "rock", "albums": []},
    {"id": 2, "name": "Aphex Twin", "genre": "electronic", "albums": []},
    {"id": 3, "name": "black sabbath", "genre": "metal", "albums": []},
    {"id": 4, "name": "Wu-Tang Clan", "genre": "hip-hop", "albums": []},
]

@app.get("/bands", response_model=list[BandWithID])
async def bands(genre: GenreURLChoices | None = None, 
                q: Annotated[str | None, Query=(max_length = 10)]= None):
    if genre:
        return [
            BandWithID(**b)
            for b in BANDS
            if b["genre"] == genre.value
        ]
    return [BandWithID(**b) for b in BANDS]


@app.get("/bands/{band_id}", response_model=BandWithID)
async def band(band_id:Annotated[int,Path(title="The band ID ")]):
    band = next((b for b in BANDS if b["id"] == band_id), None)
    if band is None:
        raise HTTPException(status_code=404, detail="band not found")
    return BandWithID(**band)


@app.post("/bands", response_model=BandWithID, status_code=201)
async def create_band(band_data: BandCreate):
    new_id = BANDS[-1]["id"] + 1 if BANDS else 1

    band = BandWithID(
        id=new_id,
        name=band_data.name,
        genre=band_data.genre.value,
        albums=band_data.albums
    ).model_dump()

    BANDS.append(band)
    return band
