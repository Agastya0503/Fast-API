from fastapi import FastAPI

app = FastAPI()

@app.get("/subtract")
def subtract(a: float, b: float):
    result = a - b
    return {"a": a, "b": b, "result": result}