# 🩺 Nurse Translator

A small, fully-local app that lets a nurse record a spoken note about a patient,
transcribes it, and restructures it into a clear message for a doctor.

Everything runs on your Mac — **no audio or text leaves the machine**, which
makes it suitable for handling sensitive patient information.

> ⚠️ This is a helper/drafting tool, not a medical device. Always review the
> generated message before sending it.

## Stack

| Part          | Tool                              | Notes                          |
| ------------- | --------------------------------- | ------------------------------ |
| Transcription | [`mlx-whisper`](https://github.com/ml-explore/mlx-examples/tree/main/whisper) | Whisper on Apple Silicon (MLX) |
| Structuring   | [`mlx-lm`](https://github.com/ml-explore/mlx-lm) | Small local LLM (MLX)          |
| UI            | [Gradio](https://www.gradio.app/) | Built-in mic recording widget  |

## Setup

Already done in this workspace, but to reproduce from scratch:

```bash
brew install python@3.12 ffmpeg
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
source .venv/bin/activate
python app.py
```

The UI opens in your browser. On **first run**, the Whisper and LLM models are
downloaded from Hugging Face and cached (a few GB total); later runs are fast.

## How it works

1. **Record** a spoken note (mic widget) — optionally add patient name/room.
2. **Transcribe** — `mlx-whisper` converts speech to editable text.
3. **Structure** — a small local LLM rewrites it into:
   - **Patient**
   - **Urgency**
   - **Status / Concern**
   - **Request** (what you want the doctor to do)

You can edit the transcript and re-structure without re-recording.

## Customize / extend

- Swap models (speed vs. quality) in [`config.py`](config.py).
- Change the doctor-message format by editing `SYSTEM_PROMPT` in
  [`structure.py`](structure.py).
- The UI lives in [`app.py`](app.py) (Gradio `Blocks`), designed to be easy to
  add tabs, fields, or export buttons to.

## Files

- `app.py` — Gradio UI and orchestration
- `transcribe.py` — speech-to-text
- `structure.py` — LLM structuring + prompt
- `config.py` — model selection and settings
