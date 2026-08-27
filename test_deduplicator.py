from models import Vehicle
from deduplicator import deduplicate_vehicles


def main():

    vehicles = [

        Vehicle(
            brand="BMW",
            series="3 Series",
            variant="320i",
            fuel_type="Petrol",
            powertrain="Internal Combustion Engine",
            transmission="Automatic",
            price=5000000,
            currency="INR",
            market="IN",
        ),

        # Intentional duplicate
        Vehicle(
            brand="BMW",
            series="3 Series",
            variant="320i",
            fuel_type="Petrol",
            powertrain="Internal Combustion Engine",
            transmission="Automatic",
            price=5000000,
            currency="INR",
            market="IN",
        ),

        # Different variant — must remain
        Vehicle(
            brand="BMW",
            series="3 Series",
            variant="330i",
            fuel_type="Petrol",
            powertrain="Internal Combustion Engine",
            transmission="Automatic",
            price=6000000,
            currency="INR",
            market="IN",
        ),
    ]

    result = deduplicate_vehicles(vehicles)

    print("Deduplication Test")
    print("=" * 50)
    print(f"Input records:  {len(vehicles)}")
    print(f"Output records: {len(result)}")

    for vehicle in result:
        print(vehicle)


if __name__ == "__main__":
    main()