from config import SOURCES
from sample_loader import load_sample
from parser import parse_vehicle_html


def main():

    print("Vehicle Parser Test")
    print("=" * 50)

    for source in SOURCES:

        html = load_sample(
            source.sample_path
        )

        vehicle = parse_vehicle_html(
            html=html,
            brand=source.brand,
            source_url=source.url,
            source_type=source.access_mode,
        )

        vehicle.market = source.market
        vehicle.currency = source.currency

        print()
        print(vehicle)


if __name__ == "__main__":
    main()