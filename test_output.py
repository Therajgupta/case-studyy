from models import Vehicle
from output import (
    write_csv,
    print_comparison_summary,
)


def main():

    vehicles = [

        Vehicle(
            brand="Mercedes-Benz",
            series="C-Class",
            variant="Sample C-Class Variant",
            fuel_type="Petrol",
            powertrain="Internal Combustion Engine",
            transmission="Automatic",
            price=None,
            price_display=None,
            currency="INR",
            market="IN",
            source_url="local",
            source_type="local_sample",
        ),

        Vehicle(
            brand="BMW",
            series="3 Series",
            variant="Sample 3 Series Variant",
            fuel_type="Petrol",
            powertrain="Internal Combustion Engine",
            transmission="Automatic",
            price=None,
            price_display=None,
            currency="INR",
            market="IN",
            source_url="local",
            source_type="local_sample",
        ),
    ]

    output_path = write_csv(vehicles)

    print(f"CSV written to: {output_path}")

    print_comparison_summary(vehicles)


if __name__ == "__main__":
    main()