import os

from dotenv import load_dotenv
from openai import OpenAI

# load env
load_dotenv()

# openrouter client
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def generate_ai_feedback(
    focus_time,
    distraction_time,
    phone_count,
    productivity_score
):

    prompt = f"""
    You are an AI productivity coach.

    Analyze this productivity data and give:
    - short feedback
    - motivational advice
    - practical suggestions

    Productivity Data:

    Focus Time: {focus_time:.1f} sec
    Distraction Time: {distraction_time:.1f} sec
    Phone Usage Count: {phone_count}
    Productivity Score: {productivity_score:.1f}%
    """

    try:

        response = client.chat.completions.create(
            model="moonshotai/kimi-k2.7-code",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=150
        )

        return str(response.choices[0].message.content)

    except Exception as e:

        print("LLM Error:", e)

        return (
            "Stay focused and avoid distractions 😤"
        )