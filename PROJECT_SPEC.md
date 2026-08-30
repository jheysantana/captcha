# CS-AutoFrag — Projeto de Highlight Generator para CS2

## 1. Nome e objetivo do projeto

Nome oficial sugerido: CS-AutoFrag

Objetivo principal:
Criar um aplicativo desktop (prioridade Windows) 100% automático, com opção semi-automática, capaz de transformar demos e gravações de Counter-Strike 2 em highlights de alta qualidade sincronizados com música. O sistema deve cortar momentos decisivos nos pontos exatos das batidas e graves da faixa, aplicar efeitos visuais e color grading adaptados ao mood da música, e exportar vídeos prontos para publicação.

Foco inicial: Counter-Strike 2.

## 2. Stack principal

- Linguagem: Python 3.11+
- Interface: CustomTkinter + Tkinter, com PyQt6/PySide6 como alternativa profissional
- Processamento: Python puro + asyncio
- Empacotamento: PyInstaller ou Nuitka
- Sistema alvo: Windows 10/11

## 3. Bibliotecas recomendadas e obrigatórias

### 3.1 Análise de demo
- demoparser2
- awpy
- pandas, numpy

### 3.2 Análise de áudio / beat detection
- librosa
- essentia
- madmom
- soundfile, pydub
- scipy

### 3.3 Processamento de vídeo
- ffmpeg-python
- moviepy
- opencv-python
- imageio, imageio-ffmpeg

### 3.4 Computer vision / OCR (fase 2)
- ultralytics
- easyocr / paddleocr
- torch, torchvision

### 3.5 Interface e utilitários
- customtkinter
- pillow
- tqdm
- rich
- pathlib, dataclasses, typing, enum
- pydantic
- loguru

## 4. Estrutura de pastas

```text
CS-AutoFrag/
├── main.py
├── PROJECT_SPEC.md
├── requirements.txt
├── config/
│   ├── settings.toml
│   ├── scoring_weights.toml
│   └── lut_presets/
├── core/
│   ├── __init__.py
│   ├── models.py
│   ├── demo_parser/
│   │   ├── __init__.py
│   │   ├── parser.py
│   │   ├── scorer.py
│   │   └── events.py
│   ├── audio/
│   │   ├── __init__.py
│   │   ├── beat_detector.py
│   │   ├── mood_classifier.py
│   │   └── energy_analyzer.py
│   ├── matching/
│   │   ├── __init__.py
│   │   ├── moment_matcher.py
│   │   └── sync_engine.py
│   ├── video/
│   │   ├── __init__.py
│   │   ├── cutter.py
│   │   ├── effects.py
│   │   ├── color_grading.py
│   │   └── exporter.py
│   └── utils/
│       ├── __init__.py
│       ├── time_utils.py
│       ├── file_manager.py
│       └── logger.py
├── ui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── components/
│   └── themes/
├── models/
├── assets/
│   ├── luts/
│   ├── fonts/
│   └── icons/
├── tests/
├── docs/
└── .gitignore
```

## 5. Modelos de dados

### 5.1 KillEvent
Representa um evento de eliminação na demo.

Campos principais:
- tick
- timestamp_seconds
- attacker
- victim
- weapon
- is_headshot
- is_wallbang
- is_smoke
- is_flashed
- is_noscope
- round_number
- is_pistol_round
- is_overtime
- is_ace
- is_clutch
- team

### 5.2 Moment
Agrupa vários kills em um intervalo curto de tempo.

Campos principais:
- events
- score
- start_tick
- end_tick
- duration
- moment_type

### 5.3 BeatInfo
Representa um ponto de batida musical.

Campos principais:
- timestamp
- strength
- is_drop
- is_downbeat
- energy_bass

### 5.4 MusicAnalysis
Representa a análise completa da música.

Campos principais:
- bpm
- beats
- drops
- mood
- energy_curve
- key

### 5.5 HighlightClip
Representa o clip final gerado.

Campos principais:
- moment
- matched_beats
- effects_config
- path_video

### 5.6 ProjectConfig
Configuração global do projeto.

Campos principais:
- input_demo_path
- soundtrack_path
- mode
- export_resolution
- enable_game_audio
- style_preset
- scoring_weights

## 6. Pipeline de processamento

### 6.1 Entrada
- Usuário escolhe uma demo .dem ou pasta de demos.
- Usuário pode opcionalmente importar um vídeo gravado da partida.
- Usuário fornece uma música local ou ativa o modo de recomendação viral.

### 6.2 Parse da demo
- Extrair kills com flag de headshot.
- Agrupar kills em momentos próximos.
- Identificar aces, clutches, multi-kills, knife kills, AWP noscope, wallbangs, etc.
- Calcular score configurável por momento.

### 6.3 Análise da música
- Detectar BPM, beats, onsets, drops e energia de graves.
- Classificar mood com valência e energia.
- Gerar curva de intensidade e alinhamento temporal.

### 6.4 Matching inteligente
- Associar momentos aos beats mais fortes.
- Dar prioridade a headshots e multi-kills em drops e graves.
- Permitir offset configurável entre -150ms e +300ms.
- Calcular score final de sincronização.

### 6.5 Edição e efeitos
- Cortar trechos com padding antes/depois.
- Aplicar slow motion seletivo em headshots.
- Color grading com base no mood da música.
- Flash, zoom e shake opcionais.
- Transições suaves entre clips.

### 6.6 Exportação
- Render com FFmpeg, priorizando NVENC.
- Formatos: 16:9 e 9:16.
- Resoluções: 1080p, 1440p, 4K.
- Áudio: música principal + game audio opcional.

## 7. Sistema de scoring de momentos

Pesos base configuráveis em TOML:

- Ace: +8.0
- 4K: +5.5
- 3K: +3.5
- Clutch 1vX: +2.0 + (1.2 * X)
- Headshot: +1.8
- AWP noscope: +2.5
- Knife / Zeus: +3.0
- Wallbang / Smoke / Flashed: +1.2
- Pistol round: multiplicador 1.4
- Round decisivo / overtime: multiplicador 1.3

## 8. Sistema de mood e efeitos visuais

- Happy / Hype: brilho maior, saturação alta, contraste médio-alto, cores quentes.
- Sad / Melancholic: brilho reduzido, contraste alto, saturação seletiva, tons frios.
- Dark / Phonk / Aggressive: contraste alto, pretos profundos, vermelhos e pretos com vignette.
- Neutral: grading limpo, pouca saturação.

## 9. Requisitos de performance

- Parse de demo de 40 a 50 minutos em até 8 segundos.
- Detecção de beats em música de 3 minutos em até 4 segundos.
- Suporte a CUDA / TensorRT quando disponível.
- Exportação priorizando NVENC.
- Logs claros e barra de progresso.

## 10. Modos de operação

1. Full Auto: demo + música -> highlight pronto.
2. Semi-Auto: sistema sugere momentos e usuário revisa.
3. Modo vídeo puro: OCR + YOLO, fase 2.
4. Batch: processar várias demos em sequência.

## 11. Configurações e extensibilidade

- Tudo configurável via TOML e interface.
- Suporte a presets de estilo: Phonk, Hyperpop, Cinematic, Aggressive, Melodic.
- Suporte a múltiplos idiomas, priorizando PT-BR e EN.
- Arquitetura preparada para plugins e extensão para outros jogos.

## 12. Critérios de aceitação do MVP

- Receber um .dem + uma música e gerar highlight de 30 a 90 segundos.
- Headshots devem cair prioritariamente em beats e drops.
- Color grading deve mudar perceptivelmente conforme o mood da música.
- Interface funcional, mesmo que simples.
- Logs claros e tratamento de erros.
- Código limpo, tipado, com type hints e docstrings.

## 13. Escopo recomendado para primeira entrega

### MVP (fase 1)
- Demo parsing com kills e headshots
- Agrupamento por momentos
- Detecção de tempo de faixa musicas e BPM
- Clique do usuário para gerar highlights sugeridos
- Exportação em vídeo 1080p
- Color grading simples por mood

### Fase 2
- Modo vídeo puro
- OCR / YOLO para reconhecimento de HUD e eventos
- Processamento via GPU
- Integração com presets profissionais

## 14. Objetivos de arquitetura e qualidade

- módulos bem separados por responsabilidade
- interfaces de baixo acoplamento
- dataclasses e type hints fortes
- tratamento de exceções explícito
- configuração centralizada em TOML
- loggers estruturados para debugging e geração de relatórios

## 15. Observações finais

Este projeto deve ser visto como um motor de destaque de cortes de gameplay para CS2 com foco em sincronização musical e qualidade final. O objetivo principal não é apenas detectar eventos, mas transformar a partida em uma edição cinematográfica que pareça premium, com timing musical preciso e estética coesa.

## 16. Conclusão

A estrutura proposta deixa o projeto pronto para evoluir em fases: primeiro um MVP funcional, depois refinamentos visuais, suporte mais forte a GPU e automações de alta qualidade.

---

A versão final pode ser adaptada para um nome de produto definitivo em seguida (CS-AutoFrag, HeadshotSync, FragBeat ou CS Highlight Engine).
