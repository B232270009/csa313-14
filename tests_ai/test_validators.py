"""Examples and boundaries from the validators module specification."""

import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize("email, expected", [
    pytest.param("a@b.co", True, id="short-valid"),
    pytest.param("a.b@dept.example.org", True, id="multiple-dots"),
    pytest.param("a.b", False, id="no-at"),
    pytest.param("a@b@c.co", False, id="multiple-at"),
    pytest.param("a@localhost", False, id="no-domain-dot"),
    pytest.param("a.b@localhost", False, id="dot-only-in-local"),
    pytest.param("a@", False, id="empty-domain"),
    pytest.param("@b.co", False, id="empty-local"),
    pytest.param("a@test.com", False, id="blocked-domain"),
    pytest.param("a@sub.test.com", True, id="subdomain"),
    pytest.param("a@mytest.com", True, id="similar-domain"),
    # Literal interpretations of the two underspecified cases in README.
    pytest.param("a@.com", True, id="leading-domain-dot"),
    pytest.param("A@TEST.COM", True, id="uppercase-domain"),
])
def test_email(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize("password, expected", [
    ("", "weak"),
    ("abcdef1", "weak"),
    ("12345678", "medium"),
    ("abcdefgh", "medium"),
    ("!@#$%^&*", "medium"),
    ("abcde!12", "strong"),
    ("1abcdefg", "strong"),
    ("abcdefgh1", "strong"),
    ("abcdefghi!", "medium"),
])
def test_password_strength(password, expected):
    assert password_strength(password) == expected
