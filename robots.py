from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser


@dataclass
class RobotsResult:
    status: str
    robots_url: str


def check_robots(url: str, user_agent: str) -> RobotsResult:
    """
    Check robots.txt before accessing a URL.

    Possible statuses:
        ALLOWED
        DISALLOWED
        NOT_FOUND
        UNAVAILABLE
    """

    parsed = urlparse(url)

    robots_url = (
        f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    )

    request = Request(
        robots_url,
        headers={
            "User-Agent": user_agent,
        },
    )

    try:
        with urlopen(request, timeout=10) as response:
            robots_text = response.read().decode(
                "utf-8",
                errors="replace",
            )

    except HTTPError as exc:
        if exc.code == 404:
            return RobotsResult(
                status="NOT_FOUND",
                robots_url=robots_url,
            )

        return RobotsResult(
            status="UNAVAILABLE",
            robots_url=robots_url,
        )

    except (URLError, TimeoutError):
        return RobotsResult(
            status="UNAVAILABLE",
            robots_url=robots_url,
        )

    robot_parser = RobotFileParser()
    robot_parser.parse(robots_text.splitlines())

    if robot_parser.can_fetch(user_agent, url):
        return RobotsResult(
            status="ALLOWED",
            robots_url=robots_url,
        )

    return RobotsResult(
        status="DISALLOWED",
        robots_url=robots_url,
    )