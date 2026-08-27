from models import Vehicle


def deduplicate_vehicles(
    vehicles: list[Vehicle],
) -> list[Vehicle]:

    seen: set[tuple] = set()
    unique: list[Vehicle] = []

    for vehicle in vehicles:

        key = (
            vehicle.brand.strip().lower(),
            vehicle.series.strip().lower(),
            (vehicle.variant or "").strip().lower(),
            (vehicle.fuel_type or "").strip().lower(),
            (vehicle.powertrain or "").strip().lower(),
            (vehicle.transmission or "").strip().lower(),
            (vehicle.market or "").strip().lower(),
        )

        if key in seen:
            continue

        seen.add(key)
        unique.append(vehicle)

    return unique