from typing import List

from fastapi import APIRouter, Depends, HTTPException, Body
from langchain_core.messages import HumanMessage
from sqlalchemy.orm import Session
from models import Scenario, ScenarioStep, UserProgress, ChatMessage
from schemas import ChatRequest, ChatResponse, ScenarioListItem
from db import get_db
from ai import llm
import re

router = APIRouter()

@router.get("/scenarios", response_model=List[ScenarioListItem])
def list_scenarios(user_id: str, db: Session = Depends(get_db)):
    scenarios = db.query(Scenario).all()
    response = []

    for s in scenarios:
        steps = sorted(s.steps, key=lambda x: x.step_number)
        step_instructions = [step.instruction for step in steps]

        # Kullanıcının ilerlemesini sorgula
        progress = db.query(UserProgress).filter_by(user_id=user_id, scenario_id=s.id).first()
        completed = False
        if progress and progress.current_step >= len(steps):
            completed = True

        response.append(
            ScenarioListItem(
                id=s.id,
                title=s.title,
                steps=step_instructions,
                completed=completed,
                description=s.description,
                poster_url=s.poster_url,
                avatar_url=s.avatar_url
            )
        )
    return response

@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(get_db)):
    scenario = db.query(Scenario).filter(Scenario.id == req.scenario_id).first()
    if not scenario:
        raise HTTPException(status_code=404, detail="Scenario not found")

    progress = db.query(UserProgress).filter_by(user_id=req.user_id, scenario_id=req.scenario_id).first()
    if not progress:
        progress = UserProgress(user_id=req.user_id, scenario_id=req.scenario_id)
        db.add(progress)
        db.commit()
        db.refresh(progress)

    steps = sorted(scenario.steps, key=lambda x: x.step_number)

    # History'yi çek
    history = db.query(ChatMessage).filter_by(
        user_id=req.user_id, scenario_id=req.scenario_id
    ).order_by(ChatMessage.timestamp).all()

    history_text = "\n".join(
        f"{msg.role.upper()}: {msg.message}" for msg in history
    )

    if progress.current_step >= len(steps):
        db.add(
            ChatMessage(
            user_id=req.user_id,
            scenario_id=req.scenario_id,
            role="assistant",
            message="🎉 Congratulations! You have completed this scenario."
            )
        )
        db.add(
            ChatMessage(
                user_id=req.user_id,
                scenario_id=req.scenario_id,
                role="user",
                message=req.message
            )
        )
        db.commit()

        return ChatResponse(
            reply="🎉 Congratulations! You have completed this scenario.",
            score=progress.score,
            next_step="END",
            completed=True
        )

    step = steps[progress.current_step]

    prompt = f"""
    You are a waiter in a restaurant role-play scenario.
    The user is the customer.

    Scenario: {scenario.title}
    Conversation so far:
    {history_text or "No conversation yet."}

    Current step instruction: {step.instruction}
    Customer said: "{req.message}"

    Your job:
    1. Judge if the customer's message matches the expected step.
    2. If correct, give them a natural waiter reply in English that leads to the next step.
    3. If incorrect, gently correct them and hint what they should say.
       Hint: {step.hint or "Give a short suggestion"}.

    Respond as a waiter.
    note: If the user has corrected the error or is not yet ready to move on to the next step, "INCORRECT"
    At the end, explicitly say "CORRECT" or "INCORRECT".
    """

    ai_response = llm.invoke([HumanMessage(content=prompt)])
    lower_resp = ai_response.content.lower()
    score = 1 if "correct" in lower_resp else 0

    match = re.search(r'"([^"]+)"', ai_response.content)
    reply_text = match.group(1) if match else ai_response.content

    reply_text = reply_text.replace('CORRECT', '').replace('INCORRECT', '')

    # History'ye kaydet
    db.add(ChatMessage(user_id=req.user_id, scenario_id=req.scenario_id, role="user", message=req.message))
    db.add(ChatMessage(user_id=req.user_id, scenario_id=req.scenario_id, role="assistant", message=reply_text))

    # if score:
    #     progress.score += 1
    #     progress.current_step += 1

    db.commit()

    # completed = progress.current_step >= len(steps)
    # next_step = steps[progress.current_step].instruction if not completed else "END"

    if score:  # score zaten 1 = CORRECT, 0 = INCORRECT
        progress.score += 1
        progress.current_step += 1
        db.commit()
        completed = progress.current_step >= len(steps)
        next_step = steps[progress.current_step].instruction if not completed else "END"
    else:
        db.commit()
        completed = False
        next_step = steps[progress.current_step].instruction


    return ChatResponse(
        reply=reply_text,
        score=progress.score,
        next_step=next_step,
        completed=completed
    )

@router.get("/history/{user_id}/{scenario_id}")
def get_chat_history(user_id: str, scenario_id: int, db: Session = Depends(get_db)):
    history = db.query(ChatMessage).filter_by(
        user_id=user_id, scenario_id=scenario_id
    ).order_by(ChatMessage.timestamp).all()

    progress = db.query(UserProgress).filter_by(user_id=user_id, scenario_id=scenario_id).first()
    steps_count = db.query(ScenarioStep).filter_by(scenario_id=scenario_id).count()
    completed = progress.current_step >= steps_count if progress else False

    return {
        "completed": completed,
        "history": [
            {"role": msg.role, "message": msg.message, "timestamp": msg.timestamp.isoformat()}
            for msg in history
        ]
    }

@router.post("/restart")
def restart_scenario(user_id: str = Body(...), scenario_id: int = Body(...), db: Session = Depends(get_db)):
    progress = db.query(UserProgress).filter_by(user_id=user_id, scenario_id=scenario_id).first()
    if not progress:
        raise HTTPException(status_code=404, detail="No progress found for this scenario")

    progress.current_step = 0
    progress.score = 0

    db.query(ChatMessage).filter_by(user_id=user_id, scenario_id=scenario_id).delete()

    db.commit()
    return {
        "message": "Scenario restarted successfully, history cleared.",
        "current_step": progress.current_step,
        "score": progress.score
    }

