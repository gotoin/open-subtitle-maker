from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


def format_timestamp(seconds: float) -> str:
    """
    Convert seconds into an SRT compatible timestamp.
    """
    total_milliseconds = max(0, int(round(seconds * 1000)))
    hours, remainder = divmod(total_milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    secs, millis = divmod(remainder, 1_000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


@dataclass
class SubtitleSegment:
    index: int
    start: float
    end: float
    text: str

    def to_srt_block(self) -> str:
        start_ts = format_timestamp(self.start)
        end_ts = format_timestamp(self.end)
        return f"{self.index}\n{start_ts} --> {end_ts}\n{self.text.strip()}\n"


@dataclass
class TranscriptionResult:
    segments: List[SubtitleSegment]
    text: str
    language: Optional[str]
    info: Optional[Dict[str, Any]] = None

    def to_document(self) -> "SubtitleDocument":
        return SubtitleDocument(self.segments)


class SubtitleDocument:
    def __init__(self, segments: Iterable[SubtitleSegment]):
        self.segments = list(segments)

    def to_srt(self) -> str:
        blocks = [segment.to_srt_block().strip() for segment in self.segments]
        if not blocks:
            return ""
        return "\n\n".join(blocks) + "\n\n"

    def write(self, path: Path) -> None:
        path = Path(path)
        path.write_text(self.to_srt(), encoding="utf-8")
