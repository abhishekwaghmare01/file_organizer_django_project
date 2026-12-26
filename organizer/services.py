import logging
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".tiff"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv", ".webm"},
    "Music": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma"},
    "Code": {".py", ".java", ".js", ".html", ".css", ".cpp", ".c", ".php", ".sql", ".json", ".xml", ".ipynb"},
}


def category_for(file_path):
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def unique_destination(path):
    """Return an unused path, adding _1, _2, etc. before the extension."""
    if not path.exists():
        return path
    counter = 1
    while True:
        candidate = path.with_name(f"{path.stem}_{counter}{path.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def organize_directory(folder_path, dry_run=True):
    source = Path(folder_path).expanduser().resolve()

    if not source.exists():
        raise FileNotFoundError("The folder does not exist.")
    if not source.is_dir():
        raise NotADirectoryError("The selected path is not a folder.")

    log_file = source / "organizer.log"
    logger = logging.getLogger(f"file_organizer_{source}")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    # Avoid adding duplicate handlers when the development server reloads a request.
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)
    handler = logging.FileHandler(log_file, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))
    logger.addHandler(handler)

    results = []
    counts = {"moved": 0, "planned": 0, "skipped": 0, "failed": 0}

    # Snapshot only the direct children. New category folders are not scanned.
    for item in list(source.iterdir()):
        if item.name == log_file.name:
            continue
        if item.name.startswith("."):
            counts["skipped"] += 1
            logger.info("SKIPPED hidden item: %s", item.name)
            continue
        if item.is_dir() or item.is_symlink():
            counts["skipped"] += 1
            logger.info("SKIPPED directory or symbolic link: %s", item.name)
            continue
        if not item.is_file():
            counts["skipped"] += 1
            logger.info("SKIPPED non-file item: %s", item.name)
            continue

        category = category_for(item)
        destination_folder = source / category
        destination = unique_destination(destination_folder / item.name)

        try:
            if dry_run:
                counts["planned"] += 1
                results.append({"name": item.name, "category": category, "target": destination.name, "status": "Preview"})
                logger.info("DRY RUN: would move %s -> %s", item, destination)
            else:
                destination_folder.mkdir(parents=True, exist_ok=True)
                destination = unique_destination(destination_folder / item.name)
                shutil.move(str(item), str(destination))
                counts["moved"] += 1
                results.append({"name": item.name, "category": category, "target": destination.name, "status": "Moved"})
                logger.info("MOVED: %s -> %s", item, destination)
        except OSError as error:
            counts["failed"] += 1
            results.append({"name": item.name, "category": category, "target": "-", "status": f"Failed: {error}"})
            logger.exception("FAILED: %s", item)

    logger.info("SUMMARY: %s", counts)
    handler.close()
    logger.removeHandler(handler)
    return results, counts, str(log_file)
