import h5py

from .hdf_utils import read_datasets


BASE = (
    "Results/Unsteady/Output/Output Blocks/"
    "Base Output/Unsteady Time Series"
)


def extract_outputs(hdf_path):

    with h5py.File(hdf_path, "r") as f:

        base = f[BASE]

        outputs = {
            "time": base["Time"][:],
            "timestamps": base["Time Date Stamp"][:],
            "areas": read_datasets(
                base["2D Flow Areas"]
            )
        }

    return outputs