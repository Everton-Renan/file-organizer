import os
from pathlib import Path
from tkinter.filedialog import askdirectory

_path = askdirectory()

if not _path:
    exit()

FOLDER = Path(_path)

extensions = {
    "documentos": ('.pdf', '.txt', '.doc', '.docx', '.odt', '.rtf',
                   '.ppt', '.pptx', '.pps', '.ppsx', '.epub'),

    "planilhas": ('.xlsx', '.csv', '.xls', '.ods', '.tsv'),

    "imagens": ('.jpg', '.png', '.gif', '.jpeg', '.bmp',
                '.webp', '.tiff', '.svg', '.ico', '.heic'),

    "videos": ('.mp4', '.mkv', '.avi', '.mov', '.wmv',
               '.flv', '.webm', '.mpeg', '.mpg')
}

for folder in extensions:
    os.makedirs(FOLDER / folder, exist_ok=True)

for file in os.listdir(FOLDER):
    file_path = FOLDER / file
    if file_path.is_dir():
        continue

    for folder_name, extension in extensions.items():
        if Path(file).suffix.lower() in extension:
            dest_path = FOLDER / folder_name / file
            if file_path != dest_path:
                os.rename(FOLDER / file, dest_path)

print("Organização concluída com sucesso.")
