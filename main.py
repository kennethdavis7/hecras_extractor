from pathlib import Path
from datetime import datetime
from uuid import uuid4
from concurrent.futures import ProcessPoolExecutor, as_completed

import yaml

from src.simulation_manager import run_job


def main():

    # Load configuration
    with open("config.yaml", "r") as file:
        config = yaml.safe_load(file)

    jobs = config["jobs"]

    # Create a unique folder for each batch
    batch_id = (
        datetime.now().strftime("%Y%m%d_%H%M%S")
        + "_"
        + uuid4().hex[:8]
    )

    batch_folder = (
        Path("simulations") / batch_id
    ).resolve()

    batch_folder.mkdir(parents=True, exist_ok=False)

    # Create the worker pool
    with ProcessPoolExecutor(
        max_workers=config["max_workers"]
    ) as executor:

        futures = {}

        for job in jobs:

            future = executor.submit(
                run_job,
                job,
                config["hec_ras_version"],
                config["cores_per_worker"],
                batch_folder
            )

            futures[future] = job

        # Collect results as jobs complete
        for future in as_completed(futures):

            job = futures[future]

            try:
                result = future.result()
                print(result)

            except Exception as error:
                print(
                    f"{job['model']} - {job['event']} failed: {error}"
                )


if __name__ == "__main__":
    main()