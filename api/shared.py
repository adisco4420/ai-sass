import os
from fastapi import HTTPException
from fastapi_clerk_auth import ClerkConfig, ClerkHTTPBearer, HTTPAuthorizationCredentials # type: ignore
from dotenv import load_dotenv
from openai import OpenAI # type: ignore

# Load environment variables from .env file, allowing overrides from the system environment
load_dotenv(override=True)

# Clerk authentication configuration
clerk_config = ClerkConfig(jwks_url=os.getenv("CLERK_JWKS_URL"))
clerk_guard = ClerkHTTPBearer(clerk_config)

client = OpenAI()

def validate_premium_plan(creds: HTTPAuthorizationCredentials):
    """
    Checks if the user has a premium subscription and raises an error if not.
    """
    user_id = creds.decoded["sub"]  # User ID from JWT
    
    subscription_plan = creds.decoded.get("pla", "u:free_user")
    
    print(f"User ID: {user_id}, Subscription Plan: {subscription_plan}")
    
    if subscription_plan == "u:free_user":
        raise HTTPException(status_code=403, detail="Upgrade to premium to access this feature.")


def event_stream(stream):
    """
    Generator function to format OpenAI stream chunks for Server-Sent Events (SSE).
    """
    for chunk in stream:
        text = chunk.choices[0].delta.content
        if text:
            lines = text.split("\n")
            for line in lines[:-1]:
                yield f"data: {line}\n\n"
                yield "data:  \n" # Empty data line, as per original implementation
            yield f"data: {lines[-1]}\n\n"
