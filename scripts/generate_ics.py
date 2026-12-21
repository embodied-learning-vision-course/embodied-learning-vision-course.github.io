#!/usr/bin/env python3
"""Generate assets/elv_2027.ics from _data/schedule.yml and _data/course.yml.

Zero external dependencies beyond PyYAML (falls back to simple parser if absent).
"""

from __future__ import annotations

import datetime as dt
import pathlib
import sys

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEDULE_PATH = ROOT / "_data" / "schedule.yml"
COURSE_PATH = ROOT / "_data" / "course.yml"
OUT_PATH = ROOT / "assets" / "elv_2027.ics"

VTIMEZONE_NY = """BEGIN:VTIMEZONE
TZID:America/New_York
BEGIN:STANDARD
DTSTART:19701101T020000
RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU
TZOFFSETFROM:-0400
TZOFFSETTO:-0500
TZNAME:EST
END:STANDARD
BEGIN:DAYLIGHT
DTSTART:19700308T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU
TZOFFSETFROM:-0500
TZOFFSETTO:-0400
TZNAME:EDT
END:DAYLIGHT
END:VTIMEZONE"""


def escape_ics(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace("\n", "\\n")
        .replace(",", "\\,")
        .replace(";", "\\;")
    )


def fold_line(line: str, limit: int = 75) -> str:
    if len(line.encode("utf-8")) <= limit:
        return line
    out = []
    current = ""
    for ch in line:
        if len((current + ch).encode("utf-8")) > limit:
            out.append(current)
            current = " " + ch
        else:
            current += ch
    if current:
        out.append(current)
    return "\r\n".join(out)


def build_ics() -> str:
    schedule = yaml.safe_load(SCHEDULE_PATH.read_text(encoding="utf-8"))
    course = yaml.safe_load(COURSE_PATH.read_text(encoding="utf-8"))
    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    location = course["logistics"]["location"]

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//NYU ELV//Spring 2027 Course Calendar//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:ELV 2027 — Embodied Learning & Vision (NYU)",
        "X-WR-TIMEZONE:America/New_York",
        *VTIMEZONE_NY.splitlines(),
    ]

    for item in schedule:
        week = item["week"]
        iso = item["iso_date"]
        d = dt.date.fromisoformat(iso)
        date_str = d.strftime("%Y%m%d")

        if item.get("type") == "holiday":
            next_day = (d + dt.timedelta(days=1)).strftime("%Y%m%d")
            summary = f"ELV 2027 (Week {week}): {item['title']}"
            desc = " ".join(item.get("lecture_topics", []))
            lines.extend(
                [
                    "BEGIN:VEVENT",
                    f"UID:elv2027-week{week}@elvcourse.org",
                    f"DTSTAMP:{now_utc}",
                    f"DTSTART;VALUE=DATE:{date_str}",
                    f"DTEND;VALUE=DATE:{next_day}",
                    f"SUMMARY:{escape_ics(summary)}",
                    f"DESCRIPTION:{escape_ics(desc)}",
                    "END:VEVENT",
                ]
            )
            continue

        exam_prefix = f"[Quick Exam {item['exam']['number']}] " if item.get("exam") else ""
        summary = f"ELV 2027 Wk {week}: {exam_prefix}{item['title']}"
        desc_parts = []
        if item.get("exam"):
            ex = item["exam"]
            desc_parts.append(f"Quick Exam {ex['number']}: {ex['time']} — Covers {ex['covers']}")
        if item.get("time_budget"):
            desc_parts.append(f"Pacing: {item['time_budget']}")
        if item.get("speaker"):
            desc_parts.append(f"Guest Speaker: {item['speaker']}")
        if item.get("lecture_topics"):
            desc_parts.append("Topics: " + "; ".join(item["lecture_topics"]))
        if item.get("tutorial"):
            t = item["tutorial"]
            desc_parts.append(f"Lab {t['number']}: {t['title']} ({t['lead']})")
        if item.get("seminar"):
            s = item["seminar"]
            desc_parts.append(f"Seminar {s['number']}: {s['theme']} ({s['duration']})")
        if item.get("milestone"):
            desc_parts.append(f"Milestone: {item['milestone']}")
        desc_parts.append("Course site: https://elvcourse.org/content")

        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:elv2027-week{week}@elvcourse.org",
                f"DTSTAMP:{now_utc}",
                f"DTSTART;TZID=America/New_York:{date_str}T144500",
                f"DTEND;TZID=America/New_York:{date_str}T174500",
                f"LOCATION:{escape_ics(location)}",
                f"SUMMARY:{escape_ics(summary)}",
                f"DESCRIPTION:{escape_ics(chr(10).join(desc_parts))}",
                "END:VEVENT",
            ]
        )

    # Dedicated all-day deadline reminders for major milestones
    deadlines = [
        ("intake", "2027-01-22", "ELV 2027 Due: Week 1 Intake & Background Survey",
         "Complete the Week 1 intake survey on Brightspace."),
        ("teams", "2027-02-23", "ELV 2027 Due: Team Formation & Seminar Track Sign-Up",
         "Submit your 3-student unified team (Seminar + Project) and ranked seminar track preferences."),
        ("proposal", "2027-03-12", "ELV 2027 Due: Project Proposal (2 pages)",
         "Submit 2-page project proposal and book mandatory instructor/TA proposal office hours."),
        ("report", "2027-05-07", "ELV 2027 Due: Final Project Report & Code Link",
         "Submit 6-8 page NeurIPS-format final report + reproducible repository link."),
    ]
    for slug, iso, title, desc in deadlines:
        d = dt.date.fromisoformat(iso)
        date_str = d.strftime("%Y%m%d")
        next_day = (d + dt.timedelta(days=1)).strftime("%Y%m%d")
        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:elv2027-deadline-{slug}@elvcourse.org",
                f"DTSTAMP:{now_utc}",
                f"DTSTART;VALUE=DATE:{date_str}",
                f"DTEND;VALUE=DATE:{next_day}",
                f"SUMMARY:{escape_ics(title)}",
                f"DESCRIPTION:{escape_ics(desc)}",
                "END:VEVENT",
            ]
        )

    lines.append("END:VCALENDAR")
    folded = [fold_line(l) for l in lines]
    return "\r\n".join(folded) + "\r\n"


if __name__ == "__main__":
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(build_ics(), encoding="utf-8")
    print(f"Wrote {OUT_PATH}")
