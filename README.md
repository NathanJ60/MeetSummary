# MeetSummary

Transcribe and summarize your meetings from audio files using **Groq API** (Whisper + LLM).

## Features

- **Audio Transcription**: Uses Groq's Whisper Large V3 Turbo for fast, accurate transcription
- **Automatic Chunking**: Handles files larger than 25MB by splitting them automatically
- **Meeting Summary**: Generates structured summaries with key points, decisions, and action items
- **Multi-format Support**: Works with m4a, mp3, wav, mp4, webm, and more
- **Multi-language**: Supports transcription in multiple languages

## Installation

```bash
# Clone the repository
git clone https://github.com/NathanJ60/MeetSummary.git
cd MeetSummary

# Install dependencies
pip install -r requirements.txt

# For audio splitting (if using large files), install ffmpeg:
# macOS: brew install ffmpeg
# Ubuntu: sudo apt install ffmpeg
```

## Configuration

1. Get your Groq API key from [console.groq.com](https://console.groq.com)
2. Create a `.env` file:

```bash
cp .env.example .env
# Edit .env and add your API key
```

## Usage

```bash
# Basic usage - transcribe and summarize
python main.py meeting.m4a

# Save output to file
python main.py meeting.m4a -o summary.md

# Specify language (for better accuracy)
python main.py meeting.m4a -l fr

# Transcription only (no summary)
python main.py meeting.m4a --transcript-only
```

## Output

The tool generates a structured summary including:

- **General Summary**: Overview of the meeting
- **Key Points**: Main topics discussed
- **Decisions Made**: Important decisions that were taken
- **Action Items**: Tasks assigned with responsible parties
- **Next Steps**: What's planned next

---

*Powered by [Groq](https://groq.com) - Whisper Large V3 Turbo for transcription, Llama 3.3 70B for summarization*
