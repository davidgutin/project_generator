from pathlib import Path
import shutil
import sys

#🔹 Function to get resource path for both development and .exe
def resource_path(relative_path: str) -> Path:
    """Devuelve la ruta correcta tanto en desarrollo como en .exe"""
    if hasattr(sys, '_MEIPASS'):
        return Path(sys._MEIPASS) / relative_path
    return Path(__file__).resolve().parent / relative_path

# 🔹 Adjust this path to your real master file location
MASTER_BLEND_PATH = resource_path("templates/base.blend")

SUBFOLDERS = [
    "Assets",
    "REF",
    "Scripts",
    "Backup",
    "Render",
    "Measures",
    "Briefing",
    "Textures",
]

#🔹 Function to create project structure
def create_project(root_dir: str, project_name: str) -> Path:
    root = Path(root_dir).expanduser()
    name = project_name.strip()

    if not root.exists() or not root.is_dir():
        raise ValueError(f"Invalid root directory: {root}")

    if not name:
        raise ValueError(f"Invalid project name: {name}")
    
# Creamos la carpeta del proyecto    
    project_dir = root / name
    project_dir.mkdir(parents=True, exist_ok=True)
# Creamos las subcarpetas dentro del proyecto
    for subfolder in SUBFOLDERS:
        folder_path = project_dir / subfolder
        folder_path.mkdir(parents=True, exist_ok=True)

# 🔹 Copy master blend file
    copy_base_blend(project_dir, name)

    return project_dir

def copy_base_blend(project_dir: Path, project_name: str) -> None:
    if not MASTER_BLEND_PATH.exists():
        raise FileNotFoundError(
            f"Master blend file not found: {MASTER_BLEND_PATH}"
        )

    destination = project_dir / f"{project_name}.blend"

    if destination.exists():
        raise FileExistsError(
            f"Blend file already exists: {destination}"
        )

    shutil.copy2(MASTER_BLEND_PATH, destination)