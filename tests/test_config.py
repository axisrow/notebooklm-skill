import pytest

from config import is_notebook_url


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://notebook.google.com/", True),
        ("https://notebooklm.google.com/", True),  # Saved legacy links
        ("https://notebook.google.com/notebook/abc-123", True),
        (
            "https://accounts.google.com/v3/signin?continue=https://notebook.google.com/",
            False,
        ),
        ("https://notebook.google.com.evil.net/", False),
        ("https://notebook.google.com/login", False),
        ("", False),
        (None, False),
        # Exact netloc matching includes even the default HTTPS port.
        ("https://notebook.google.com:443/", False),
        # The predicate checks the host and path only, ignoring the scheme.
        ("http://notebook.google.com/", True),
        # /login is a prefix, not a complete path segment.
        ("https://notebook.google.com/loginsomething", False),
    ],
)
def test_is_notebook_url(url, expected):
    assert is_notebook_url(url) is expected
