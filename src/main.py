from fastapi import FastAPI, Request
from api.routes import router as person_router
from core.logging import setup_logging
import uvicorn

logger = setup_logging()

app = FastAPI(title="Person API")

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(
        f"method={request.method} "
        f"path={request.url.path} "
        f"user-agent={request.headers.get('user-agent')} "
        f"host={request.client.host if request.client else 'unknown'}"
    )

    response = await call_next(request)
    return response

@app.get("/health")
def health():
    logger.info("Health check called")
    return {"status": "ok"}

app.include_router(person_router)

    
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8080
    )    
