# 🗂️ Project Generator

A lightweight desktop app built in Python that instantly creates 
a standardized project folder structure — with a Blender master 
file included automatically.

## Features

- Instantly generates a full project folder structure
- Copies and renames a master `.blend` file automatically
- Packaged as a standalone `.exe` — no installation required
- Clean and minimal UI built with PySide6

## Folder Structure Generated
```
ProjectName/
├── Assets/
├── REF/
├── Scripts/
├── Backup/
├── Render/
├── Measures/
├── Briefing/
└── Textures/
└── ProjectName.blend
```

## Requirements

Install dependencies with:
```bash
pip install -r requirements.txt
```

## Run from source
```bash
python main.py
```

## Build .exe
```bash
pyinstaller --onefile --noconsole --name=GeneradorProyectos \
  --add-data "img/Folder_Icon2.jpg;img" \
  --add-data "templates/base.blend;templates" main.py
```

Watch the demo here: https://youtu.be/uAyGbgvPB1A

## Download

Get the latest `.exe` from the [Releases](../../releases) page.

## Built with

- Python 3.14
- PySide6
- PyInstaller
