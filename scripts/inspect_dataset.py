
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "scifact"


def inspect_parquet_file(file_path: Path, name: str) -> pd.DataFrame:
    '''
    Load and inspect a Parquet dataset file.

    Parameters:
        - file_path: Path to the Parquet file.
        - name: Descriptive name of the dataset.

    Returns:
        - DataFrame containing the loaded data.
    '''
    print(f"\n{'=' * 60}")
    print(f"INSPECTING: {name}")
    print(f"{'=' * 60}")

    df = pd.read_parquet(file_path)

    print(f"\nNumber of rows: {len(df)}")
    print(f"Number of columns: {len(df.columns)}")

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nFirst 3 records:")
    print(df.head(3).to_string(index=False))

    return df


def inspect_qrels_file(file_path: Path, name: str) -> pd.DataFrame:
    '''
    Load and inspect a relevance judgments TSV file.

    Parameters:
        - file_path: Path to the TSV file.
        - name: Descriptive name of the split.

    Returns:
        - DataFrame containing the relevance judgments.
    '''
    print(f"\n{'=' * 60}")
    print(f"INSPECTING QRELS: {name}")
    print(f"{'=' * 60}")

    df = pd.read_csv(
        file_path,
        sep="\t",
        dtype={"query-id": "string", "corpus-id": "string"},
    )

    print(f"\nNumber of relevance judgments: {len(df)}")
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nRelevance score distribution:")
    print(df["score"].value_counts().sort_index())

    print("\nFirst 5 records:")
    print(df.head().to_string(index=False))

    return df


def main() -> None:
    '''
    Inspect all downloaded SciFact files.
    
    Parameters:
        - None.
    
    Returns:
        - None.
    '''

    corpus = inspect_parquet_file(
        DATA_DIR / "corpus" / "corpus-00000-of-00001.parquet",
        "CORPUS",
    )

    queries = inspect_parquet_file(
        DATA_DIR / "queries" / "queries-00000-of-00001.parquet",
        "QUERIES",
    )

    train_qrels = inspect_qrels_file(
        DATA_DIR / "qrels" / "train.tsv",
        "TRAIN",
    )

    test_qrels = inspect_qrels_file(
        DATA_DIR / "qrels" / "test.tsv",
        "TEST",
    )

    print(f"\n{'=' * 60}")
    print("DATASET SUMMARY")
    print(f"{'=' * 60}")

    print(f"Corpus documents: {len(corpus)}")
    print(f"Queries: {len(queries)}")
    print(f"Training relevance judgments: {len(train_qrels)}")
    print(f"Test relevance judgments: {len(test_qrels)}")


if __name__ == "__main__":
    main()
