"""Build the two upload packages from one canonical skill."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1]
output = root / "dist"
output.mkdir(exist_ok=True)
skill_root = root / "skills/carrychapter"
skill_files = sorted(path for path in skill_root.rglob("*") if path.is_file()
                     and not any(part.startswith(".") or part == "__pycache__"
                                 for part in path.relative_to(skill_root).parts))

with ZipFile(output / "carrychapter-claude.zip", "w", ZIP_DEFLATED) as archive:
    for path in skill_files:
        archive.write(path, Path("carrychapter") / path.relative_to(skill_root))

with ZipFile(output / "carrychapter-openai.zip", "w", ZIP_DEFLATED) as archive:
    archive.write(root / "plugin.json", "plugin.json")
    for path in skill_files:
        archive.write(path, Path("skills/carrychapter") / path.relative_to(skill_root))

print(*(path.name for path in sorted(output.glob("*.zip"))), sep="\n")
