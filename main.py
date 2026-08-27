from datetime import datetime, timezone

from config import SOURCES
from sample_loader import load_sample
from parser import parse_vehicle_html
from normalizer import normalize_vehicle
from deduplicator import deduplicate_vehicles
from output import (
    write_csv,
    print_comparison_summary,
)


def collection_timestamp() -> str:
    """
    Return the UTC collection timestamp.
    """

    return datetime.now(
        timezone.utc
    ).isoformat()


def load_source(source):
    """
    Load HTML according to the configured
    source access mode.
    """

    if source.access_mode == "local_sample":

        print("Access mode: local sample")
        print("Live request skipped.")

        return load_sample(
            source.sample_path
        )

    if source.access_mode == "live":

        print("Access mode: live")

        # Existing live scraper is responsible
        # for robots.txt, timeout and retry handling.
        from scraper import fetch_page

        return fetch_page(
            source.url
        )

    raise ValueError(
        f"Unsupported access mode: "
        f"{source.access_mode}"
    )


def process_source(source):
    """
    Load, parse and normalize one source.
    """

    print()
    print("=" * 80)
    print(
        f"{source.brand} - "
        f"{source.series}"
    )
    print("=" * 80)

    html = load_source(source)

    if not html:
        print("No HTML available.")
        return None

    print(
        f"HTML available: "
        f"{len(html):,} characters"
    )

    vehicle = parse_vehicle_html(
        html=html,
        brand=source.brand,
        source_url=source.url,
        source_type=source.access_mode,
    )

    # Add collection metadata.
    vehicle.market = source.market
    vehicle.currency = source.currency
    vehicle.collection_timestamp = (
        collection_timestamp()
    )

    return normalize_vehicle(vehicle)


def main():

    print("Automotive Competitor Intelligence")
    print("=" * 80)

    vehicles = []

    for source in SOURCES:

        try:

            vehicle = process_source(source)

            if vehicle is not None:
                vehicles.append(vehicle)

        except Exception as exc:

            # One failed source must not stop
            # the complete collection run.
            print(
                f"Source failed: {exc}"
            )

    print()
    print("=" * 80)
    print("DEDUPLICATION")
    print("=" * 80)

    print(
        f"Records before deduplication: "
        f"{len(vehicles)}"
    )

    vehicles = deduplicate_vehicles(
        vehicles
    )

    print(
        f"Records after deduplication: "
        f"{len(vehicles)}"
    )

    output_path = write_csv(
        vehicles
    )

    print()
    print(
        f"CSV written to: {output_path}"
    )

    print_comparison_summary(
        vehicles
    )


if __name__ == "__main__":
    main()