"""The e2e browser treats http://localhost as browsers do.

Chrome and Firefox treat localhost as a secure context and send a Secure
cookie back over plain HTTP. The framework leaves cookies without Secure on a
plain HTTP request, so a production deploy at http://localhost signs in
either way, and the harness only mirrors what the reader's browser does.
"""

import email.message
import sys
import urllib.request
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "e2e"))

import web  # noqa: E402


class _Response:
    def __init__(self, set_cookie: str):
        self._headers = email.message.Message()
        self._headers["Set-Cookie"] = set_cookie

    def info(self):
        return self._headers


def _cookie_sent(base: str, set_cookie: str) -> str | None:
    browser = web.Browser(base)
    browser.jar.extract_cookies(
        _Response(set_cookie), urllib.request.Request(base + "/login")
    )
    follow = urllib.request.Request(base + "/login", data=b"x=1")
    browser.jar.add_cookie_header(follow)
    return follow.get_header("Cookie")


@pytest.mark.parametrize(
    "base", ["http://localhost:5591", "http://127.0.0.1:5591", "http://[::1]:5591"]
)
def test_secure_cookie_comes_back_over_http_on_loopback(base):
    sent = _cookie_sent(base, "session=abc; Secure; HttpOnly; Path=/; SameSite=Lax")
    assert sent == "session=abc"


def test_secure_cookie_stays_home_over_http_elsewhere():
    assert _cookie_sent("http://example.com", "session=abc; Secure; Path=/") is None


def test_plain_cookie_still_comes_back():
    assert _cookie_sent("http://localhost:5591", "session=abc; Path=/") == "session=abc"
