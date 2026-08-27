from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import hashlib
import socket
import time

from config import (
    MAX_RETRIES,
    REQUEST_TIMEOUT,
    RETRY_DELAY_SECONDS,
    USER_AGENT,
)
from robots import check_robots


CACHE_DIR = Path("data/cache")


def get_cache_path(url: str) -> Path:
    """
    Generate a deterministic cache filename from the URL.

    SHA-256 is used so the same URL always maps to
    the same cache file.
    """

    url_hash = hashlib.sha256(
        url.encode("utf-8")
    ).hexdigest()

    return CACHE_DIR / f"{url_hash}.html"


def fetch_page(url: str) -> str | None:
    """
    Fetch a webpage responsibly.

    Steps:
        1. Check robots.txt.
        2. Stop if robots policy is unavailable/disallowed.
        3. Return cached content if already available.
        4. Otherwise perform a bounded HTTP request.
        5. Cache a successful response locally.

    Returns:
        HTML text on success.
        None when the page cannot be retrieved responsibly.
    """

    # ---------------------------------------------------------
    # 1. Check robots.txt
    # ---------------------------------------------------------

    robots_result = check_robots(
        url,
        USER_AGENT,
    )

    print(
        f"robots.txt: "
        f"{robots_result.status}"
    )

    if robots_result.status == "DISALLOWED":
        print(
            "Access blocked by robots.txt."
        )
        return None

    if robots_result.status == "UNAVAILABLE":
        print(
            "Could not establish robots.txt policy."
        )
        print(
            "Skipping live request."
        )
        return None

    # ---------------------------------------------------------
    # 2. Prepare cache
    # ---------------------------------------------------------

    CACHE_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    cache_file = get_cache_path(url)

    # ---------------------------------------------------------
    # 3. Use existing cache
    # ---------------------------------------------------------

    if cache_file.exists():

        print(
            f"Using cached page: "
            f"{cache_file.name}"
        )

        return cache_file.read_text(
            encoding="utf-8",
            errors="replace",
        )

    # ---------------------------------------------------------
    # 4. Prepare HTTP request
    # ---------------------------------------------------------

    request = Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
        },
    )

    # ---------------------------------------------------------
    # 5. Bounded retry loop
    # ---------------------------------------------------------

    for attempt in range(
        1,
        MAX_RETRIES + 1,
    ):

        print(
            f"Fetching page "
            f"(attempt {attempt}/{MAX_RETRIES})"
        )

        try:

            with urlopen(
                request,
                timeout=REQUEST_TIMEOUT,
            ) as response:

                data = response.read()

            html = data.decode(
                "utf-8",
                errors="replace",
            )

            # -------------------------------------------------
            # 6. Cache successful response
            # -------------------------------------------------

            cache_file.write_text(
                html,
                encoding="utf-8",
            )

            print(
                f"Fetched HTML: "
                f"{len(html):,} characters"
            )

            print(
                f"Cached as: "
                f"{cache_file.name}"
            )

            return html

        # -----------------------------------------------------
        # HTTP errors
        # -----------------------------------------------------

        except HTTPError as exc:

            print(
                f"HTTP error {exc.code}: "
                f"{exc.reason}"
            )

        # -----------------------------------------------------
        # URL/network errors
        # -----------------------------------------------------

        except URLError as exc:

            print(
                f"URL error: "
                f"{exc.reason}"
            )

        # -----------------------------------------------------
        # Socket/connection timeout
        # -----------------------------------------------------

        except (TimeoutError, socket.timeout):

            print(
                "Request timed out."
            )

        # -----------------------------------------------------
        # Retry only when attempts remain
        # -----------------------------------------------------

        if attempt < MAX_RETRIES:

            print(
                f"Waiting "
                f"{RETRY_DELAY_SECONDS} seconds..."
            )

            time.sleep(
                RETRY_DELAY_SECONDS
            )

    # ---------------------------------------------------------
    # 7. All attempts failed
    # ---------------------------------------------------------

    print(
        "All fetch attempts failed."
    )

    return None