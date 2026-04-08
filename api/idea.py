from fastapi import HTTPException
from fastapi.responses import StreamingResponse
from openai import OpenAI # type: ignore
from .shared import HTTPAuthorizationCredentials, client, event_stream, validate_premium_plan

async def get_idea_stream(creds: HTTPAuthorizationCredentials):
    """
    Generates a new business idea for AI Agents and streams the response.
    Requires a premium subscription plan.
    """
    try:
        user_id = creds.decoded["sub"]  # User ID from JWT
        subscription_plan = creds.decoded.get("pla", "u:free_user")

        print(f"User ID: {user_id}, Subscription Plan: {subscription_plan}")

        validate_premium_plan(creds)

        prompt = [{"role": "user", "content": "Reply with a new business idea for AI Agents, formatted with headings, sub-headings and bullet points"}]
        stream = client.chat.completions.create(model="gpt-4.1-nano", messages=prompt, stream=True)

        return StreamingResponse(event_stream(stream), media_type="text/event-stream")
    except Exception as e:
        print(f"Error processing idea request: {e}")
        raise HTTPException(status_code=500, detail="Internal server error") # Re-raise as HTTPException for FastAPI to handle