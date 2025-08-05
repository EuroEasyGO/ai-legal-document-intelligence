from fastapi import FastAPI
from routers import documents

app = FastAPI()
app.include_router(documents.router)

@app.get("/")
def root():
    return {"message": "AI Legal Document Intelligence API"}
