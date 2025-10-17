from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}

@app.post("/login")
def login():
    return {"message": "Successful Login"}

@app.post("/register")
def login():
    return {"message": "Successful Register"}

