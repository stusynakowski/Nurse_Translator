"""Nurse Translator — record, transcribe, and structure a message for a doctor.

Run with:  python app.py
Everything runs locally on your Mac. No audio or text leaves the machine.
"""

from __future__ import annotations

import gradio as gr

from structure import structure_message
from transcribe import transcribe


def do_transcribe(audio_path: str) -> str:
    """Transcribe recorded audio to editable text."""
    if not audio_path:
        raise gr.Error("Please record or upload some audio first.")
    return transcribe(audio_path)


def do_structure(transcript: str, context: str) -> str:
    """Structure the (edited) transcript into a doctor message."""
    if not transcript or not transcript.strip():
        raise gr.Error("There is no transcript to structure yet.")
    return structure_message(transcript, context)


def do_both(audio_path: str, context: str):
    """Transcribe then structure in one click."""
    transcript = do_transcribe(audio_path)
    message = structure_message(transcript, context)
    return transcript, message


with gr.Blocks(title="Nurse Translator") as demo:
    gr.Markdown(
        "# 🩺 Nurse Translator\n"
        "Record a quick spoken note about a patient. It is transcribed and "
        "restructured into a clear message for the doctor — all locally on this Mac."
    )

    with gr.Row():
        with gr.Column(scale=1):
            audio = gr.Audio(
                sources=["microphone", "upload"],
                type="filepath",
                label="1. Record your note",
            )
            context = gr.Textbox(
                label="Optional context (patient name, room, etc.)",
                placeholder="e.g. Jane Doe, Room 214",
                lines=1,
            )
            with gr.Row():
                transcribe_btn = gr.Button("Transcribe")
                run_btn = gr.Button("Transcribe + Structure", variant="primary")

        with gr.Column(scale=1):
            transcript = gr.Textbox(
                label="2. Transcript (edit if needed)",
                lines=6,
            )
            structure_btn = gr.Button("Structure message from transcript ⬇")
            message = gr.Markdown(label="3. Message for the doctor")
            message_raw = gr.Textbox(
                label="Message (plain text, copyable)",
                lines=8,
            )

    def _structure_both_outputs(transcript_text: str, context_text: str):
        out = do_structure(transcript_text, context_text)
        return out, out

    def _both_all_outputs(audio_path: str, context_text: str):
        transcript_text, out = do_both(audio_path, context_text)
        return transcript_text, out, out

    transcribe_btn.click(do_transcribe, inputs=audio, outputs=transcript)
    structure_btn.click(
        _structure_both_outputs,
        inputs=[transcript, context],
        outputs=[message, message_raw],
    )
    run_btn.click(
        _both_all_outputs,
        inputs=[audio, context],
        outputs=[transcript, message, message_raw],
    )


if __name__ == "__main__":
    demo.launch(inbrowser=True, theme=gr.themes.Soft())
