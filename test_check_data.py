"""Ажил 4-ийн давтан шалгалт. pytest -v test_check_data.py"""

import csv
from pathlib import Path

import pytest

from check_data import check_data

ROOT = Path(__file__).parent


def test_original_users():
    assert check_data(ROOT / "users.csv") == []


def test_all_planted_issues():
    assert check_data(ROOT / "users-bad.csv") == [
        "Мөрийн тоо: 19 (хүлээгдсэн 20)",
        "Мөр 5: email=hana04example.org — формат буруу",
        "Мөр 7: age=120 — мужаас гадуур",
        "Мөр 9: role хоосон",
        "Мөр 11: age=0 — мужаас гадуур",
        "Мөр 3, 18: mira02@example.org давхардсан",
    ]


@pytest.fixture
def users(tmp_path):
    with (ROOT / "users.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.reader(source))

    def run():
        path = tmp_path / "sample.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as output:
            csv.writer(output).writerows(rows)
        return check_data(path)

    return rows, run


@pytest.mark.parametrize("age", ["1", "119"])
def test_valid_age(users, age):
    rows, run = users
    rows[1][2] = age
    assert run() == []


@pytest.mark.parametrize("age", ["-1", "0", "120", "121", "abc", "1.5", " "])
def test_invalid_age(users, age):
    rows, run = users
    rows[1][2] = age
    errors = run()
    assert len(errors) == 1 and errors[0].startswith("Мөр 2: age")


@pytest.mark.parametrize("email", ["a@@b.org", "a@b", "a..b@x.org", "a@-b.org", "a;b@x.org"])
def test_invalid_email(users, email):
    rows, run = users
    rows[2][1] = email
    assert run() == [f"Мөр 3: email={email} — формат буруу"]


def test_repeated_addresses_and_empty_cells(users):
    rows, run = users
    rows[1][1] = rows[2][1].upper()
    rows[3][1] = rows[2][1]
    rows[4][1] = rows[5][1] = " "
    assert run() == [
        "Мөр 5: email хоосон", "Мөр 6: email хоосон",
        "Мөр 2, 3, 4: mira02@example.org давхардсан",
    ]


def test_multiline_and_missing_field(users):
    rows, run = users
    rows[1][0] = "Нэр,\nовог"
    rows[2].pop()
    assert run() == ["Мөр 4: role хоосон"]


def test_extra_user(users):
    rows, run = users
    rows.append(["Demo", "new@example.org", "22", "Mongolia", "viewer"])
    assert run() == ["Мөрийн тоо: 21 (хүлээгдсэн 20)"]
