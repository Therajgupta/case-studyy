from models import Vehicle
from normalizer import normalize_vehicle


def main():

    vehicle = Vehicle(
        brand="BMW",
        series="3 Series",
        variant="320i",
        fuel_type="petrol",
        powertrain="ICE",
        transmission="8-speed automatic",
        price=5000000,
    )

    print("Before normalization:")
    print(vehicle)

    print()
    print("After normalization:")

    normalized = normalize_vehicle(vehicle)

    print(normalized)


if __name__ == "__main__":
    main()