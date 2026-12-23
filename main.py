from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI Application!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}