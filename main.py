
from src.etl import run_pipeline


def main():
    result = run_pipeline()

    print("Penguin ETL pipeline completed!")
    print("\nAverage body mass by species and island:")
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
