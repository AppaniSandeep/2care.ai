import json
from services.llm_service import call_llm
from agent.prompts import SYSTEM_PROMPT

async def parse_intent(message, session):
    prompt = f"""
{SYSTEM_PROMPT}

User: {message}
Previous Context: {session}

Return JSON only.
"""

    response = await call_llm(prompt)

    try:
        return json.loads(response)
    except:
        return {"intent": "unknown"}