import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IMAGE_DIRECTORY = ROOT / "src"
MANIFEST_PATH = IMAGE_DIRECTORY / "imagens.json"
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif", ".bmp"}


def main():
    image_paths = []
    for path in IMAGE_DIRECTORY.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        if not re.fullmatch(r"[\w-]+", path.stem, flags=re.UNICODE):
            continue
        image_paths.append(path.relative_to(IMAGE_DIRECTORY).as_posix())

    image_paths.sort(key=str.casefold)
    MANIFEST_PATH.write_text(
        json.dumps(image_paths, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Generated {MANIFEST_PATH} with {len(image_paths)} images.")


if __name__ == "__main__":
    main()
