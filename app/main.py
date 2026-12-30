from fastapi import FastAPI

app = FastAPI(
    title="CoriAnalyst API",
    description="AI-powered financial analytics platform",
    version="0.1.0",
)

@app.get("/")
def root():
    return{
        "message": "CoriAnalyst API",
        "version": "0.1.0"
    }