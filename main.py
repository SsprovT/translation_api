from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio
from utils import translate


app = FastAPI()
origins = [ "0.0.0.0/0" ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, 
    allow_credentials=True,
    allow_methods=["*"],    
    allow_headers=["*"],
)
   

@app.get("/")
def translator():
    return {"message":"Welcome to translator app"}

@app.post("/translate")
def translate_text(text):
    result = asyncio.run(translate(text=text))
    return {"message":result}
    