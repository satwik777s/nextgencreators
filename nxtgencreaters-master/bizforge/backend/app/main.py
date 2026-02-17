from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI()

# find frontend folder
BASE_DIR = os.path.dirname(__file__)
FRONTEND_DIR = os.path.join(BASE_DIR, "../../frontend")

# serve css and js
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

# show index.html
@app.get("/")
def home():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))
