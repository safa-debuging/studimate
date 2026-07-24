import os
from dotenv import load_dotenv
from openai import OpenAI


# Load .env
load_dotenv()


# Ambil API Key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY belum diatur di file .env")


# OpenRouter Client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)


def ask_ai(question: str):

    try:

        response = client.chat.completions.create(

            # Free model router OpenRouter
            model="openrouter/free",

            messages=[
                {
                    "role": "system",
                    "content": (
                        "Kamu adalah StudyMate AI, "
                        "asisten belajar untuk mahasiswa. "
                        "Jawab menggunakan bahasa Indonesia yang jelas, "
                        "mudah dipahami, dan berikan penjelasan yang membantu."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ],

            temperature=0.7,
            max_tokens=1000

        )


        return response.choices[0].message.content


    except Exception as e:

        print("OPENROUTER ERROR:", e)

        return "Maaf, AI sedang mengalami gangguan."