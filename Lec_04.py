from fastapi import FastAPI, HTTPException
from schemas import GenreURLChoices, Band

app = FastAPI()

BANDS = [
    {
        "id": 1,
        "name": "The Kinks",
        "genre": "rock",
        "albums": [{"title": "Face to Face", "release_date": "1966-10-28"}],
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
async def bands(
    genre: GenreURLChoices | None = None,
    has_albums: bool = False,
):
    band_list = [Band(**b) for b in BANDS]

    if genre:
        band_list = [
            b for b in band_list
            if b.genre.value == genre.value
        ]

    if has_albums:
        band_list = [
            b for b in band_list
            if len(b.albums) > 0
        ]

    return band_list


@app.get("/bands/{band_id}", response_model=Band)
async def band(band_id: int):
    band = next((b for b in BANDS if b["id"] == band_id), None)
    if band is None:
        raise HTTPException(status_code=404, detail="band not found")
    return Band(**band)
