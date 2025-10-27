from __future__ import annotations

import wave
from pathlib import Path

import pytest

from open_subtitle_maker.pipeline import PipelineOutput, transcribe_to_subtitle
from open_subtitle_maker.subtitle import SubtitleSegment, TranscriptionResult
from open_subtitle_maker.engines.base import TranscriptionEngine


class DummyEngine(TranscriptionEngine):
    def __init__(self):
        super().__init__(model_name="dummy", device="cpu")

    def transcribe(self, audio_path: Path, language=None, task: str = "transcribe"):
        segments = [
            SubtitleSegment(index=1, start=0.0, end=1.0, text="Dummy line one."),
            SubtitleSegment(index=2, start=1.0, end=2.0, text="Dummy line two."),
        ]
        return TranscriptionResult(
            segments=segments,
            text=" ".join(segment.text for segment in segments),
            language="en",
            info={"engine": "dummy"},
        )


def create_silent_wav(path: Path, duration_seconds: float = 1.0) -> None:
    sample_rate = 16000
    total_frames = int(sample_rate * duration_seconds)
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)  # 16-bit audio
        wav.setframerate(sample_rate)
        wav.writeframes(b"\x00\x00" * total_frames)


def test_pipeline_generates_subtitle_file(tmp_path: Path):
    input_audio = tmp_path / "input.wav"
    create_silent_wav(input_audio)

    engine = DummyEngine()
    output: PipelineOutput = transcribe_to_subtitle(
        input_audio,
        engine=engine,
    )

    assert output.subtitle_path.exists()
    contents = output.subtitle_path.read_text(encoding="utf-8")
    assert "Dummy line one." in contents
    assert output.transcription.info["engine"] == "dummy"


def test_pipeline_respects_existing_output(tmp_path: Path):
    input_audio = tmp_path / "input.wav"
    create_silent_wav(input_audio)

    existing_subtitle = tmp_path / "input.srt"
    existing_subtitle.write_text("existing", encoding="utf-8")

    engine = DummyEngine()

    with pytest.raises(FileExistsError):
        transcribe_to_subtitle(input_audio, engine=engine)

    # Allow overwrite
    output = transcribe_to_subtitle(
        input_audio,
        engine=engine,
        overwrite=True,
    )
    assert output.subtitle_path.exists()
