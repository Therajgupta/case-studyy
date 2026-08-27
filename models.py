from dataclasses import dataclass
from typing import Optional


@dataclass
class Vehicle:
    brand: str
    series: str
    variant: Optional[str] = None
    fuel_type: Optional[str] = None
    powertrain: Optional[str] = None
    transmission: Optional[str] = None

    # Keep numeric price separate from display price.
    price: Optional[float] = None
    price_display: Optional[str] = None

    currency: Optional[str] = None
    market: Optional[str] = None

    source_url: Optional[str] = None
    source_type: Optional[str] = None
    collection_timestamp: Optional[str] = None