#!/usr/bin/env python3
"""MeetSummary - Transcribe and summarize meetings from audio files."""

import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

from meetsummary.transcriber import transcribe
from meetsummary.summarizer import summarize


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe and summarize meetings from audio files using Groq API"
    )
    parser.add_argument("audio_file", help="Path to the audio file (m4a, mp3, wav, etc.)")
    parser.add_argument("-l", "--language", help="Language code (e.g., 'fr', 'en')", default=None)
    parser.add_argument("-o", "--output", help="Output file path (default: stdout)")
    parser.add_argument("--transcript-only", action="store_true", help="Only output transcription, no summary")
    parser.add_argument("--summary-only", action="store_true", help="Only output summary (requires existing transcript)")

    args = parser.parse_args()

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY not found. Set it in .env or as environment variable.", file=sys.stderr)
        sys.exit(1)

    if not Path(args.audio_file).exists():
        print(f"Error: File not found: {args.audio_file}", file=sys.stderr)
        sys.exit(1)

    client = Groq(api_key=api_key)

    print(f"Processing: {args.audio_file}", file=sys.stderr)

    # Transcription
    print("Transcribing audio...", file=sys.stderr)
    transcription = transcribe(client, args.audio_file, args.language)

    if args.transcript_only:
        output = transcription
    else:
        # Summary
        print("Generating summary...", file=sys.stderr)
        summary = summarize(client, transcription)
        output = f"# Meeting Summary\n\n{summary}\n\n---\n\n# Full Transcription\n\n{transcription}"

    # Output
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Output saved to: {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
