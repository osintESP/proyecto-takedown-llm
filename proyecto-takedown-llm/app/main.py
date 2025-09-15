from fastapi import FastAPI

app = FastAPI(title="Takedown LLM", version="0.1")

@app.get("/")
def root():
    return {"msg": "API Takedown LLM operativa"}
