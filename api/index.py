from fastapi import FastAPI, Depends, Request
from api.consultation import Visit, consultation_summary # type: ignore
from .idea import get_idea_stream
from fastapi.middleware.cors import CORSMiddleware
from .shared import clerk_guard, HTTPAuthorizationCredentials
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

# Initialize the FastAPI application
app = FastAPI()

# Add CORS middleware (allows frontend to call backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

@app.get("/health")
def health_check():
    """Health check endpoint for AWS App Runner"""
    return {"status": "healthy"}