"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
import pytest

from check_staff import (
    check_accuracy, check_completeness, check_consistency, check_timeliness,
    check_uniqueness, check_validity, k_anonymity,
)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def codes(found):
    return [(n, reason.split()[0]) for n, reason in found]


def test_id_conflict_marks_only_later_owner():
    assert codes(check_uniqueness(rows_of(row(), row(firstname="Сүх")))) == [(3, "U2")]


def test_same_owner_changed_contact():
    assert check_uniqueness(rows_of(row(), row(room="312"))) == []


def test_duplicate_uses_column_names_and_original_line():
    copy = dict(reversed(list(row().items())))
    assert codes(check_uniqueness(rows_of(row(), row(staff_id="S11111"), copy))) == [(4, "U1")]


@pytest.mark.parametrize("field,value,code", [
    ("email", "", "C1"), ("ext_phone", "0", "C2"), ("room", " ", "C2"),
    ("room", "мэдээлэл байхгvй", "C2"), ("room", "мэдээлэл байхгүй", "C2"),
    ("room", "-", "C2"), ("updated_at", "  ", "C2"),
])
def test_missing_value_counted_once(field, value, code):
    rows = rows_of(row(**{field: value}))
    assert codes(check_completeness(rows)) == [(2, code)]
    assert check_validity(rows) == []
    assert check_timeliness(rows) == []


def test_optional_empty_cells():
    assert check_completeness(rows_of(row(room="", ext_phone=""))) == []


@pytest.mark.parametrize("field,value,code", [
    ("staff_id", "S1234", "V1"), ("staff_id", "s12345", "V1"),
    ("email", "a@b.co; b@c.co", "V2"), ("email", "a@b.co b@c.co", "V2"),
    ("email", "a@b.co,b@c.co", "V2"), ("email", "a@@b.co", "V3"),
    ("email", "a@b", "V3"), ("email", "a@b.co.", "V3"),
    ("ext_phone", "123", "V4"), ("room", "304a", "V5"),
    ("room", "304А", "V5"), ("room", "304аа", "V5"),
    ("hire_date", "2025-02-29", "V6"), ("hire_date", "2024/02/29", "V6"),
    ("updated_at", "20250228", "V6"), ("hire_date", "2026-09-02", "V7"),
])
def test_invalid_format_or_range(field, value, code):
    assert codes(check_validity(rows_of(row(**{field: value})))) == [(2, code)]


def test_valid_boundaries_and_optional_values():
    assert check_validity(rows_of(
        row(hire_date="2026-09-01", room="321а", ext_phone="0123"),
        row(hire_date="2024-02-29", room="", ext_phone=""),
        row(room="304", email="abc@sub.example.edu"),
    )) == []


@pytest.mark.parametrize("field,value,code", [
    ("lastname", " Бат", "S1"), ("firstname", "Бат Болд", "S1"),
    ("firstname", "Бoлд", "S2"), ("lastname", "Бат1", "S2"),
    ("job_title", "багш", "S3"), ("education", "Магистр ", "S4"),
    ("education", "Master", "S4"),
])
def test_inconsistent_text(field, value, code):
    assert codes(check_consistency(rows_of(row(**{field: value})))) == [(2, code)]


def test_cyrillic_and_hyphen():
    assert check_consistency(rows_of(row(firstname="Өлзий-Үжин", lastname="Ёндон"))) == []


def test_unknown_id_and_known_id_wrong_name():
    units = {"U01": "Захиргаа"}
    rows = rows_of(row(unit_id="U99"), row())
    assert codes(check_accuracy(rows, units)) == [(2, "A1"), (3, "A2")]


def test_matching_or_missing_unit():
    units = {"U01": row()["unit_name"]}
    assert check_accuracy(rows_of(row(), row(unit_id=""), row(unit_name="-")), units) == []


def test_stale_by_one_day():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [(2, "T1")]


def test_exactly_two_years_and_invalid_date_are_not_stale():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"), row(),
                                    row(updated_at="2023-02-29"))) == []


def test_singletons_use_only_selected_fields():
    rows = rows_of(row(), row(firstname="Сүх"), row(education="Доктор"))
    assert k_anonymity(rows) == [4]
    assert k_anonymity(rows, qi=("unit_id",)) == []
    assert k_anonymity([]) == []
