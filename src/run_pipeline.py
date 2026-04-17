import subprocess
import sys


def run_step(step_name: str, module_name: str) -> None:
    print(f"\n=== Running: {step_name} ===")
    result = subprocess.run([sys.executable, "-m", module_name], check=True)
    if result.returncode == 0:
        print(f"=== Completed: {step_name} ===")


def main():
    run_step("Fetch BikePoint data", "src.ingestion.fetch_bikepoint")
    run_step("Transform BikePoint data", "src.processing.transform_bikepoint")
    run_step("Load data into DuckDB", "src.storage.load_duckdb")
    print("\nPipeline finished successfully.")


if __name__ == "__main__":
    main()
