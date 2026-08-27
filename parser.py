from html.parser import HTMLParser
from typing import Optional

from models import Vehicle


class VehicleHTMLParser(HTMLParser):
    """
    Parse a vehicle HTML fixture using the standardized
    vehicle-card structure.

    Supported fields:
        brand
        series
        variant
        fuel_type
        powertrain
        transmission
        price
    """

    SPEC_FIELDS = {
        "fuel_type",
        "powertrain",
        "transmission",
        "price",
    }

    def __init__(self):
        super().__init__()

        self.brand: Optional[str] = None
        self.series: Optional[str] = None
        self.variant: Optional[str] = None
        self.fuel_type: Optional[str] = None
        self.powertrain: Optional[str] = None
        self.transmission: Optional[str] = None

        self.price: Optional[float] = None
        self.price_display: Optional[str] = None

        self.current_field: Optional[str] = None

        self.in_series = False
        self.in_variant = False
        self.in_spec_value = False

    def handle_starttag(self, tag, attrs):

        attributes = dict(attrs)

        # --------------------------------------------------
        # Vehicle card
        # --------------------------------------------------

        if (
            tag == "article"
            and attributes.get("class") == "vehicle-card"
        ):
            self.brand = attributes.get(
                "data-brand"
            )

            self.series = attributes.get(
                "data-series"
            )

            return

        # --------------------------------------------------
        # Series
        # --------------------------------------------------

        if (
            tag == "h1"
            and attributes.get("class") == "vehicle-series"
        ):
            self.in_series = True
            return

        # --------------------------------------------------
        # Variant
        # --------------------------------------------------

        if (
            tag == "div"
            and attributes.get("class") == "vehicle-variant"
        ):
            self.in_variant = True
            return

        if (
            self.in_variant
            and tag == "span"
            and attributes.get("class") == "value"
        ):
            self.in_variant = False
            self._reading_variant = True
            return

        # --------------------------------------------------
        # Specification
        # --------------------------------------------------

        if tag == "div":

            field = attributes.get("data-field")

            if field in self.SPEC_FIELDS:
                self.current_field = field
                return

        if (
            tag == "span"
            and attributes.get("class")
            == "specification-value"
        ):
            self.in_spec_value = True
            return

    def handle_endtag(self, tag):

        if tag == "h1":
            self.in_series = False

        elif (
            tag == "span"
            and getattr(
                self,
                "_reading_variant",
                False,
            )
        ):
            self._reading_variant = False

        elif (
            tag == "span"
            and self.in_spec_value
        ):
            self.in_spec_value = False

        elif tag == "div":
            self.current_field = None

    def handle_data(self, data):

        text = data.strip()

        if not text:
            return

        # --------------------------------------------------
        # Series
        # --------------------------------------------------

        if self.in_series:
            self.series = text
            return

        # --------------------------------------------------
        # Variant
        # --------------------------------------------------

        if getattr(
            self,
            "_reading_variant",
            False,
        ):
            self.variant = text
            return

        # --------------------------------------------------
        # Specifications
        # --------------------------------------------------

        if not self.in_spec_value:
            return

        if self.current_field == "fuel_type":
            self.fuel_type = text

        elif self.current_field == "powertrain":
            self.powertrain = text

        elif self.current_field == "transmission":
            self.transmission = text

        elif self.current_field == "price":

            self.price_display = text

            self.price = self._parse_price(
                text
            )

    @staticmethod
    def _parse_price(
        value: str,
    ) -> Optional[float]:
        """
        Convert a display price to a numeric value.

        Examples:
            ₹59,00,000 -> 5900000
            5900000    -> 5900000
            unavailable -> None
        """

        if not value:
            return None

        cleaned = value.strip()

        # Handle UTF-8 rupee symbol and common
        # mojibake representation.
        cleaned = (
            cleaned
            .replace("₹", "")
            .replace("â‚¹", "")
            .replace("INR", "")
            .replace(",", "")
            .strip()
        )

        if not cleaned:
            return None

        try:
            return float(cleaned)

        except ValueError:
            return None


def parse_vehicle_html(
    html: str,
    brand: str,
    source_url: str,
    source_type: str,
) -> Vehicle:

    parser = VehicleHTMLParser()

    parser.feed(html)
    parser.close()

    return Vehicle(
        brand=parser.brand or brand,
        series=parser.series or "",
        variant=parser.variant,
        fuel_type=parser.fuel_type,
        powertrain=parser.powertrain,
        transmission=parser.transmission,
        price=parser.price,
        price_display=parser.price_display,
        source_url=source_url,
        source_type=source_type,
    )