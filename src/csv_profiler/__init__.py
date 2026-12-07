"""py-csv-profiler: Fast CSV schema, type inference, and null-distribution profiler."""

import csv
import io
from dataclasses import dataclass


@dataclass(frozen=True)
class ColumnProfile:
    name: str
    inferred_type: str
    non_null: int
    null_count: int
    unique_count: int


def _infer_type(values: list[str]) -> str:
    non_empty = [v for v in values if v != ""]
    if not non_empty:
        return "empty"
    if all(v.lstrip("-").isdigit() for v in non_empty):
        return "int"
    try:
        for v in non_empty:
            float(v)
        return "float"
    except ValueError:
        return "string"


def profile_csv_text(csv_text: str) -> list[ColumnProfile]:
    reader = csv.DictReader(io.StringIO(csv_text))
    if not reader.fieldnames:
        return []
    cols: dict[str, list[str]] = {name: [] for name in reader.fieldnames}
    for row in reader:
        for name in reader.fieldnames:
            cols[name].append((row.get(name) or "").strip())

    profiles: list[ColumnProfile] = []
    for name, vals in cols.items():
        non_empty = [v for v in vals if v != ""]
        profiles.append(
            ColumnProfile(
                name=name,
                inferred_type=_infer_type(vals),
                non_null=len(non_empty),
                null_count=len(vals) - len(non_empty),
                unique_count=len(set(non_empty)),
            )
        )
    return profiles
