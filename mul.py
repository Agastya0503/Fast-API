from fastapi import FastAPI

app = FastAPI()

@app.get("/multiply")
def multiply(a: float, b: float):
    result = a * b
    return {"a": a, "b": b, "result": result}
