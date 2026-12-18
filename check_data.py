"""Check the five quality rules for Lab 14 synthetic users."""

import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path

FIELDS = ["name", "email", "age", "country", "role"]
EMAIL = re.compile(r"[^@\s.,]+(?:\.[^@\s.,]+)*@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]+")


def check_data(path):
    issues = []
    emails = defaultdict(list)
    count = 0
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        if next(reader, []) != FIELDS:
            return ["Мөр 1: баганын нэр эсвэл дараалал буруу"]

        for count, values in enumerate(reader, start=1):
            line = count + 1
            if len(values) > len(FIELDS):
                issues.append(f"Мөр {line}: илүү багана байна")
            row = dict.fromkeys(FIELDS, "")
            row.update(zip(FIELDS, values))
            for field, value in row.items():
                if not value.strip():
                    issues.append(f"Мөр {line}: {field} хоосон")

            email = row["email"]
            if email.strip():
                emails[email.strip().casefold()].append(line)
                if not EMAIL.fullmatch(email):
                    issues.append(f"Мөр {line}: email={email} — формат буруу")

            age = row["age"].strip()
            if age:
                if not age.isdecimal():
                    issues.append(f"Мөр {line}: age={age} — тоон бичлэг буруу")
                elif not 0 < int(age) < 120:
                    issues.append(f"Мөр {line}: age={age} — мужаас гадуур")

    if count != 20:
        issues.insert(0, f"Мөрийн тоо: {count} (хүлээгдсэн 20)")
    for email, lines in emails.items():
        if len(lines) > 1:
            numbers = ", ".join(map(str, lines))
            issues.append(f"Мөр {numbers}: {email} давхардсан")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    problems = check_data(args.file)
    print(f"Файл: {args.file}")
    for problem in problems:
        print(problem)
    print(f"Нийт асуудал: {len(problems)}")
    raise SystemExit(1 if problems else 0)
