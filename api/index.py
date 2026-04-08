from fastapi import FastAPI, Depends
from .idea import get_idea_stream
from .shared import clerk_guard, HTTPAuthorizationCredentials

# Initialize the FastAPI application
app = FastAPI()

@app.get("/api/idea")
async def idea_route(creds: HTTPAuthorizationCredentials = Depends(clerk_guard)):
    """
    API endpoint to get a new business idea for AI Agents.
    Authentication is handled by Clerk, and the core logic is in get_idea_stream.
    """
    return await get_idea_stream(creds)