"""Print raw frequencies without normalizing spelling or whitespace."""
from collections import Counter

from check_staff import load


def profile(rows):
    print(f"Нийт {len(rows)} мөр. Хоосон утгад дан зайг оруулав.")
    for field in rows[0][1]:
        counts = Counter(row[field] for _, row in rows)
        blank = sum(n for value, n in counts.items() if not value.strip())
        print(f"\n== {field}: ялгаатай {len(counts)}, хоосон {blank} ==")
        for value, n in sorted(counts.items()):
            print(f"{n:3} {value!r}")


if __name__ == "__main__":
    profile(load("staff.csv"))
