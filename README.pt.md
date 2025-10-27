# open-subtitle-maker

[English](README.en.md) | [中文](README.zh.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [français](README.fr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | **Português** | [Русский](README.ru.md)

## Visão geral
`open-subtitle-maker` é uma biblioteca e ferramenta de linha de comando em Python de código aberto que extrai fala de arquivos de áudio ou vídeo e gera legendas SRT padrão. Ela suporta três mecanismos ASR de código aberto—OpenAI Whisper, faster-whisper e WhisperX—que podem ser alternados por variáveis de ambiente. Recomenda-se usar Python 3.8 ou superior.

## Recursos
- 🧠 Backends de reconhecimento intercambiáveis: `whisper`, `faster-whisper`, `whisperx`
- 🎥 Lida automaticamente com entradas de áudio/vídeo, chamando `ffmpeg` quando precisa extrair a trilha de áudio
- 📝 Gera legendas SRT padrão por padrão e oferece pontos de extensão para outros formatos
- ⚙️ Permite configurar mecanismo, modelo, dispositivo, tamanho de lote e mais via variáveis de ambiente
- 🧪 Inclui testes unitários básicos e é fácil de estender

## Início rápido
1. **Instalar dependências**

   ```bash
   pip install .  # ou pip install open-subtitle-maker
   ```

   Extras opcionais para cada backend:

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > Certifique-se de que `ffmpeg` está instalado para extrair áudio dos arquivos de mídia.

2. **Usar a CLI**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Usar na biblioteca**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("Legenda salva:", subtitle_path)
   ```

## Variáveis de ambiente
| Variável | Descrição | Padrão |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | Mecanismo utilizado (`whisper` / `faster-whisper` / `whisperx`) | `whisper` |
| `AUTOSUB_MODEL` | Nome do modelo (por exemplo, `small`, `medium`, `large-v2`) | `small` |
| `AUTOSUB_DEVICE` | Dispositivo alvo (por exemplo, `cpu`, `cuda`) | Detecção automática |
| `AUTOSUB_COMPUTE_TYPE` | Tipo de computação para `faster-whisper`/`whisperx` | `default` |
| `AUTOSUB_BATCH_SIZE` | Tamanho do lote (inteiro) | 8 |

## Desenvolvimento e testes
```bash
pip install .[dev]
pytest
```

## Licença
Distribuído sob a [licença MIT](LICENSE). Contribuições são bem-vindas.
