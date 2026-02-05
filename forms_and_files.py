from fastapi import FastAPI, Form, File, UploadFile

app = FastAPI()


  
@app.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...)
):
    return {
        "username": username,
        "message": "Login successful"
    }


 
@app.post("/upload-file")
async def upload_file(
    file: UploadFile = File(...)
):
    return {
        "filename": file.filename,
        "content_type": file.content_type
    }


 
@app.post("/upload-profile")
async def upload_profile(
    name: str = Form(...),
    age: int = Form(...),
    profile_pic: UploadFile = File(...)
):
    return {
        "name": name,
        "age": age,
        "profile_pic": profile_pic.filename
    }
