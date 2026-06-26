from backend.llm_agent import generate_ai_feedback

feedback = generate_ai_feedback(
    focus_time=120,
    distraction_time=40,
    phone_count=5,
    productivity_score=75
)

print("\nAI Feedback:\n")
print(feedback)