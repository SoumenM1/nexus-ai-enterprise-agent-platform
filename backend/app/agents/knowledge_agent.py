from app.llm.groq_client import generate
from app.llm.prompts import SYSTEM_PROMPT


async def knowledge_answer(question: str, context: str) -> str:
    prompt = (
        SYSTEM_PROMPT
        + "\nUse the following user-owned knowledge when relevant:\n"
        + (context or "No matching documents were found.")
    )
    return await generate([{"role": "user", "content": question}], prompt)
