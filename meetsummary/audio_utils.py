"""Audio utilities for splitting large files using ffmpeg."""

import os
import subprocess
import tempfile
import json


MAX_FILE_SIZE_MB = 25


def get_file_size_mb(file_path: str) -> float:
    """Get file size in megabytes."""
    return os.path.getsize(file_path) / (1024 * 1024)


def needs_splitting(file_path: str) -> bool:
    """Check if file exceeds Groq's 25MB limit."""
    return get_file_size_mb(file_path) > MAX_FILE_SIZE_MB


def get_audio_duration(file_path: str) -> float:
    """Get audio duration in seconds using ffprobe."""
    cmd = [
        "ffprobe", "-v", "quiet", "-print_format", "json",
        "-show_format", file_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    data = json.loads(result.stdout)
    return float(data["format"]["duration"])


def split_audio(file_path: str, chunk_duration_sec: int = 600) -> list[str]:
    """
    Split audio file into chunks using ffmpeg.

    Args:
        file_path: Path to the audio file
        chunk_duration_sec: Duration of each chunk in seconds (default: 10 minutes)

    Returns:
        List of paths to the chunk files
    """
    total_duration = get_audio_duration(file_path)
    temp_dir = tempfile.mkdtemp(prefix="meetsummary_")
    chunks = []

    num_chunks = int(total_duration // chunk_duration_sec) + 1

    for i in range(num_chunks):
        start_time = i * chunk_duration_sec
        chunk_path = os.path.join(temp_dir, f"chunk_{i:03d}.mp3")

        cmd = [
            "ffmpeg", "-y", "-i", file_path,
            "-ss", str(start_time),
            "-t", str(chunk_duration_sec),
            "-acodec", "libmp3lame", "-ab", "128k",
            "-ar", "16000", "-ac", "1",
            chunk_path
        ]
        subprocess.run(cmd, capture_output=True)

        if os.path.exists(chunk_path) and os.path.getsize(chunk_path) > 0:
            chunks.append(chunk_path)

    return chunks


def cleanup_chunks(chunk_paths: list[str]) -> None:
    """Remove temporary chunk files."""
    for path in chunk_paths:
        try:
            os.remove(path)
        except OSError:
            pass

    if chunk_paths:
        try:
            os.rmdir(os.path.dirname(chunk_paths[0]))
        except OSError:
            pass
