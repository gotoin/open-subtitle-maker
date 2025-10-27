# open-subtitle-maker

[English](README.en.md) | [中文](README.zh.md) | **Deutsch** | [Español](README.es.md) | [français](README.fr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Português](README.pt.md) | [Русский](README.ru.md)

## Überblick
`open-subtitle-maker` ist eine Open-Source-Python-Bibliothek und ein CLI-Tool, das Sprache aus Audio- oder Videodateien extrahiert und standardkonforme SRT-Untertitel erzeugt. Drei Open-Source-ASR-Engines werden unterstützt—OpenAI Whisper, faster-whisper und WhisperX—und lassen sich über Umgebungsvariablen wechseln. Empfohlen wird Python 3.8 oder neuer.

## Funktionen
- 🧠 Austauschbare Erkennungs-Backends: `whisper`, `faster-whisper`, `whisperx`
- 🎥 Verarbeitet Audio- und Videodateien automatisch und nutzt bei Bedarf `ffmpeg`, um Tonspuren zu extrahieren
- 📝 Erstellt standardkonforme SRT-Untertitel mit Erweiterungspunkten für andere Formate
- ⚙️ Engine, Modell, Gerät, Batchgröße und mehr lassen sich über Umgebungsvariablen steuern
- 🧪 Enthält grundlegende Unit-Tests und kann leicht erweitert werden

## Schnellstart
1. **Abhängigkeiten installieren**

   ```bash
   pip install .  # oder pip install open-subtitle-maker
   ```

   Optionale Extras für bestimmte Backends:

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > Stellen Sie sicher, dass `ffmpeg` installiert ist, um Audiospuren aus Mediendateien zu extrahieren.

2. **CLI verwenden**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Python-API nutzen**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("Untertitel gespeichert:", subtitle_path)
   ```

## Umgebungsvariablen
| Variable | Beschreibung | Standardwert |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | Genutzte Engine (`whisper` / `faster-whisper` / `whisperx`) | `whisper` |
| `AUTOSUB_MODEL` | Modellname (z. B. `small`, `medium`, `large-v2`) | `small` |
| `AUTOSUB_DEVICE` | Zielgerät (z. B. `cpu`, `cuda`) | Automatische Erkennung |
| `AUTOSUB_COMPUTE_TYPE` | Compute-Typ für `faster-whisper`/`whisperx` | `default` |
| `AUTOSUB_BATCH_SIZE` | Batchgröße (Ganzzahl) | 8 |

## Entwicklung & Tests
```bash
pip install .[dev]
pytest
```

## Lizenz
Veröffentlicht unter der [MIT-Lizenz](LICENSE). Beiträge sind willkommen.
