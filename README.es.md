# open-subtitle-maker

[English](README.en.md) | [中文](README.zh.md) | [Deutsch](README.de.md) | **Español** | [français](README.fr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Português](README.pt.md) | [Русский](README.ru.md)

## Descripción general
`open-subtitle-maker` es una biblioteca y herramienta de línea de comandos de Python de código abierto que extrae voz de archivos de audio o video y genera subtítulos SRT estándar. Es compatible con tres motores ASR de código abierto—OpenAI Whisper, faster-whisper y WhisperX—y permite alternar entre ellos mediante variables de entorno. Se recomienda Python 3.8 o superior.

## Funciones
- 🧠 Motores de reconocimiento intercambiables: `whisper`, `faster-whisper`, `whisperx`
- 🎥 Maneja automáticamente archivos de audio y video, invocando `ffmpeg` cuando necesita extraer la pista de audio
- 📝 Produce subtítulos SRT estándar por defecto con puntos de extensión para otros formatos
- ⚙️ Configura motor, modelo, dispositivo, tamaño de lote y más a través de variables de entorno
- 🧪 Incluye pruebas unitarias básicas y es fácil de extender

## Inicio rápido
1. **Instalar dependencias**

   ```bash
   pip install .  # o pip install open-subtitle-maker
   ```

   Extras opcionales para motores específicos:

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > Asegúrate de tener `ffmpeg` instalado para poder extraer audio de los archivos multimedia.

2. **Usar la CLI**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Usar la biblioteca**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("Subtítulo guardado:", subtitle_path)
   ```

## Variables de entorno
| Variable | Descripción | Valor por defecto |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | Motor utilizado (`whisper` / `faster-whisper` / `whisperx`) | `whisper` |
| `AUTOSUB_MODEL` | Nombre del modelo (p. ej., `small`, `medium`, `large-v2`) | `small` |
| `AUTOSUB_DEVICE` | Dispositivo objetivo (p. ej., `cpu`, `cuda`) | Detección automática |
| `AUTOSUB_COMPUTE_TYPE` | Tipo de cómputo para `faster-whisper`/`whisperx` | `default` |
| `AUTOSUB_BATCH_SIZE` | Tamaño de lote (entero) | 8 |

## Desarrollo y pruebas
```bash
pip install .[dev]
pytest
```

## Licencia
Distribuido bajo la [licencia MIT](LICENSE). Se agradecen las contribuciones.
