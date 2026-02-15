from numerapi import NumerAPI

napi = NumerAPI()


def main():
    all_datasets = napi.list_datasets()
    print("DATASETS", all_datasets)


if __name__ == "__main__":
    main()
