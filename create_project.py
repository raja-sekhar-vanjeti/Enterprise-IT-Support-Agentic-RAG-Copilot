from pathlib import Path

# Current working directory
root = Path(".")

# folder to create
folders = [
    "app/api",
    "app/core",
    "app/rag",
    "app/service",
    "data",
    "templates",
    "static",
    "uploads",
    "tests",
]
# files to create
files = [
    "app/main.py",
    "requirements.text",
    "ingest_sample_kb.py",
    "run.py",
    ".env",

]

#Create folders
for folder in folders:
    (root/folder).mkdir(parents=True,exist_ok=True)

# create files
for file in files:
    (root/file).touch(exist_ok=True)

print("Project strructure created successfully.")