"""Characterize the original branches without adding input constraints."""

import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize("email, expected", [
    ("", False),
    ("example.org", False),
    ("qa@test.com", False),
    ("qa@example.org", True),
    ("qa@sub.test.com", True),
])
def test_email_branches(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize("password, expected", [
    ("", "weak"),
    ("abcdef1", "weak"),
    ("abcdefgh", "medium"),
    ("12345678", "medium"),
    ("!!!!!!!!", "medium"),
    ("abcdefg1", "strong"),
    ("1!abcdefghi", "strong"),
])
def test_password_branches(password, expected):
    assert password_strength(password) == expected
