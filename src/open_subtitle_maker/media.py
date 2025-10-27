from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from contextlib import AbstractContextManager
from pathlib import Path
from typing import Optional

SUPPORTED_AUDIO_SUFFIXES = {
    ".wav",
    ".mp3",
    ".m4a",
    ".flac",
    ".ogg",
    ".oga",
    ".opus",
    ".aac",
}


class AudioSource(AbstractContextManager):
    """
    Context manager that yields an audio file that can be consumed by engines.
    If the input is a video file, it will be converted to WAV via ffmpeg.
    """

    def __init__(
        self,
        input_path: Path,
        sample_rate: int = 16000,
        channels: int = 1,
    ):
        self.input_path = Path(input_path)
        self.sample_rate = sample_rate
        self.channels = channels
        self._temp_path: Optional[Path] = None

    def __enter__(self) -> Path:
        if is_audio_file(self.input_path):
            return self.input_path

        self._temp_path = self._convert_to_wav()
        return self._temp_path

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        if self._temp_path and self._temp_path.exists():
            try:
                self._temp_path.unlink()
            except OSError:
                pass
        self._temp_path = None

    def _convert_to_wav(self) -> Path:
        fd, temp_path = tempfile.mkstemp(suffix=".wav")
        os.close(fd)
        temp_file = Path(temp_path)
        extract_audio(
            self.input_path,
            temp_file,
            sample_rate=self.sample_rate,
            channels=self.channels,
        )
        return temp_file


def is_audio_file(path: Path) -> bool:
    return path.suffix.lower() in SUPPORTED_AUDIO_SUFFIXES


def extract_audio(
    input_path: Path,
    output_path: Path,
    sample_rate: int = 16000,
    channels: int = 1,
) -> None:
    """
    Use ffmpeg to extract/convert audio from a media file.
    """
    input_path = Path(input_path)
    output_path = Path(output_path)

    ffmpeg_binary = shutil.which("ffmpeg")
    if not ffmpeg_binary:
        raise RuntimeError("ffmpeg is required but was not found in PATH.")

    command = [
        ffmpeg_binary,
        "-y",
        "-i",
        str(input_path),
        "-ac",
        str(channels),
        "-ar",
        str(sample_rate),
        str(output_path),
    ]

    try:
        subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
        )
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(
            f"ffmpeg failed to process '{input_path}': {exc.stderr.decode('utf-8', errors='ignore')}"
        ) from exc
