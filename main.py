from fastapi  import FastAPI 

app = FastAPI()

@app.get('/')

async def index() -> dict[str, str]:
    return {
       "message":"hello world"
    }

@app.get('/about')
async def about():
    return {
        "message": "This is the about page"
    }