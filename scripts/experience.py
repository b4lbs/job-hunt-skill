#!/usr/bin/env python3
"""Add up months of experience from role dates, counting overlapping months once.

  experience.py "Employer A=2021-03:2023-08" "Employer B=2023-08:present" [--claimed 5]

Each role is NAME=START:END with months as YYYY-MM; END can be "present". Both months count.
With --claimed N, exit 1 when the dates support less than N years.
For one technology, pass only the roles where it was really used.
"""
import argparse
import datetime as dt
import re
import sys


def month(text, today):
    if text.lower() == "present":
        return today.year * 12 + today.month - 1
    m = re.fullmatch(r"(\d{4})-(\d{2})", text)
    if not m or not 1 <= int(m[2]) <= 12:
        raise ValueError(f"'{text}' is not YYYY-MM or present")
    return int(m[1]) * 12 + int(m[2]) - 1


def role(text, today):
    name, _, dates = text.rpartition("=")
    start, sep, end = dates.partition(":")
    if not sep:
        raise ValueError(f"'{text}' needs START:END")
    start, end = month(start, today), month(end, today)
    if end < start:
        raise ValueError(f"'{text}' ends before it starts")
    return name or dates, start, end


def words(months):
    years, rest = divmod(months, 12)
    parts = [f"{n} {unit}{'' if n == 1 else 's'}" for n, unit in ((years, "year"), (rest, "month")) if n]
    return " ".join(parts) or "0 months"


def label(index):
    return f"{index // 12}-{index % 12 + 1:02d}"


def main(argv=None, today=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("roles", nargs="+", metavar="NAME=START:END")
    p.add_argument("--claimed", type=float, help="years stated in the resume or by the user")
    a = p.parse_args(argv)
    try:
        roles = [role(r, today or dt.date.today()) for r in a.roles]
    except ValueError as e:
        p.error(str(e))
    worked = sorted({m for _, start, end in roles for m in range(start, end + 1)})
    for name, start, end in sorted(roles, key=lambda r: r[1]):
        print(f"{name}: {words(end - start + 1)}")
    for before, after in zip(worked, worked[1:]):
        if after - before > 1:
            print(f"gap: {words(after - before - 1)} ({label(before + 1)} to {label(after - 1)})")
    print(f"total: {words(len(worked))}")
    if a.claimed and len(worked) < a.claimed * 12:
        print(f"claimed {a.claimed:g} years, the dates support {len(worked) / 12:.1f}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
