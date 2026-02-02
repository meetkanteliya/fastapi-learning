from fastapi import FastAPI, HTTPException
from schemas import GenreURLChoices, Band

app = FastAPI()

BANDS = [
    {
        "id": 1,
        "name": "The Kinks",
        "genre": "rock",
        "albums": [
            {"title": "Face to Face", "release_date": "1966-10-28"}
        ],
    },
    {
        "id": 2,
        "name": "Aphex Twin",
        "genre": "electronic",
        "albums": [],
    },
    {
        "id": 3,
        "name": "Black Sabbath",
        "genre": "metal",
        "albums": [],
    },
    {
        "id": 4,
        "name": "Wu-Tang Clan",
        "genre": "hip-hop",
        "albums": [],
    },
]

@app.get("/bands", response_model=list[Band])
async def bands():
    return BANDS

@app.get("/bands/{band_id}", response_model=Band)
async def band(band_id: int):
    band = next((b for b in BANDS if b["id"] == band_id), None)
    if band is None:
        raise HTTPException(status_code=404, detail="band not found")
    return band

@app.get("/bands/genre/{genre}", response_model=list[Band])
async def bands_for_genre(genre: GenreURLChoices):
    return [b for b in BANDS if b["genre"] == genre.value]
