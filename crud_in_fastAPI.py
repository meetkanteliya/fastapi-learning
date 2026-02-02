from fastapi import FastAPI, HTTPException
from schemas import Band, BandCreate

app = FastAPI()

# Fake database (list)
BANDS_DB: list[Band] = [
    {"id": 1, "name": "The Kinks", "genre": "Rock"},
    {"id": 2, "name": "Aphex Twin", "genre": "Electronic"},
    {"id": 3, "name": "black sabbath", "genre": "metal"},
    {"id": 4, "name": "Wu-Tang Clan", "genre": "Hip-Hop"},
]

 
# READ ALL
 
@app.get("/bands", response_model=list[Band])
def get_bands():
    return BANDS_DB


 
# READ ONE
 
@app.get("/bands/{band_id}", response_model=Band)
def get_band(band_id: int):
    for band in BANDS_DB:
        if band.id == band_id:
            return band
    raise HTTPException(status_code=404, detail="Band not found")


 
# CREATE
 
@app.post("/bands", response_model=Band, status_code=201)
def create_band(band: BandCreate):
    new_id = BANDS_DB[-1].id + 1 if BANDS_DB else 1
    new_band = Band(id=new_id, **band.dict())
    BANDS_DB.append(new_band)
    return new_band


 
# UPDATE
 
@app.put("/bands/{band_id}", response_model=Band)
def update_band(band_id: int, updated_band: BandCreate):
    for index, band in enumerate(BANDS_DB):
        if band.id == band_id:
            BANDS_DB[index] = Band(id=band_id, **updated_band.dict())
            return BANDS_DB[index]
    raise HTTPException(status_code=404, detail="Band not found")


 
# DELETE
 
@app.delete("/bands/{band_id}", status_code=204)
def delete_band(band_id: int):
    for band in BANDS_DB:
        if band.id == band_id:
            BANDS_DB.remove(band)
            return
    raise HTTPException(status_code=404, detail="Band not found")
