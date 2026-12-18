#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
import unicodedata
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


OPTIONAL = {"room", "ext_phone"}
PLACEHOLDERS = {"", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}
TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
    "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
    "Инженер", "Менежер",
}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
EMAIL = re.compile(r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+")
FRESH_FROM = date(2024, 9, 1)


def missing(value):
    return value is None or value.strip().casefold() in PLACEHOLDERS


def cyrillic(char):
    return char.isalpha() and "CYRILLIC" in unicodedata.name(char, "")


def parse_date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def check_uniqueness(rows):
    found, seen, owners = [], {}, {}
    for n, r in rows:
        key = tuple(sorted(r.items()))
        if key in seen:
            found.append((n, f"U1 {seen[key]}-р мөрийн хуулбар"))
            continue
        seen[key] = n
        staff_id = r["staff_id"]
        name = (r["lastname"], r["firstname"])
        if missing(staff_id) or any(missing(v) for v in name):
            continue
        owner, first = owners.setdefault(staff_id, (name, n))
        if owner != name:
            found.append((n, f"U2 {staff_id} нь {first}-р мөрд өөр нэртэй"))
    return found


def check_completeness(rows):
    found = []
    for n, r in rows:
        for field, value in r.items():
            if not value:
                if field not in OPTIONAL:
                    found.append((n, f"C1 {field} хоосон"))
            elif missing(value):
                found.append((n, f"C2 {field} орлуулагч {value!r}"))
    return found


def valid_room(value):
    return bool(re.fullmatch(r"[0-9]{3}", value[:3])) and (
        len(value) == 3 or
        (len(value) == 4 and cyrillic(value[3]) and value[3].islower())
    )


def check_validity(rows):
    found = []
    for n, r in rows:
        for field, code, pattern in [
            ("staff_id", "V1", r"S[0-9]{5}"),
            ("ext_phone", "V4", r"[0-9]{4}"),
        ]:
            if not missing(r[field]) and not re.fullmatch(pattern, r[field]):
                found.append((n, f"{code} {field} формат буруу"))
        email = r["email"]
        if not missing(email):
            parts = re.split(r"[,;\s]+", email)
            if sum("@" in part for part in parts) > 1:
                found.append((n, "V2 нэг нүдэнд олон хаяг"))
            elif not EMAIL.fullmatch(email):
                found.append((n, "V3 и-мэйлийн формат буруу"))
        if not missing(r["room"]) and not valid_room(r["room"]):
            found.append((n, "V5 өрөөний формат буруу"))
        for field in ("hire_date", "updated_at"):
            if missing(r[field]):
                continue
            parsed = parse_date(r[field])
            if parsed is None:
                found.append((n, f"V6 {field} огноо буруу"))
            elif field == "hire_date" and parsed > AS_OF:
                found.append((n, "V7 ажилд орсон огноо ирээдүйд байна"))
    return found


def check_consistency(rows):
    found = []
    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]
            if missing(value):
                continue
            if any(c.isspace() for c in value):
                found.append((n, f"S1 {field} илүү зайтай"))
            if any(not (cyrillic(c) or c == "-" or c.isspace()) for c in value):
                found.append((n, f"S2 {field} зөвшөөрөөгүй тэмдэгттэй"))
        for field, allowed, code in [
            ("job_title", TITLES, "S3"), ("education", EDUCATION, "S4")
        ]:
            if not missing(r[field]) and r[field] not in allowed:
                found.append((n, f"{code} {field} жагсаалтад байхгүй"))
    return found


def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        uid = r["unit_id"]
        if missing(uid):
            continue
        if uid not in units:
            found.append((n, "A1 нэгжийн код лавлахад байхгүй"))
        elif not missing(r["unit_name"]) and r["unit_name"] != units[uid]:
            found.append((n, f"A2 {uid} нэгжийн зөв нэр: {units[uid]}"))
    return found


def check_timeliness(rows):
    found = []
    for n, r in rows:
        updated = parse_date(r["updated_at"]) if not missing(r["updated_at"]) else None
        if updated and updated < FRESH_FROM:
            found.append((n, "T1 хоёр жилээс удаан шинэчлээгүй"))
    return found


def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Return row numbers whose raw quasi-identifier tuple occurs once."""
    keys = [(n, tuple(r[field] for field in qi)) for n, r in rows]
    counts = Counter(key for _, key in keys)
    return [n for n, key in keys if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
