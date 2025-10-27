# open-subtitle-maker

[English](README.en.md) | [中文](README.zh.md) | [Deutsch](README.de.md) | [Español](README.es.md) | **français** | [日本語](README.ja.md) | [한국어](README.ko.md) | [Português](README.pt.md) | [Русский](README.ru.md)

## Vue d'ensemble
`open-subtitle-maker` est une bibliothèque Python et un outil CLI open source qui extrait la parole depuis des fichiers audio ou vidéo pour générer des sous-titres SRT standard. Il prend en charge trois moteurs ASR open source—OpenAI Whisper, faster-whisper et WhisperX—configurables via des variables d'environnement. Python 3.8 ou version ultérieure est recommandé.

## Fonctionnalités
- 🧠 Backends de reconnaissance interchangeables : `whisper`, `faster-whisper`, `whisperx`
- 🎥 Gère automatiquement les fichiers audio/vidéo et appelle `ffmpeg` pour extraire la piste audio si nécessaire
- 📝 Produit par défaut des sous-titres SRT standards, avec des points d'extension pour d'autres formats
- ⚙️ Permet de configurer moteur, modèle, périphérique, taille de lot, etc., via des variables d'environnement
- 🧪 Fournit des tests unitaires de base et peut être étendu

## Démarrage rapide
1. **Installer les dépendances**

   ```bash
   pip install .  # ou pip install open-subtitle-maker
   ```

   Extras optionnels pour certains backends :

   ```bash
   pip install .[whisper]     # OpenAI Whisper
   pip install .[faster-whisper]
   pip install .[whisperx]
   ```

   > Assurez-vous que `ffmpeg` est installé afin d'extraire l'audio des fichiers multimédia.

2. **Utiliser la CLI**

   ```bash
   export AUTOSUB_ENGINE=faster-whisper
   open-subtitle input.mp4 --output captions.srt
   ```

3. **Utiliser la bibliothèque**

   ```python
   from open_subtitle_maker import transcribe_to_subtitle

   subtitle_path = transcribe_to_subtitle("input.mp3", output_path="demo.srt")
   print("Sous-titres enregistrés :", subtitle_path)
   ```

## Variables d'environnement
| Variable | Description | Valeur par défaut |
| --- | --- | --- |
| `AUTOSUB_ENGINE` | Moteur utilisé (`whisper` / `faster-whisper` / `whisperx`) | `whisper` |
| `AUTOSUB_MODEL` | Nom du modèle (p. ex. `small`, `medium`, `large-v2`) | `small` |
| `AUTOSUB_DEVICE` | Périphérique cible (p. ex. `cpu`, `cuda`) | Détection automatique |
| `AUTOSUB_COMPUTE_TYPE` | Type de calcul pour `faster-whisper`/`whisperx` | `default` |
| `AUTOSUB_BATCH_SIZE` | Taille de lot (entier) | 8 |

## Développement et tests
```bash
pip install .[dev]
pytest
```

## Licence
Publié sous [licence MIT](LICENSE). Les contributions sont bienvenues.
