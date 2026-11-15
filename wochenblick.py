"""Wochenblick: zeigt die Termine der kommenden sieben Tage aus der Nextcloud."""

import os
from datetime import date, datetime, time, timedelta

import caldav
from dotenv import load_dotenv

KALENDER = ["Geburtstage", "Freizeittermine", "Business"]
TAGE = 7
WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def ortszeit(beginn):
    """Macht aus einem Datum oder einer Uhrzeit einen Zeitpunkt in Ortszeit."""
    if isinstance(beginn, datetime):
        if beginn.tzinfo is not None:
            beginn = beginn.astimezone()
        return beginn.replace(tzinfo=None)
    return datetime.combine(beginn, time.min)


load_dotenv()

url = os.environ["NC_URL"]
benutzer = os.environ["NC_BENUTZER"]
passwort = os.environ["NC_APP_PASSWORT"]

start = datetime.combine(date.today(), time.min).astimezone()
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

for zeitpunkt, ganztags, titel, name in sorted(termine):
    tag = WOCHENTAGE[zeitpunkt.weekday()]
    uhrzeit = "ganztags" if ganztags else zeitpunkt.strftime("%H:%M")
    print(f"{tag} {zeitpunkt:%d.%m.}  {uhrzeit:>8}  {titel}  [{name}]")
