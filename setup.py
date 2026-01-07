import os

PROJECT_STRUCTURE = {
    "data": ["raw", "processed"],
    "src": [
        "__init__.py",
        "config.py",
        "data_loader.py",
        "preprocessing.py",
        "forecasting.py",
        "optimization.py",
        "simulation.py",
        "evaluation.py",
        "utils.py"
    ],
    "app": {
        "static": {
            "css": ["style.css"],
            "js": ["main.js"],
            "images": []
        },
        "templates": [
            "base.html",
            "index.html",
            "forecasting.html",
            "optimization.html",
            "scenarios.html"
        ],
        "files": [
            "__init__.py",
            "routes.py",
            "services.py"
        ]
    },
    "notebooks": ["exploratory_analysis.ipynb"],
    "reports": [],
    "config": ["parameters.yaml"]
}

BASE_FILES = [
    "requirements.txt",
    "README.md",
    "main.py"
]


def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"[CREATED] {path}")


def create_file(path, content=""):
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[FILE CREATED] {path}")


def setup_project():
    print("\n Initializing Supply Chain & Inventory Optimization Project...\n")

    # ---------------- DATA ----------------
    create_folder("data")
    for sub in PROJECT_STRUCTURE["data"]:
        create_folder(f"data/{sub}")

    # ---------------- SRC ----------------
    create_folder("src")
    for file in PROJECT_STRUCTURE["src"]:
        create_file(f"src/{file}", f"# {file}\n")

    # ---------------- APP ----------------
    create_folder("app")

    # Flask Core Files
    for file in PROJECT_STRUCTURE["app"]["files"]:
        create_file(f"app/{file}")

    # Static
    create_folder("app/static")
    for folder, files in PROJECT_STRUCTURE["app"]["static"].items():
        create_folder(f"app/static/{folder}")
        for file in files:
            create_file(f"app/static/{folder}/{file}")

    # Templates
    create_folder("app/templates")
    for file in PROJECT_STRUCTURE["app"]["templates"]:
        create_file(f"app/templates/{file}")

    # ---------------- NOTEBOOKS ----------------
    create_folder("notebooks")
    for file in PROJECT_STRUCTURE["notebooks"]:
        create_file(f"notebooks/{file}")

    # ---------------- REPORTS ----------------
    create_folder("reports")

    # ---------------- CONFIG ----------------
    create_folder("config")
    for file in PROJECT_STRUCTURE["config"]:
        create_file(f"config/{file}")

    # ---------------- BASE FILES ----------------
    for file in BASE_FILES:
        create_file(file)

    print("\n Project Structure Successfully Created!\n")


if __name__ == "__main__":
    setup_project()
