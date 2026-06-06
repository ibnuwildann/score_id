from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.services.thesportsdb import TheSportsDBService

app = FastAPI(title="FootballPedia API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the service
sportsdb_service = TheSportsDBService()


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/api/leagues")
async def get_leagues():
    """Get all leagues from TheSportsDB."""
    try:
        leagues = await sportsdb_service.get_all_leagues()
        return {"leagues": leagues}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
