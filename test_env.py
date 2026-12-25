import os
from dotenv import load_dotenv

load_dotenv(
    dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"),
    override=True
)

key = os.getenv("OPENAI_API_KEY")

print("Key exists:", bool(key))
print("Key length:", len(key) if key else 0)