import json

def load_instance(path):
    with open(path, "r") as f:
        data = json.load(f)

    return {
        "num_machines": data["machines"],
        "num_jobs": len(data["jobs"]),
        "jobs": data["jobs"]
    }


if __name__ == "__main__":

    instance = load_instance(
        r"fjsp-instances-main\fjsp-instances-main\barnes\mt10c1.json"
    )

    print("Machines :", instance["num_machines"])
    print("Jobs :", instance["num_jobs"])

    first_job = instance["jobs"][0]

    print("\nOperations in First Job :", len(first_job))

    print("\nOperation 1 Alternatives:")

    for option in first_job[0]:
        print(
            f"Machine {option['machine']} "
            f"Time {option['processing']}"
        )