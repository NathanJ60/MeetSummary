"""Audio transcription using Groq Whisper API."""

from groq import Groq

from .audio_utils import needs_splitting, split_audio, cleanup_chunks


def transcribe_file(client: Groq, file_path: str, language: str | None = None) -> str:
    """
    Transcribe a single audio file using Groq Whisper.

    Args:
        client: Groq client instance
        file_path: Path to the audio file
        language: Optional language code (e.g., 'fr', 'en')

    Returns:
        Transcribed text
    """
    with open(file_path, "rb") as audio_file:
        params = {
            "file": (file_path, audio_file.read()),
            "model": "whisper-large-v3-turbo",
            "response_format": "text",
        }
        if language:
            params["language"] = language

        transcription = client.audio.transcriptions.create(**params)

    return transcription


def transcribe(client: Groq, file_path: str, language: str | None = None) -> str:
    """
    Transcribe an audio file, automatically splitting if too large.

    Args:
        client: Groq client instance
        file_path: Path to the audio file
        language: Optional language code (e.g., 'fr', 'en')

    Returns:
        Complete transcribed text
    """
    if not needs_splitting(file_path):
        return transcribe_file(client, file_path, language)

    print(f"File exceeds 25MB, splitting into chunks...")
    chunks = split_audio(file_path)
    print(f"Split into {len(chunks)} chunks")

    transcriptions = []
    for i, chunk_path in enumerate(chunks):
        print(f"Transcribing chunk {i + 1}/{len(chunks)}...")
        text = transcribe_file(client, chunk_path, language)
        transcriptions.append(text)

    cleanup_chunks(chunks)

    return " ".join(transcriptions)
