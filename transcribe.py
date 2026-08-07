"""Speech-to-text using mlx-whisper (Apple Silicon optimized)."""

from __future__ import annotations

import mlx_whisper

from config import WHISPER_MODEL


def transcribe(audio_path: str) -> str:
    """Transcribe an audio file to plain text.

    Args:
        audio_path: Path to an audio file (wav/mp3/m4a/etc.). Gradio's
            microphone widget provides a temporary wav file path.

    Returns:
        The transcribed text, stripped of leading/trailing whitespace.
    """
    if not audio_path:
        return ""

    result = mlx_whisper.transcribe(audio_path, path_or_hf_repo=WHISPER_MODEL)
    return result.get("text", "").strip()
