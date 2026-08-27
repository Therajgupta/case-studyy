from pathlib import Path


def load_sample(sample_path: str) -> str:
    """
    Load a local HTML sample from disk.

    Raises FileNotFoundError when the configured
    sample does not exist.
    """

    if not sample_path:
        raise ValueError(
            "No sample path was provided."
        )

    path = Path(sample_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Sample file not found: {path}"
        )

    if not path.is_file():
        raise ValueError(
            f"Sample path is not a file: {path}"
        )

    html = path.read_text(
        encoding="utf-8",
        errors="replace",
    )

    if not html.strip():
        raise ValueError(
            f"Sample file is empty: {path}"
        )

    return html