"""Training rules: the single source the scheduled tasks read first.

``get_training_rules`` returns ``data/reglas_entrenamiento.md`` (Lander's
calendar, strength templates, weekly review rules and how to encode each
session in the connector) plus the deterministic parts the tasks used to get
wrong: which week (A/B) comes next, its dates and the calendar names.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

from garmin_mcp import server as _s

mcp: FastMCP[Any] = vars(_s)["mcp"]

RULES_PATH = Path(__file__).parent / "data" / "reglas_entrenamiento.md"
# Week of Monday 19/10/2026 is a "B" week; weeks alternate from there. Since
# 14/12/2026 the letter only picks Friday's quality run (A series, B threshold).
REFERENCE_MONDAY = dt.date(2026, 10, 19)
REFERENCE_LETTER = "B"
DAY_LETTERS = "LMXJVSD"
REST_DAY = "Descanso total (no programar)"

# Hyrox / hypertrophy plan after the Valencia marathon (06/12/2026).
PLAN_START = dt.date(2026, 12, 14)  # earlier weeks are outside this plan
STANDARD_FROM = dt.date(2026, 12, 28)  # full standard week from here on
FIRST_STANDARD_WEDNESDAY = dt.date(2026, 12, 30)
EASY_RUN_START_KM, EASY_RUN_MAX_KM = 10, 14
LONG_RUN_BASE_KM, LONG_RUN_MAX_KM = 12, 21
# Long-run ramp set by Lander (+2 km a week, 19 the week before the first half).
LONG_RUN_RAMP: dict[dt.date, int] = {
    dt.date(2026, 12, 27): 12,
    dt.date(2027, 1, 3): 14,
    dt.date(2027, 1, 10): 16,
    dt.date(2027, 1, 17): 18,
    dt.date(2027, 1, 24): 19,
}
FIRST_HALF_MARATHON = dt.date(2027, 1, 31)  # then the last Sunday of every month
AFTER_HALF_FIRST_SUNDAY, AFTER_HALF_START_KM = dt.date(2027, 2, 7), 20

LEGS = "Pesas Hyrox Piernas 70 min"
PUSH = "Pesas Push 70 min"
PULL = "Pesas Pull 70 min"

# Dated exceptions: Monday of the week -> sessions Monday..Sunday.
WEEK_OVERRIDES: dict[dt.date, list[list[str]]] = {
    # No running: legs recover; the runs become machine cardio.
    dt.date(2026, 12, 14): [
        [],
        [LEGS],
        ["Pesas Motor Z2 50 min"],
        [PUSH],
        ["Pesas Hyrox sin carrera 55 min"],
        [PULL],
        ["Pesas Motor Z2 60 min"],
    ],
    # Back to running: short runs, no intervals yet.
    dt.date(2026, 12, 21): [
        [],
        [LEGS],
        ["Rodaje Z2 8 km"],
        [PUSH],
        ["Rodaje suave 8 km"],
        [PULL],
        ["Tirada larga 12 km"],
    ],
}
WEEK_NOTES: dict[dt.date, str] = {
    dt.date(
        2026, 12, 14
    ): "Semana sin carrera tras el maratón: cardio de máquinas y sin subir cargas.",
    dt.date(2026, 12, 21): "Vuelta a correr: rodajes cortos sin series; la fuerza ya progresa.",
}


def week_letter(day: dt.date) -> str:
    """'A' or 'B' for the week that contains ``day``."""
    monday = day - dt.timedelta(days=day.weekday())
    weeks = (monday - REFERENCE_MONDAY).days // 7
    if weeks % 2 == 0:
        return REFERENCE_LETTER
    return "A" if REFERENCE_LETTER == "B" else "B"


def _km(value: float) -> str:
    """12 -> '12', 21.1 -> '21,1' (Spanish decimal comma)."""
    return f"{value:g}".replace(".", ",")


def easy_run_km(wednesday: dt.date) -> int:
    """Default Wednesday Z2 run: 10 km on 30/12, +1 km a week, capped at 14."""
    weeks = max(0, (wednesday - FIRST_STANDARD_WEDNESDAY).days // 7)
    return min(EASY_RUN_START_KM + weeks, EASY_RUN_MAX_KM)


def _is_last_sunday_of_month(day: dt.date) -> bool:
    return day.weekday() == 6 and (day + dt.timedelta(days=7)).month != day.month


def long_run_km(sunday: dt.date) -> float:
    """Default Sunday long run.

    Lander's ramp (+2 km a week): 27/12 12 km, 03/01 14, 10/01 16, 17/01 18,
    24/01 19, 31/01 half marathon. A half marathon on the last Sunday of each
    month from then on. Other Sundays after the first half marathon start at
    20 km (07/02) and add 1 km a week up to 21; the weekly review may change it.
    """
    if sunday >= FIRST_HALF_MARATHON and _is_last_sunday_of_month(sunday):
        return 21.1
    if sunday in LONG_RUN_RAMP:
        return float(LONG_RUN_RAMP[sunday])
    if sunday < FIRST_HALF_MARATHON:
        return float(LONG_RUN_BASE_KM)
    weeks = max(0, (sunday - AFTER_HALF_FIRST_SUNDAY).days // 7)
    return float(min(AFTER_HALF_START_KM + weeks, LONG_RUN_MAX_KM))


def _sessions(monday: dt.date, letter: str) -> list[list[str]]:
    """Sessions per weekday (Mon..Sun). Distances are defaults the weekly review may change."""
    if monday in WEEK_OVERRIDES:
        return WEEK_OVERRIDES[monday]
    wednesday = monday + dt.timedelta(days=2)
    sunday = monday + dt.timedelta(days=6)
    quality = "Series 5x1000" if letter == "A" else "Umbral 3x2 km"
    return [
        [],
        [LEGS],
        [f"Rodaje Z2 {easy_run_km(wednesday)} km"],
        [PUSH],
        [quality],
        [PULL],
        [f"Tirada larga {_km(long_run_km(sunday))} km"],
    ]


def week_plan(day: dt.date) -> dict[str, Any]:
    monday = day - dt.timedelta(days=day.weekday())
    letter = week_letter(monday)
    plan: dict[str, Any] = {
        "monday": monday.isoformat(),
        "sunday": (monday + dt.timedelta(days=6)).isoformat(),
        "letter": letter,
    }
    if monday < PLAN_START:
        # Marathon week / first recovery week: the new plan starts on 14/12.
        plan["note"] = "Fuera del plan (antes del 14/12/2026): no se programa nada."
        sessions: list[list[str]] = [[] for _ in range(7)]
        rest = ["Fuera del plan (no programar)"]
    else:
        sessions = _sessions(monday, letter)
        rest = [REST_DAY]
        if monday in WEEK_NOTES:
            plan["note"] = WEEK_NOTES[monday]
    days = []
    for i, day_sessions in enumerate(sessions):
        date = monday + dt.timedelta(days=i)
        prefix = f"Plan {DAY_LETTERS[i]} {date.strftime('%d/%m')}"
        days.append(
            {
                "date": date.isoformat(),
                "day": DAY_LETTERS[i],
                "names": [f"{prefix} {s}" for s in day_sessions] or rest,
            }
        )
    plan["days"] = days
    return plan


@mcp.tool()
async def get_training_rules(date: str | None = None) -> dict[str, Any]:
    """Lander's training rules — read this FIRST in every scheduled task.

    Returns the full rules (weekly calendar, strength templates with starting
    loads, the weekly coach review and how to encode each session with the
    connector's tools) and the computed weeks: ``this_week`` and ``next_week``
    with the A/B letter (it only picks Friday's quality run), the dates, the
    suggested calendar names including the dated post-marathon weeks, and a
    ``note`` for special weeks. Kilometres in the names are defaults; the
    weekly review may change them.

    Args:
        date: reference day YYYY-MM-DD (default today).
    """
    day = dt.date.fromisoformat(_s._normalise_date(date, _s._today_iso()))
    return {
        "today": day.isoformat(),
        "this_week": week_plan(day),
        "next_week": week_plan(day + dt.timedelta(days=7)),
        "rules": RULES_PATH.read_text(encoding="utf-8"),
    }
