"""Central configuration for the Nurse Translator app.

Swap these model identifiers to trade off speed vs. quality. All models are
downloaded automatically from Hugging Face on first use and cached locally.
"""

# --- Speech-to-text (Whisper, MLX) ---------------------------------------
# Options (fast -> accurate):
#   mlx-community/whisper-tiny-mlx
#   mlx-community/whisper-base-mlx
#   mlx-community/whisper-small-mlx   (good default)
#   mlx-community/whisper-medium-mlx
#   mlx-community/whisper-large-v3-mlx
WHISPER_MODEL = "mlx-community/whisper-small-mlx"

# --- Structuring LLM (MLX) -----------------------------------------------
# Small instruct models that run comfortably on Apple Silicon:
#   mlx-community/Qwen2.5-3B-Instruct-4bit   (good default, fast)
#   mlx-community/Llama-3.2-3B-Instruct-4bit
#   mlx-community/Qwen2.5-7B-Instruct-4bit   (higher quality, more RAM)
LLM_MODEL = "mlx-community/Qwen2.5-3B-Instruct-4bit"

# Max tokens to generate for the structured message.
LLM_MAX_TOKENS = 600
