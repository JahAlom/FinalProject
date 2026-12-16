#Jahurul Alom
#IS_601 Final Project

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Dosa Restauraunt API"}
