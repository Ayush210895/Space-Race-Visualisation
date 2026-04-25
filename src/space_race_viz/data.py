"""Data loading and normalization for the raw project files.

The original Tableau workbook expects the root-level data files to stay in
place, so this module reads from those files without moving or rewriting them.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Launch:
    company: str
    location: str
    country: str
    year: int
    detail: str
    rocket_status: str
    mission_status: str
    rocket_cost_million: float | None


@dataclass(frozen=True)
class EngineeringMission:
    company: str
    launch_site: str
    vehicle_type: str
    mission_status: str
    liftoff_thrust_kn: float | None
    payload_to_orbit_kg: float | None
    payload_mass_kg: float | None
    failure_reason: str


@dataclass(frozen=True)
class AgencyBudget:
    agency: str
    country: str
    yearly_budget_billions: dict[int, float]
    total_budget_billions: float


@dataclass(frozen=True)
class IsroMission:
    name: str
    launch_date: str
    launcher_type: str
    orbit_type: str
    application: str
    outcome: str


def project_root(root: Path | None = None) -> Path:
    return root if root is not None else ROOT


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        rows: list[dict[str, str]] = []
        for raw in reader:
            row = {clean_header(k): clean_value(v) for k, v in raw.items() if clean_header(k)}
            rows.append(row)
        return rows


def clean_header(value: str | None) -> str:
    if value is None:
        return ""
    value = value.strip()
    return "" if value.lower().startswith("unnamed") else value


def clean_value(value: object) -> str:
    if value is None:
        return ""
    return str(value).strip()


def to_int(value: str) -> int | None:
    value = clean_value(value)
    if not value or value.upper() == "NA":
        return None
    try:
        return int(float(value.replace(",", "")))
    except ValueError:
        return None


def to_float(value: str) -> float | None:
    value = clean_value(value)
    if not value or value.upper() == "NA":
        return None
    try:
        return float(value.replace(",", ""))
    except ValueError:
        return None


def country_from_location(location: str) -> str:
    pieces = [piece.strip() for piece in location.split(",") if piece.strip()]
    return pieces[-1] if pieces else "Unknown"


def agency_and_country(name: str) -> tuple[str, str]:
    if "(" not in name or ")" not in name:
        return name, "Unknown"
    agency, rest = name.split("(", 1)
    country = rest.split(")", 1)[0].strip()
    return agency.strip(), country


def load_space_race_launches(root: Path | None = None) -> list[Launch]:
    rows = read_csv_rows(project_root(root) / "Space_Corrected.csv")
    launches: list[Launch] = []
    for row in rows:
        year = to_int(row.get("Year", ""))
        if year is None:
            continue
        location = row.get("Location", "")
        launches.append(
            Launch(
                company=row.get("Company Name", "Unknown") or "Unknown",
                location=location,
                country=country_from_location(location),
                year=year,
                detail=row.get("Detail", ""),
                rocket_status=row.get("Status Rocket", "").replace("Status", "") or "Unknown",
                mission_status=row.get("Status Mission", "Unknown") or "Unknown",
                rocket_cost_million=to_float(row.get("Rocket", "")),
            )
        )
    return launches


def load_engineering_missions(root: Path | None = None) -> list[EngineeringMission]:
    rows = read_csv_rows(project_root(root) / "SpaceMissions.csv")
    missions: list[EngineeringMission] = []
    for row in rows:
        missions.append(
            EngineeringMission(
                company=row.get("Company", "Unknown") or "Unknown",
                launch_site=row.get("Launch Site", "Unknown") or "Unknown",
                vehicle_type=row.get("Vehicle Type", "Unknown") or "Unknown",
                mission_status=row.get("Mission Status", "Unknown") or "Unknown",
                liftoff_thrust_kn=to_float(row.get("Liftoff Thrust (kN)", "")),
                payload_to_orbit_kg=to_float(row.get("Payload to Orbit (kg)", "")),
                payload_mass_kg=to_float(row.get("Payload Mass (kg)", "")),
                failure_reason=row.get("Failure Reason", ""),
            )
        )
    return missions


def load_agency_budgets(root: Path | None = None) -> list[AgencyBudget]:
    rows = read_csv_rows(project_root(root) / "Space Agency Budget.csv")
    budgets: list[AgencyBudget] = []
    for row in rows:
        agency, country = agency_and_country(row.get("Name", "Unknown"))
        yearly = {
            year: value
            for year in range(2008, 2021)
            if (value := to_float(row.get(str(year), ""))) is not None
        }
        budgets.append(
            AgencyBudget(
                agency=agency,
                country=country,
                yearly_budget_billions=yearly,
                total_budget_billions=to_float(row.get("Total", "")) or sum(yearly.values()),
            )
        )
    return budgets


def load_isro_missions(root: Path | None = None) -> list[IsroMission]:
    rows = read_csv_rows(project_root(root) / "isro.csv")
    return [
        IsroMission(
            name=row.get("Name", ""),
            launch_date=row.get("Launch Date", ""),
            launcher_type=row.get("Launcher Type", "Unknown") or "Unknown",
            orbit_type=row.get("Orbit Type", "Unknown") or "Unknown",
            application=row.get("Application", "Unknown") or "Unknown",
            outcome=row.get("Outcome", "Unknown") or "Unknown",
        )
        for row in rows
    ]


def count_by(values: Iterable[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for value in values:
        key = clean_value(value) or "Unknown"
        counts[key] = counts.get(key, 0) + 1
    return counts
