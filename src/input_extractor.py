import h5py

from .hdf_utils import read_datasets


def extract_inputs(hdf_path):

    with h5py.File(hdf_path, "r") as f:

        inputs = {
            "static": read_datasets(
                f["Geometry/2D Flow Areas"]
            ),

            "dynamic": read_datasets(
                f["Event Conditions"]
            )
        }

    return inputs