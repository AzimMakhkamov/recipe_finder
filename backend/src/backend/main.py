from fastapi import FastAPI

from src.backend.app.v1.recipes import router as recipe_router

app = FastAPI(
    title="Recipe Finder",
    description="База знаний рецептов",
    version="0.1.0",
    # docs_url="/docs",
    # redoc_url="/redoc",
)


@app.get("/")
async def root():
    return {"message": "Recipe Finder is running"}


@app.get("/health")
async def health_check():
    return {"status": "ok", "version": "0.1.0"}


app.include_router(recipe_router, prefix="/api/v1")