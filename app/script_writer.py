from openai import OpenAI
from app.config import settings

def generate_script(*, topic: str, niche: str, language: str, format: str, target_audience: str, key_points: list[str]) -> str:
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured.")
    client = OpenAI(api_key=settings.openai_api_key)
    duration = "35–55 seconds" if format == "short" else "6–9 minutes"
    prompt = f"""Create a completely original YouTube {format} script in {language}.
Topic: {topic}
Niche: {niche}
Audience: {target_audience}
Target spoken duration: {duration}
Required points: {key_points}

Return only spoken narration, without markdown, camera directions, or fabricated citations. Use an honest hook, natural spoken language, clear transitions, and a useful ending. Do not imitate a creator or reproduce existing videos, scripts, lyrics, or copyrighted text. Do not invent statistics, quotes, news, medical/legal/financial claims. Mark claims needing verification with [VERIFY]. Avoid misleading promises and filler."""
    response = client.chat.completions.create(model=settings.script_model,
        messages=[{"role":"system","content":"You are an original multilingual YouTube scriptwriter. Accuracy and originality come first."},
                  {"role":"user","content":prompt}], temperature=0.7)
    result = response.choices[0].message.content
    if not result:
        raise RuntimeError("The script provider returned an empty response.")
    return result.strip()
