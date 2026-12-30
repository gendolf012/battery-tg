from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/battery")
def battery(level: int):
    print(f"Battery: {level}%")
    return {"received": level}
