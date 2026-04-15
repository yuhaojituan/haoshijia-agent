from fastapi import FastAPI

app = FastAPI(title="haoshijia-agent")


@app.get("/")
def health_check() -> dict:
    return {"status": "ok"}
