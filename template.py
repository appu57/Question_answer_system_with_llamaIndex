import os
from pathlib import Path

list_of_files = [
    "qa_with_pdf/__init__.py",
    "qa_with_pdf/data_ingestion.py",
    "qa_with_pdf/embedding.py",
    "qa_with_pdf/model_api.py",
    "logger.py",
    "exceptions.py",
    "setup.py"
]

for file_path in list_of_files:
    filepath = Path(file_path)
    file_dir, filename = os.path.split(filepath)

    if file_dir != "":
        os.makedirs(file_dir, exist_ok=True)

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath, 'w') as f:
            pass