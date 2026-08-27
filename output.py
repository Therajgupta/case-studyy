import csv
from pathlib import Path

from models import Vehicle


OUTPUT_DIR = Path("data/output")


FIELDNAMES = [
    "brand",
    "series",
    "variant",
    "fuel_type",
    "powertrain",
    "transmission",
    "price",
    "price_display",
    "currency",
    "market",
    "source_url",
    "source_type",
    "collection_timestamp",
]


def write_csv(
    vehicles: list[Vehicle],
    filename: str = "vehicle_comparison.csv",
) -> Path:
    """
    Write standardized vehicle records to CSV.
    """

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path = OUTPUT_DIR / filename

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDNAMES,
        )

        writer.writeheader()

        for vehicle in vehicles:

            writer.writerow({
                field: getattr(vehicle, field)
                for field in FIELDNAMES
            })

    return output_path


def print_comparison_summary(
    vehicles: list[Vehicle],
) -> None:
    """
    Print a readable comparison summary.
    """

    print()
    print("=" * 80)
    print("VEHICLE COMPARISON")
    print("=" * 80)

    if not vehicles:
        print("No vehicle records available.")
        return

    for vehicle in vehicles:

        price = (
            vehicle.price_display
            if vehicle.price_display
            else (
                f"{vehicle.price:,.0f}"
                if vehicle.price is not None
                else "Unavailable"
            )
        )

        print()
        print(
            f"{vehicle.brand} - "
            f"{vehicle.series}"
        )

        print(
            f"  Variant:       "
            f"{vehicle.variant or 'Unavailable'}"
        )

        print(
            f"  Fuel type:     "
            f"{vehicle.fuel_type or 'Unavailable'}"
        )

        print(
            f"  Powertrain:    "
            f"{vehicle.powertrain or 'Unavailable'}"
        )

        print(
            f"  Transmission:  "
            f"{vehicle.transmission or 'Unavailable'}"
        )

        print(
            f"  Price:         "
            f"{price}"
        )

        print(
            f"  Currency:      "
            f"{vehicle.currency or 'Unavailable'}"
        )

        print(
            f"  Market:        "
            f"{vehicle.market or 'Unavailable'}"
        )