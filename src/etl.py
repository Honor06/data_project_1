
import pandas as pd
from pathlib import Path


def extract_data(file_path):
    """Extract penguin data from CSV."""
    return pd.read_csv(file_path)


def transform_data(df):
    """Clean data and calculate average body mass."""

    df = df.copy()

    # Convert measurement columns to numeric
    measurement_columns = [
        "bill_length_mm",
        "bill_depth_mm",
        "flipper_length_mm",
        "body_mass_g",
    ]

    for column in measurement_columns:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    # Remove records with missing measurements
    df = df.dropna(subset=measurement_columns)

    # Remove invalid measurements
    df = df[
        (df[measurement_columns] > 0).all(axis=1)
    ]

    # Convert body mass from grams to kilograms
    df["body_mass_kg"] = df["body_mass_g"] / 1000

    # Calculate average mass by species and island
    summary = (
        df.groupby(["species", "island"], as_index=False)
        .agg(
            average_mass_kg=("body_mass_kg", "mean"),
            penguin_count=("body_mass_kg", "count")
        )
    )

    return summary


def load_data(df, output_path):
    """Save summarized data to CSV."""

    output_path = Path(output_path)
    output_path.parent.mkdir(
        parents=True, exist_ok=True
    )

    df.to_csv(output_path, index=False)

    return output_path


def run_pipeline(
    input_path="data/penguins.csv",
    output_path="data/output/average_mass_by_species_island.csv"
):
    """Run the complete ETL pipeline."""

    extracted = extract_data(input_path)

    transformed = transform_data(extracted)

    load_data(transformed, output_path)

    return transformed
import pandas as pd


def extract_data(file_path):
    """Read penguin data from a CSV file."""
    df = pd.read_csv(file_path)

    print("Data extracted successfully!")
    print(f"Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")

    return df
