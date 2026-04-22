from fastapi import APIRouter
from models.schemas import UserInput
from agent.intent_parser import parse_intent
from scheduler.appointment_service import handle_action
from memory.redis_store import save_session, get_session

router = APIRouter()

@router.post("/chat")
async def chat(input: UserInput):
    session = get_session(input.session_id)

    intent_data = await parse_intent(input.message, session)

    response = handle_action(intent_data, input.session_id)

    save_session(input.session_id, intent_data)

    return {"response": response}