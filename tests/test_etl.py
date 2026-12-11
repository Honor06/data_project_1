# Input data: sample_data()
# Test cases: test_extraction(), test_transformation(), test_missing_measurements(), test_invalid_measurements(),
# test_loading(), test_complete_pipeline()
# Expected output: "assert" values

import pandas as pd

from src.etl import (
    extract_data,
    transform_data,
    load_data,
    run_pipeline,
)


def sample_data():
    return pd.DataFrame({
        "species": ["Adelie", "Adelie", "Gentoo"],
        "island": ["Torgersen", "Torgersen", "Biscoe"],
        "bill_length_mm": [39.1, 40.0, 50.0],
        "bill_depth_mm": [18.7, 18.5, 15.0],
        "flipper_length_mm": [181, 186, 220],
        "body_mass_g": [3750, 4000, 5000],
        "sex": ["male", "female", "male"],
        "year": [2007, 2007, 2008],
    })


def test_extraction(tmp_path):
    df = sample_data()
    path = tmp_path / "penguins.csv"
    df.to_csv(path, index=False)

    result = extract_data(path)

    assert len(result) == 3
    assert result.iloc[0]["species"] == "Adelie"


def test_transformation():
    result = transform_data(sample_data())

    assert len(result) == 2

    adelie = result[
        result["species"] == "Adelie"
    ].iloc[0]

    assert adelie["average_mass_kg"] == 3.875
    assert adelie["penguin_count"] == 2


def test_missing_measurements():
    df = sample_data()
    df.loc[0, "body_mass_g"] = None

    result = transform_data(df)

    assert result["penguin_count"].sum() == 2


def test_invalid_measurements():
    df = sample_data()
    df.loc[0, "body_mass_g"] = -100

    result = transform_data(df)

    assert result["penguin_count"].sum() == 2


def test_loading(tmp_path):
    result = transform_data(sample_data())
    path = tmp_path / "output" / "summary.csv"

    load_data(result, path)

    saved = pd.read_csv(path)

    assert path.exists()
    assert "average_mass_kg" in saved.columns
    assert len(saved) == 2


def test_complete_pipeline(tmp_path):
    input_path = tmp_path / "penguins.csv"
    output_path = tmp_path / "output" / "summary.csv"

    sample_data().to_csv(input_path, index=False)

    result = run_pipeline(input_path, output_path)

    assert len(result) == 2
    assert output_path.exists()

    saved = pd.read_csv(output_path)

    assert saved["penguin_count"].sum() == 3
