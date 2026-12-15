"""Report warm returns for addresses with no checked-out units."""
import csv
from pathlib import Path


def unassigned(rows):
    for row in rows:
        if int(row["units_out"]) == 0 and int(row["return_litres"]) > 0:
            yield row["hall"], row["address"]


def read():
    with Path(__file__).with_name("meter.csv").open(newline="") as stream:
        return list(unassigned(csv.DictReader(stream)))


if __name__ == "__main__":
    for hall, address in read():
        print(hall, address, "see handback.md")
