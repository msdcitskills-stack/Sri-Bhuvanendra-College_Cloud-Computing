import csv
import random
import datetime

# Keep the seed unchanged so the same dataset is generated every time.
random.seed(42)

SERVICES = {
    "Compute": (60, 260),
    "Storage": (5, 40),
    "Database": (90, 200),
    "DataTransfer": (8, 150),
}

PROJECTS = {
    "webshop": "team-a",
    "analytics": "team-b",
    "hr-portal": "team-c",
}

start = datetime.date(2026, 10, 1)

with open("billing_oct2026.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "date", "service", "resource_id",
        "tag_project", "tag_env", "tag_owner", "cost_inr"
    ])

    for d in range(31):
        day = start + datetime.timedelta(days=d)

        for project, owner in PROJECTS.items():
            for environment in ("prod", "dev"):
                for service, (low, high) in SERVICES.items():
                    cost = random.uniform(low, high)
                    cost = cost * (1 if environment == "prod" else 0.4) / 10

                    # Around 7% of billing rows are intentionally untagged.
                    tagged = random.random() > 0.07

                    writer.writerow([
                        day.isoformat(),
                        service,
                        f"{project}-{environment}-{service.lower()}",
                        project if tagged else "",
                        environment if tagged else "",
                        owner if tagged else "",
                        round(cost, 2),
                    ])

print("Created billing_oct2026.csv successfully.")
