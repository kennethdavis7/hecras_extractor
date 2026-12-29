from pathlib import Path
from ras_commander import init_ras_project, RasCmdr, RasPrj


def run_job(job, ras_version, num_cores, batch_folder):

    project_path = Path(job["project_path"]).resolve()

    destination = (
        Path(batch_folder)
        / job["model"]
        / job["event"]
    )

    destination.parent.mkdir(parents=True, exist_ok=True)

    project = RasPrj()

    init_ras_project(
        str(project_path),
        ras_version,
        ras_object=project
    )

    result = RasCmdr.compute_plan(
        job["plan_number"],
        ras_object=project,
        num_cores=num_cores,
        dest_folder=str(destination),
        overwrite_dest=False,
        force_rerun=True,
        verify=True
    )

    return {
        "model": job["model"],
        "event": job["event"],
        "plan": job["plan_number"],
        "success": bool(result),
        "output_folder": str(destination)
    }