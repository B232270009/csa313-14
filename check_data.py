"""Ажил 4. Хэрэглэгчийн CSV файлын таван шалгуурыг шалгана."""

import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path

FIELDS = ["name", "email", "age", "country", "role"]
EXPECTED_ROWS = 20
EMAIL = re.compile(
    r"[\w%+-]+(?:\.[\w%+-]+)*@"
    r"(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]+"
)


def check_row(row):
    for field in FIELDS:
        if not row.get(field, "").strip():
            yield f"{field} хоосон"

    email = row.get("email", "")
    if email.strip() and not EMAIL.fullmatch(email):
        yield f"email={email} — формат буруу"

    age = row.get("age", "").strip()
    if age:
        if not re.fullmatch(r"-?[0-9]+", age):
            yield f"age={age} — тоон бичлэг буруу"
        elif not 0 < int(age) < 120:
            yield f"age={age} — мужаас гадуур"


def check_data(path):
    issues = []
    email_lines = defaultdict(list)
    count = 0
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        try:
            if next(reader, []) != FIELDS:
                return ["Мөр 1: баганын нэр эсвэл дараалал буруу"]

            # Ишлэлтэй утга хэд хэдэн мөр дамнавал эхэлсэн мөрийг заана.
            line = reader.line_num + 1
            for values in reader:
                count += 1
                if len(values) > len(FIELDS):
                    issues.append(f"Мөр {line}: илүү багана байна")
                row = dict(zip(FIELDS, values))
                issues.extend(f"Мөр {line}: {msg}" for msg in check_row(row))
                key = row.get("email", "").strip().casefold()
                if key:
                    email_lines[key].append(line)
                line = reader.line_num + 1
        except csv.Error as error:
            issues.append(f"Мөр {reader.line_num}: CSV бүтэц буруу — {error}")
            return issues

    if count != EXPECTED_ROWS:
        issues.insert(0, f"Мөрийн тоо: {count} (хүлээгдсэн {EXPECTED_ROWS})")
    for email, lines in email_lines.items():
        if len(lines) > 1:
            numbers = ", ".join(map(str, lines))
            issues.append(f"Мөр {numbers}: {email} давхардсан")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        problems = check_data(args.file)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(f"Файл: {args.file}")
    for problem in problems:
        print(problem)
    print(f"Нийт асуудал: {len(problems)}")
    raise SystemExit(1 if problems else 0)
