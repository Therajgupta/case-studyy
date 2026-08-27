from models import Vehicle


def clean_text(value):
    """Clean a text value while preserving missing values."""

    if value is None:
        return None

    value = str(value).strip()

    return value if value else None


def normalize_fuel_type(value):
    """Normalize common fuel-type labels."""

    value = clean_text(value)

    if value is None:
        return None

    normalized = value.lower()

    mapping = {
        "petrol": "Petrol",
        "gasoline": "Petrol",
        "diesel": "Diesel",
        "electric": "Electric",
        "ev": "Electric",
        "hybrid": "Hybrid",
        "plug-in hybrid": "Plug-in Hybrid",
        "phev": "Plug-in Hybrid",
    }

    return mapping.get(
        normalized,
        value,
    )


def normalize_powertrain(value):
    """Normalize common powertrain labels."""

    value = clean_text(value)

    if value is None:
        return None

    normalized = value.lower()

    mapping = {
        "ice": "Internal Combustion Engine",
        "internal combustion engine":
            "Internal Combustion Engine",
        "electric": "Electric",
        "bev": "Electric",
        "ev": "Electric",
        "hybrid": "Hybrid",
        "phev": "Plug-in Hybrid",
        "plug-in hybrid": "Plug-in Hybrid",
    }

    return mapping.get(
        normalized,
        value,
    )


def normalize_transmission(value):
    """Normalize transmission descriptions."""

    value = clean_text(value)

    if value is None:
        return None

    normalized = value.lower()

    if "automatic" in normalized:
        return "Automatic"

    if "manual" in normalized:
        return "Manual"

    if "cvt" in normalized:
        return "CVT"

    return value


def normalize_variant(value):
    """Clean variant text."""

    return clean_text(value)


def normalize_vehicle(vehicle: Vehicle) -> Vehicle:
    """
    Return a normalized Vehicle while preserving
    source and collection metadata.
    """

    return Vehicle(
        brand=clean_text(vehicle.brand) or "",
        series=clean_text(vehicle.series) or "",

        variant=normalize_variant(
            vehicle.variant
        ),

        fuel_type=normalize_fuel_type(
            vehicle.fuel_type
        ),

        powertrain=normalize_powertrain(
            vehicle.powertrain
        ),

        transmission=normalize_transmission(
            vehicle.transmission
        ),

        price=vehicle.price,

        price_display=clean_text(
            vehicle.price_display
        ),

        currency=clean_text(
            vehicle.currency
        ),

        market=clean_text(
            vehicle.market
        ),

        source_url=clean_text(
            vehicle.source_url
        ),

        source_type=clean_text(
            vehicle.source_type
        ),

        collection_timestamp=clean_text(
            vehicle.collection_timestamp
        ),
    )