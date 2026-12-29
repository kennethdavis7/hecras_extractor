import h5py


def read_datasets(group):

    datasets = {}

    def read_dataset(name, obj):

        if isinstance(obj, h5py.Dataset):

            datasets[name] = {
                "data": obj[()],
                "attributes": dict(obj.attrs)
            }

    group.visititems(read_dataset)

    return datasets