from fastapi import FastAPI, Depends

from api.consultation import Visit, consultation_summary # type: ignore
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

@app.post("/api/consultation")
async def consultation_route(
    visit: Visit,
    creds: HTTPAuthorizationCredentials = Depends(clerk_guard)
):
    """
    API endpoint to get a consultation summary.
    Authentication is handled by Clerk, and the core logic is in consultation_summary.
    """
    return await consultation_summary(visit, creds)

