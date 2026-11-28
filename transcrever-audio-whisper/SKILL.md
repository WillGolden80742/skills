---
name: transcrever-audio-whisper
description: Transcreve áudios (WhatsApp .ogg/.opus, mp3, wav, m4a) para texto em português usando faster-whisper via uv, sem instalar nada global.
triggers: ["transcrever audio", "transcrever áudio", "ouvir audio", "ouvir áudio", "whatsapp ptt", "mensagem de voz", "audio para texto", "áudio para texto", "transcricao", "transcrição", "ogg para texto", "opus para texto", "whisper", "faster-whisper", "ler audio", "escutar audio"]
---

# Skill Transcrever Áudio (Whisper)

Transcreve arquivos de áudio (PTT do WhatsApp `.ogg`/`.opus`, `mp3`, `wav`, `m4a`) para texto em português usando `faster-whisper` em ambiente efêmero via `uv` — nada é instalado globalmente.

## Script

O script está em `scripts/transcribe.py`.

## Pré-requisitos

- `uv` instalado (`/home/user/.local/bin/uv`)
- `ffmpeg` no PATH (usado para decodificar o áudio — evita incompatibilidade faster-whisper/PyAV)
- Rede para baixar o ambiente + modelo na primeira vez (~300 MB, depois fica em cache)

## Uso

```bash
cd ~/.config/opencode/skills/transcrever-audio-whisper
uv run --python 3.12 --with faster-whisper python scripts/transcribe.py "<arquivo-de-audio>" [modelo]
```

- `<arquivo-de-audio>`: caminho do `.ogg`, `.opus`, `.mp3`, `.wav` ou `.m4a`
- `[modelo]`: `tiny`, `base`, `small` (padrão), `medium`, `large-v3` — maior = melhor qualidade e mais lento

## Exemplo

```bash
uv run --python 3.12 --with faster-whisper python scripts/transcribe.py "/home/user/Documentos/bhmturismo/WhatsApp Ptt 2026-11-28 at 11.40.00.ogg" small
```

## Saída

- Segmentos com timestamp impressos no stdout: `[12.3-15.8] texto...`
- Transcrição completa salva em `/tmp/transcricao.txt`
- Cabeçalho com idioma detectado e duração do áudio

## Notas

- A transcrição roda em CPU (`int8`); um áudio de ~30s leva 1–3 min na primeira vez (download) e segundos depois
- O modelo baixa do Hugging Face para o cache do usuário na primeira execução
- Se o áudio for longo, prefira `tiny`/`base` para rascunho rápido e `small`/`medium` para a versão final
