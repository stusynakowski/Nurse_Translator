"""Turn a raw nurse dictation into a structured message for a doctor.

Uses a small local LLM via mlx-lm. The model is loaded lazily and cached so
the first structuring call pays the load cost and subsequent calls are fast.
"""

from __future__ import annotations

from functools import lru_cache

from mlx_lm import generate, load

from config import LLM_MAX_TOKENS, LLM_MODEL

SYSTEM_PROMPT = """You are a clinical communication assistant. A nurse dictates \
a rough, spoken message about a patient. Rewrite it as a clear, concise, \
professional message addressed to the patient's doctor.

Rules:
- Use ONLY information present in the dictation. Never invent vital signs, \
medications, names, or facts. If something important is missing, write \
"[not stated]".
- Keep clinical terminology accurate; fix obvious speech-to-text errors only \
when the intended clinical term is unambiguous.
- Be brief and skimmable. A busy physician should grasp it in seconds.
- Do not add a diagnosis or treatment plan unless the nurse stated one.

Respond in exactly this Markdown format:

**Patient:** <name / room / identifier, or [not stated]>
**Urgency:** <Routine | Prompt | Urgent>
**Status / Concern:**
<1-4 short sentences describing the patient's current status and the concern>
**Request:**
<what the nurse is asking the doctor to do or decide>
"""


@lru_cache(maxsize=1)
def _load_model():
    """Load and cache the LLM and tokenizer (first call is slow)."""
    return load(LLM_MODEL)


def structure_message(transcript: str, context: str = "") -> str:
    """Structure a raw transcript into a doctor-facing message.

    Args:
        transcript: The (possibly edited) transcribed dictation.
        context: Optional extra context, e.g. patient name/room, from the UI.

    Returns:
        A Markdown-formatted message for the doctor.
    """
    transcript = (transcript or "").strip()
    if not transcript:
        return ""

    model, tokenizer = _load_model()

    user_content = f"Nurse dictation:\n{transcript}"
    if context.strip():
        user_content += f"\n\nAdditional context: {context.strip()}"

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]
    prompt = tokenizer.apply_chat_template(messages, add_generation_prompt=True)

    response = generate(
        model,
        tokenizer,
        prompt=prompt,
        max_tokens=LLM_MAX_TOKENS,
        verbose=False,
    )
    return response.strip()
