This is an ETL (Extract, Load, Transform) pipeline using the Palmer Penguins dataset. The pipeline is designed to handle missing measurements, convert body mass from grams to kilograms,
and save average mass by species and island.

## Pipeline Architecture

![Pipeline architecture](assets/pipeline_architecture.png)

Input File: data/penguins.csv
Data Source: Horst AM, Hill AP, Gorman KB (2020). palmerpenguins: Palmer Archipelago (Antarctica) penguin data. R package version 0.1.0. https://allisonhorst.github.io/palmerpenguins/. doi: 10.5281/zenodo.3960218.

Required Configuration: Docker (container provides python and pandas requirements), no environment variables, API keys, or personal accounts, and dependencies are managed using pyproject.toml and uv.lock and installed inside the Docker image.

Commands:
- Build: docker build -t penguin-etl .
- Run: mkdir -p data/output
  docker run --rm \
  -v "$(pwd)/data/output:/app/data/output" \
  penguin-etl
- Test: docker run --rm penguin-etl uv run pytest tests/ -v

Output: data/output/average_mass_by_species_island.csv

ChatGPT version version GPT-6.2 was used to troubleshoot code errors and craft pipeline improvements.
