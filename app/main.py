from fastapi import FastAPI
from app.api.v1.routes import router

app = FastAPI(
    title="AI Places Assistant",
    version="1.0.0"
)

#SERVICE ENDPOINT
app.include_router(router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {
        "messages": "AI Places Assistant",
        'docs': '/docs'
    }