from pydantic import BaseModel
from fastapi import HTTPException
from fastapi.responses import StreamingResponse
from .shared import HTTPAuthorizationCredentials, client, event_stream, validate_premium_plan

class Visit(BaseModel):
    patient_name: str
    date_of_visit: str
    notes: str


system_prompt = """
You are provided with notes written by a doctor from a patient's visit.
Your job is to summarize the visit for the doctor and provide an email.
Reply with exactly three sections with the headings:
### Summary of visit for the doctor's records
### Next steps for the doctor
### Draft of email to patient in patient-friendly language
"""


def user_prompt_for(visit: Visit) -> str:
    return f"""Create the summary, next steps and draft email for:
Patient Name: {visit.patient_name}
Date of Visit: {visit.date_of_visit}
Notes:
{visit.notes}"""


async def consultation_summary(
    visit: Visit,
    creds: HTTPAuthorizationCredentials
):
    try:
        validate_premium_plan(creds)
    
        prompt = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt_for(visit)}
        ]
        stream = client.chat.completions.create(model="gpt-4.1-nano", messages=prompt, stream=True)
        return StreamingResponse(event_stream(stream), media_type="text/event-stream")
    except Exception as e:
        print(f"Error processing consultation summary request: {e}")
        raise HTTPException(status_code=500, detail="Internal server error") # Re-raise as HTTPException for FastAPI to handle