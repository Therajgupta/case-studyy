from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Source:
    brand: str
    series: str
    url: str

    access_mode: str

    sample_path: str | None = None

    market: str = "IN"
    currency: str = "INR"


SOURCES = [
    Source(
        brand="Mercedes-Benz",
        series="C-Class",
        url=(
            "https://www.mercedes-benz.co.in/"
            "passengercars/mercedes-benz-cars/"
            "car-configurator.html/start/"
            "CCci/IN/en/tc/W206"
        ),
        access_mode="local_sample",
        sample_path=(
            "data/samples/"
            "mercedes_c_class.html"
        ),
    ),

    Source(
        brand="Mercedes-Benz",
        series="GLE",
        url=(
            "https://www.mercedes-benz.co.in/"
            "passengercars/mercedes-benz-cars/"
            "car-configurator.html/start/"
            "CCci/IN/en/tc/V167"
        ),
        access_mode="local_sample",
        sample_path=(
            "data/samples/"
            "mercedes_gle.html"
        ),
    ),

    Source(
        brand="BMW",
        series="3 Series",
        url=(
            "https://configure.bmw.in/"
            "en_IN/configure/G28/17FHZJG8"
        ),
        access_mode="local_sample",
        sample_path=(
            "data/samples/"
            "bmw_3_series.html"
        ),
    ),

    Source(
        brand="BMW",
        series="X5",
        url=(
            "https://configure.bmw.in/"
            "en_IN/configure/G05/27EUZK8Q/"
            "FKPRI,P0A96,S01CE,S01CR,S01DM,"
            "S01XD,S0212,S0255,S0258,S02T4,"
            "S02TB,S02VB,S02VR,S0300,S0322,"
            "S0328,S03AT,S03AW,S03E3,S03MB,"
            "S0402,S0417,S0423,S0428,S0456,"
            "S0494,S04FL,S04KR,S04NB,S04T8,"
            "S04UR,S0548,S05AC,S05AL,S05AS,"
            "S05DW,S0688,S06AC,S06AE,S06AK,"
            "S06BC,S06C3,S06CP,S06NX,S06PA,"
            "S06U2,S0701,S0823,S0825,S0853,"
            "S0880,S08KM,S08LA,S08TD,S0925,"
            "S0993,S09C2,S0ZKQ"
        ),
        access_mode="local_sample",
        sample_path=(
            "data/samples/"
            "bmw_x5.html"
        ),
    ),
]