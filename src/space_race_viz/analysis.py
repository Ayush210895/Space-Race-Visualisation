"""Business-facing analysis summaries for the space race datasets."""

from __future__ import annotations

from pathlib import Path
from statistics import mean

from .data import (
    count_by,
    load_agency_budgets,
    load_engineering_missions,
    load_isro_missions,
    load_space_race_launches,
)


def top_n(counts: dict[str, int], n: int = 10) -> list[tuple[str, int]]:
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def pct(part: int | float, whole: int | float) -> float:
    return round((part / whole) * 100, 2) if whole else 0.0


def yearly_counts(items: list[object], attr: str) -> dict[int, int]:
    counts: dict[int, int] = {}
    for item in items:
        year = getattr(item, attr)
        counts[year] = counts.get(year, 0) + 1
    return dict(sorted(counts.items()))


def space_race_summary(root: Path | None = None) -> dict[str, object]:
    launches = load_space_race_launches(root)
    mission_counts = count_by(launch.mission_status for launch in launches)
    rocket_counts = count_by(launch.rocket_status for launch in launches)
    company_counts = count_by(launch.company for launch in launches)
    country_counts = count_by(launch.country for launch in launches)
    years = [launch.year for launch in launches]
    known_costs = [launch.rocket_cost_million for launch in launches if launch.rocket_cost_million is not None]

    return {
        "total_launches": len(launches),
        "year_min": min(years),
        "year_max": max(years),
        "companies": len(company_counts),
        "countries": len(country_counts),
        "success_rate": pct(mission_counts.get("Success", 0), len(launches)),
        "active_rocket_share": pct(rocket_counts.get("Active", 0), len(launches)),
        "average_known_rocket_cost_million": round(mean(known_costs), 2) if known_costs else 0.0,
        "mission_status_counts": mission_counts,
        "rocket_status_counts": rocket_counts,
        "launches_by_year": yearly_counts(launches, "year"),
        "top_companies": top_n(company_counts),
        "top_countries": top_n(country_counts),
    }


def mission_engineering_summary(root: Path | None = None) -> dict[str, object]:
    missions = load_engineering_missions(root)
    status_counts = count_by(mission.mission_status for mission in missions)
    company_counts = count_by(mission.company for mission in missions)
    vehicle_counts = count_by(mission.vehicle_type for mission in missions)
    known_payloads = [m.payload_mass_kg for m in missions if m.payload_mass_kg is not None]
    known_thrust = [m.liftoff_thrust_kn for m in missions if m.liftoff_thrust_kn is not None]

    return {
        "total_missions": len(missions),
        "success_rate": pct(status_counts.get("Success", 0), len(missions)),
        "average_payload_mass_kg": round(mean(known_payloads), 2) if known_payloads else 0.0,
        "average_liftoff_thrust_kn": round(mean(known_thrust), 2) if known_thrust else 0.0,
        "mission_status_counts": status_counts,
        "top_companies": top_n(company_counts),
        "top_vehicle_types": top_n(vehicle_counts),
    }


def agency_budget_summary(root: Path | None = None) -> dict[str, object]:
    budgets = load_agency_budgets(root)
    totals = {f"{budget.agency} ({budget.country})": budget.total_budget_billions for budget in budgets}
    year_totals: dict[int, float] = {}
    for budget in budgets:
        for year, value in budget.yearly_budget_billions.items():
            year_totals[year] = year_totals.get(year, 0.0) + value

    return {
        "agency_count": len(budgets),
        "total_budget_billions": round(sum(totals.values()), 2),
        "top_agencies": sorted(totals.items(), key=lambda item: (-item[1], item[0])),
        "year_totals": {year: round(value, 2) for year, value in sorted(year_totals.items())},
    }


def isro_summary(root: Path | None = None) -> dict[str, object]:
    missions = load_isro_missions(root)
    outcome_counts = count_by(mission.outcome for mission in missions)
    launcher_counts = count_by(mission.launcher_type for mission in missions)
    application_counts = count_by(mission.application for mission in missions)
    successful = sum(count for outcome, count in outcome_counts.items() if "successful" == outcome.lower())

    return {
        "total_missions": len(missions),
        "success_rate": pct(successful, len(missions)),
        "outcome_counts": outcome_counts,
        "top_launcher_types": top_n(launcher_counts),
        "top_applications": top_n(application_counts),
    }
