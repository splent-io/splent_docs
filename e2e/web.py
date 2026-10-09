"""What the tutorials ask the reader to check in the browser, over HTTP."""

from __future__ import annotations

import http.cookiejar
import re
import time
import urllib.error
import urllib.parse
import urllib.request

CSRF = re.compile(
    r'name="csrf_token"[^>]*value="([^"]+)"|value="([^"]+)"[^>]*name="csrf_token"'
)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


class _LoopbackIsSecure(http.cookiejar.DefaultCookiePolicy):
    """Send Secure cookies over plain HTTP to this machine, as browsers do.

    Chrome and Firefox treat localhost as a secure context and send a Secure
    cookie back to http://localhost. The stock policy only returns Secure
    cookies over https. The framework does not mark a cookie Secure on a
    plain HTTP request, so the tutorials do not need this. It only keeps the
    harness behaving like the browser the reader uses.
    """

    LOOPBACK = {"localhost", "127.0.0.1", "::1"}

    def return_ok_secure(self, cookie, request):
        host = urllib.parse.urlsplit(request.get_full_url()).hostname or ""
        if cookie.secure and host in self.LOOPBACK:
            return True
        return super().return_ok_secure(cookie, request)


class Browser:
    def __init__(self, base: str):
        self.base = base.rstrip("/")
        self.jar = jar = http.cookiejar.CookieJar(policy=_LoopbackIsSecure())
        self.open = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(jar), _NoRedirect()
        ).open

    def request(self, path: str, data: dict | None = None) -> tuple[int, str, str]:
        """(status, body, Location) without following redirects."""
        body = urllib.parse.urlencode(data).encode() if data is not None else None
        try:
            r = self.open(self.base + path, data=body, timeout=30)
            return (
                r.status,
                r.read().decode(errors="replace"),
                r.headers.get("Location", ""),
            )
        except urllib.error.HTTPError as e:
            return (
                e.code,
                e.read().decode(errors="replace"),
                e.headers.get("Location", ""),
            )

    def get(self, path: str):
        return self.request(path)

    def form(self, path: str, fields: dict) -> tuple[int, str, str]:
        """Post a form the way the page does, CSRF token included."""
        status, html, _ = self.get(path)
        if status != 200:
            return status, html, ""
        m = CSRF.search(html)
        data = dict(fields)
        if m:
            data["csrf_token"] = m.group(1) or m.group(2)
        return self.request(path, data)

    def login(self, email: str, password: str) -> str | None:
        """None when the login page accepts the credentials."""
        status, html, loc = self.form("/login", {"email": email, "password": password})
        if status in (301, 302, 303):
            return None
        if "Invalid credentials" in html:
            return f"login as {email} refused: Invalid credentials"
        return f"login as {email}: HTTP {status}"


def wait_up(base: str, timeout: int = 300) -> str | None:
    """None once the product answers, else what it last said."""
    end, last = time.monotonic() + timeout, "no answer"
    while time.monotonic() < end:
        try:
            with urllib.request.urlopen(base, timeout=10) as r:
                if r.status < 500:
                    return None
                last = f"HTTP {r.status}"
        except urllib.error.HTTPError as e:
            if e.code < 500:
                return None
            last = f"HTTP {e.code}"
        except OSError as e:
            last = str(e)
        time.sleep(3)
    return f"{base} did not answer within {timeout}s ({last})"
