from pathlib import Path


CATEGORY_BY_EXTENSION = {
    **dict.fromkeys({".pdf"}, "PDF"),
    **dict.fromkeys(
        {".xls", ".xlsx", ".xlsm", ".xlsb", ".ods", ".csv"}, "Excel"
    ),
    **dict.fromkeys(
        {".doc", ".docx", ".docm", ".odt", ".rtf"}, "Word"
    ),
    **dict.fromkeys(
        {
            ".mp4",
            ".mkv",
            ".mov",
            ".avi",
            ".wmv",
            ".flv",
            ".webm",
            ".m4v",
            ".mpeg",
            ".mpg",
            ".3gp",
        },
        "Video",
    ),
    **dict.fromkeys(
        {".ppt", ".pptx", ".pptm", ".odp"}, "Presentations"
    ),
    **dict.fromkeys(
        {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tif", ".tiff", ".svg", ".webp"},
        "Images",
    ),
    **dict.fromkeys(
        {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma"}, "Audio"
    ),
    **dict.fromkeys(
        {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"}, "Archive Fils"
    ),
}


def get_category(file_path):
    extension = file_path.suffix.lower()
    if extension in CATEGORY_BY_EXTENSION:
        return CATEGORY_BY_EXTENSION[extension]
    return extension.lstrip(".").upper() or "Other"


def get_available_path(destination):
    if not destination.exists() and not destination.is_symlink():
        return destination

    number = 1
    while True:
        candidate = destination.with_name(
            "{} ({}){}".format(destination.stem, number, destination.suffix)
        )
        if not candidate.exists() and not candidate.is_symlink():
            return candidate
        number += 1


def organize_downloads(downloads_folder):
    downloads_folder = Path(downloads_folder).expanduser()
    if not downloads_folder.is_dir():
        raise FileNotFoundError(
            "Downloads folder does not exist: {}".format(downloads_folder)
        )

    script_path = Path(__file__).resolve()
    moved_count = 0

    for file_path in sorted(downloads_folder.iterdir()):
        if not file_path.is_file() or file_path.resolve() == script_path:
            continue

        category_folder = downloads_folder / get_category(file_path)
        destination = get_available_path(category_folder / file_path.name)
        category_folder.mkdir(exist_ok=True)
        file_path.rename(destination)
        print("Moved: {} -> {}".format(file_path.name, category_folder.name))
        moved_count += 1

    print("Finished. Organized {} file(s).".format(moved_count))


if __name__ == "__main__":
    organize_downloads(Path.home() / "Downloads")
