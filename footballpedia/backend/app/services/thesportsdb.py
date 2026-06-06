import httpx
import os
from typing import Optional, Dict, Any, List


class TheSportsDBService:
    """Service for interacting with TheSportsDB API."""
    
    BASE_URL = "https://www.thesportsdb.com/api/v1/json/3"
    
    def __init__(self):
        self.api_key = os.getenv("THESPORTSDB_API_KEY")
        self.timeout = 30
    
    async def _make_request(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make an async request to TheSportsDB API."""
        url = f"{self.BASE_URL}/{endpoint}"
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
    
    async def get_all_leagues(self) -> List[Dict[str, Any]]:
        """Get all leagues from TheSportsDB."""
        data = await self._make_request("all_leagues.php")
        return data.get("countries", [])
    
    async def get_teams_by_league(self, league_id: str) -> List[Dict[str, Any]]:
        """Get all teams in a specific league."""
        data = await self._make_request(f"lookup_all_teams.php?id={league_id}")
        return data.get("teams", [])
    
    async def get_team_details(self, team_id: str) -> Optional[Dict[str, Any]]:
        """Get details for a specific team."""
        data = await self._make_request(f"lookupteam.php?id={team_id}")
        teams = data.get("teams", [])
        return teams[0] if teams else None
