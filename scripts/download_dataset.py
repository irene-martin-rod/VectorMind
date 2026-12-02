
from pathlib import Path

from huggingface_hub import hf_hub_download


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "scifact"

DATASET_FILES = [
    {
        "repo_id": "BeIR/scifact",
        "filename": "corpus/corpus-00000-of-00001.parquet",
        "destination": DATA_DIR,
    },
    {
        "repo_id": "BeIR/scifact",
        "filename": "queries/queries-00000-of-00001.parquet",
        "destination": DATA_DIR,
    },
    {
        "repo_id": "BeIR/scifact-qrels",
        "filename": "train.tsv",
        "destination": DATA_DIR / "qrels",
    },
    {
        "repo_id": "BeIR/scifact-qrels",
        "filename": "test.tsv",
        "destination": DATA_DIR / "qrels",
    },
]


def download_file(repo_id: str, filename: str, destination: Path) -> Path:
    '''
    Download a file from a Hugging Face dataset repository.

    Parameters:
        - repo_id: Hugging Face dataset repository identifier.
        - filename: Path of the file inside the repository.
        - destination: Local directory where the file will be saved.

    Returns:
        - Path: Local path of the downloaded file.
    '''
    destination.mkdir(parents=True, exist_ok=True)

    file_path = hf_hub_download(
        repo_id=repo_id,
        filename=filename,
        repo_type="dataset",
        local_dir=str(destination),
    )

    return Path(file_path)


def main() -> None:
    '''
    Download the SciFact dataset files from Hugging Face.

    Parameters:
        - None

    Returns:
        - None: downloads the original files into data/raw/scifact/.
    '''
    print("Starting SciFact dataset download.")
    print(f"Destination: {DATA_DIR}")

    for file_info in DATASET_FILES:
        print(
            f"\nDownloading {file_info['filename']} "
            f"from {file_info['repo_id']}..."
        )

        file_path = download_file(
            repo_id=file_info["repo_id"],
            filename=file_info["filename"],
            destination=file_info["destination"],
        )

        print(f"Downloaded successfully: {file_path}")

    print("\nSciFact dataset download completed.")


if __name__ == "__main__":
    main()
