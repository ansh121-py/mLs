from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def home():
    print("Home")
    return "Home"
