# open-subtitle-maker

**English** | [中文](README.zh.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [français](README.fr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Português](README.pt.md) | [Русский](README.ru.md)

## Overview
`open-subtitle-maker` is an open-source Python library and CLI tool that extracts speech from audio or video and produces standard SRT subtitle files. It supports three open-source ASR engines—OpenAI Whisper, faster-whisper, and WhisperX—and lets you switch among them via environment variables. Python 3.8 or newer is recommended.

## Features
- 🧠 Pluggable recognition backends: `whisper`, `faster-whisper`, `whisperx`
- 🎥 Automatically handles video/audio input, invoking `ffmpeg` when the audio track needs to be extracted
- 📝 Emits standard SRT subtitles by default with extension points for other formats
- ⚙️ Configure engine, model, device, batch size, and more through environment variables
- 🧪 Ships with basic unit tests and can be extended

## Quick Start
1. **Install dependencies**

   ```bash
   pip install .  # or pip install open-subtitle-maker
   ```

   Optional extras for specific backends:

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > Ensure `ffmpeg` is installed so audio can be extracted from media files.

2. **Use the CLI**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Call from Python**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("Subtitle saved:", subtitle_path)
   ```

## Environment Variables
| Variable | Description | Default |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | Engine to use (`whisper` / `faster-whisper` / `whisperx`) | `whisper` |
| `AUTOSUB_MODEL` | Model name (e.g., `small`, `medium`, `large-v2`) | `small` |
| `AUTOSUB_DEVICE` | Target device (e.g., `cpu`, `cuda`) | Auto-detected |
| `AUTOSUB_COMPUTE_TYPE` | Compute type for `faster-whisper`/`whisperx` | `default` |
| `AUTOSUB_BATCH_SIZE` | Batch size (integer) | 8 |

## Development & Testing
```bash
pip install .[dev]
pytest
```

## License
Released under the [MIT License](LICENSE). Contributions are welcome.
