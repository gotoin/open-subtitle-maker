from __future__ import annotations

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console

from .config import EngineSettings, load_settings_from_env
from .pipeline import PipelineOutput, transcribe_to_subtitle

app = typer.Typer(add_completion=False, help="Transcribe audio or video and generate subtitles.")
console = Console()


@app.command("transcribe")
def cli_transcribe(
    input_path: Path = typer.Argument(..., exists=True, readable=True, help="Path to the audio/video file."),
    output: Optional[Path] = typer.Option(
        None,
        "--output",
        "-o",
        help="Where to store the generated subtitle file (defaults to input stem with .srt).",
    ),
    engine: Optional[str] = typer.Option(
        None,
        "--engine",
        "-e",
        help="Engine to use (whisper, faster-whisper, whisperx). Overrides AUTOSUB_ENGINE.",
    ),
    model: Optional[str] = typer.Option(
        None,
        "--model",
        "-m",
        help="Model name to load (overrides AUTOSUB_MODEL).",
    ),
    language: Optional[str] = typer.Option(
        None,
        "--language",
        "-l",
        help="Manually set language hint passed to the engine.",
    ),
    task: str = typer.Option(
        "transcribe",
        "--task",
        help="Underlying whisper task (transcribe or translate).",
    ),
    overwrite: bool = typer.Option(
        False,
        "--overwrite",
        "-f",
        help="Overwrite existing subtitle file if present.",
    ),
) -> None:
    """
    CLI entry point for the transcription pipeline.
    """
    try:
        settings: EngineSettings = load_settings_from_env()
        if engine or model:
            settings = settings.override(engine_name=engine, model_name=model)

        output_result: PipelineOutput = transcribe_to_subtitle(
            input_path,
            output_path=output,
            settings=settings,
            language=language,
            task=task,
            overwrite=overwrite,
        )
    except Exception as exc:  # pragma: no cover - CLI error path
        console.print(f"[red]Error:[/red] {exc}")
        raise typer.Exit(code=1) from exc

    console.print(
        f"[green]Subtitle created:[/green] {output_result.subtitle_path}\n"
        f"[blue]Engine:[/blue] {output_result.transcription.info or {}}"
    )


def app_main() -> None:
    app()


if __name__ == "__main__":  # pragma: no cover
    app_main()
