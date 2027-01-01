from app.core.config import settings
async def generate(messages:list[dict],system:str|None=None)->str:
    if not settings.GROQ_API_KEY:
        return "[Local demo mode] NexusAI received your message. Add GROQ_API_KEY to .env to enable live Groq responses. " + messages[-1]["content"][:500]
    from groq import AsyncGroq
    client=AsyncGroq(api_key=settings.GROQ_API_KEY)
    payload=([{"role":"system","content":system}] if system else [])+messages
    result=await client.chat.completions.create(model=settings.GROQ_MODEL,messages=payload,temperature=0.2,max_tokens=1200)
    return result.choices[0].message.content or "I couldn't generate a response."
