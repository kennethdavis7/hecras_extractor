import h5py
import sys


BASE = (
    "Results/Unsteady/Output/Output Blocks/"
    "Base Output/Unsteady Time Series"
)


def inspect_hdf(hdf_path):

    print(f"\nFile: {hdf_path}")

    with h5py.File(hdf_path, "r") as f:

        def print_dataset(name, obj):

            if isinstance(obj, h5py.Dataset):

                print(
                    name,
                    obj.shape,
                    obj.dtype
                )

        groups = [
            f"{BASE}/2D Flow Areas",
            "Geometry/2D Flow Areas",
            "Event Conditions"
        ]

        for group in groups:

            print(f"\n--- {group} ---")

            if group in f:
                f[group].visititems(print_dataset)
            else:
                print("Group not found")


if __name__ == "__main__":

    for path in sys.argv[1:]:
        inspect_hdf(path)