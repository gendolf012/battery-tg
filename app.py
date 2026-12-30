from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/battery")
async def battery(request: Request):
    data = await request.json()
    level = data.get("level")
    print(f"Battery: {level}%")
    return {"received": level}
