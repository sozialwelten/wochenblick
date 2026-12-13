# SPDX-License-Identifier: GPL-3.0-or-later
"""Wochenblick: zeigt die Termine der kommenden sieben Tage aus der Nextcloud."""

import os
from datetime import date, datetime, time, timedelta
from pathlib import Path

import caldav
from dotenv import load_dotenv
from rich.console import Console
from rich.markup import escape
from rich.table import Table

KALENDER = ["Geburtstage", "Freizeittermine", "Business"]
FARBEN = {"Geburtstage": "magenta", "Freizeittermine": "green", "Business": "cyan"}
TAGE = 7
WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def ortszeit(beginn):
    """Macht aus einem Datum oder einer Uhrzeit einen Zeitpunkt in Ortszeit."""
    if isinstance(beginn, datetime):
        if beginn.tzinfo is not None:
            beginn = beginn.astimezone()
        return beginn.replace(tzinfo=None)
    return datetime.combine(beginn, time.min)


# Zugangsdaten aus der .env neben dem Skript, egal aus welchem Ordner es aufgerufen wird
load_dotenv(Path(__file__).resolve().parent / ".env")

url = os.environ["NC_URL"]
benutzer = os.environ["NC_BENUTZER"]
passwort = os.environ["NC_APP_PASSWORT"]

heute = date.today()
start = datetime.combine(heute, time.min).astimezone()
ende = start + timedelta(days=TAGE)

termine = []

with caldav.DAVClient(url=url, username=benutzer, password=passwort) as client:
    for kalender in client.principal().calendars():
        name = kalender.get_display_name()
        if name not in KALENDER:
            continue
        for ereignis in kalender.search(event=True, start=start, end=ende, expand=True):
            komponente = ereignis.icalendar_component
            beginn = komponente.get("dtstart").dt
            titel = str(komponente.get("summary", "(ohne Titel)"))
            ganztags = not isinstance(beginn, datetime)
            termine.append((ortszeit(beginn), ganztags, titel, name))

termine.sort()

tabelle = Table(title=f"Wochenblick ab {heute:%d.%m.%Y}")
tabelle.add_column("Tag")
tabelle.add_column("Zeit", justify="right")
tabelle.add_column("Termin")
tabelle.add_column("Kalender")

for versatz in range(TAGE):
    tag = heute + timedelta(days=versatz)
    beschriftung = f"{WOCHENTAGE[tag.weekday()]} {tag:%d.%m.}"
    stil = "bold yellow" if versatz == 0 else None
    am_tag = [t for t in termine if t[0].date() == tag]

    if not am_tag:
        tabelle.add_row(beschriftung, "", "[dim]frei[/dim]", "", style=stil)

    for nummer, (zeitpunkt, ganztags, titel, name) in enumerate(am_tag):
        uhrzeit = "ganztags" if ganztags else f"{zeitpunkt:%H:%M}"
        farbe = FARBEN.get(name, "white")
        tabelle.add_row(
            beschriftung if nummer == 0 else "",
            uhrzeit,
            escape(titel),
            f"[{farbe}]{name}[/{farbe}]",
            style=stil,
        )

    tabelle.add_section()

Console().print(tabelle)
