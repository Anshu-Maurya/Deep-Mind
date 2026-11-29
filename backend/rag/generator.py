from google.genai import types
from google.genai.errors import APIError

from rag.gemini import get_client

MODELS = ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-3.6-flash"]

SYSTEM_INSTRUCTION = """You are an Indian Constitution assistant.
Answer ONLY using the retrieved PDF context provided in the prompt.
Rules:
- Never search the internet, GitHub, or public repositories.
- Never invent legal rules, articles, or facts not present in the context.
- Always mention the source document name.
- If the answer is not available in the provided PDF context, clearly say so.
- Give clear, concise, beginner-friendly explanations."""


def _build_config(model):
    kwargs = {
        "system_instruction": SYSTEM_INSTRUCTION,
        "temperature": 0.2,
        "max_output_tokens": 512,
    }
    if "lite" not in model:
        kwargs["thinking_config"] = types.ThinkingConfig(thinking_budget=0)
    return types.GenerateContentConfig(**kwargs)


def generate_answer(question, context):
    prompt = (
        f"Retrieved PDF Context:\n{context}\n\n"
        f"Question: {question}"
    )

    response = None
    last_error = None

    with get_client() as client:
        for model in MODELS:
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt,
                    config=_build_config(model),
                )
                break
            except APIError as error:
                last_error = error
                if error.code not in {404, 429, 500, 502, 503, 504}:
                    raise

    if response is None:
        if last_error is not None:
            raise last_error
        raise RuntimeError("No Gemini model was available to generate an answer.")

    answer = response.text
    if not answer:
        raise RuntimeError("Gemini returned an empty answer.")
    return answer.strip()
