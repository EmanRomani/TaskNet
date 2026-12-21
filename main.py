from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message" : "Hello Worlds"}

#Testing & learning for FastAPIs
@app.get("/health")
async def status_health():
    return {
    "status": "healthy"
}

