from fastapi import FastAPI

app=FastAPI()

@app.get('/')

async def  index() -> dict[str,str]:
    return {'message':'hello world!!'}

@app.get('/about')

async def  about() ->str:
    return {'message':'this is the compney is made by meet ohk !! '}