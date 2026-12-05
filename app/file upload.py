from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

app=FastAPI()

#step1: Ensure Uploads Folder exist
UPLOAD_DIR="uploads"

if not  os.path.exists(UPLOAD_DIR):
    os.mkdir(UPLOAD_DIR)
  
#step2: Static file set-up
# URL: HTTP://127.0.0.1:8000/FILES/<FILENAME>
app.mount("/files",StaticFiles(directory=UPLOAD_DIR),name="files")

#step3: Upload File API
@app.post("/Upload-File")
def upload_file(file:UploadFile = File(...)):
    filename=file.filename
    file_path=os.path.join(UPLOAD_DIR,filename)

    if not filename:
        raise HTTPException(status_code=400,detail="File Not Selected")
    
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

        return{
            "message":"File Uploaded successfully",
            "filename":filename,
            "file_url" : f"http://127.0.0.1:8000/files/{filename}",
        }

#step$: Get File URL API

@app.get("/file/{filename}")
def get_file(filename:str):
    file_path=os.path.join(UPLOAD_DIR,filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404 ,detail="File Not Found")
    
    return{
        "fie_url":f"http://127.0.0.1:8000/files/{filename}"
    }


@app.get("/")
def home():
    return {
        "message":"File is Uploaded API Running"
    }