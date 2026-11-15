"""Wochenblick: zeigt die Termine der kommenden sieben Tage aus der Nextcloud."""

import os

import caldav
from dotenv import load_dotenv

load_dotenv()

url = os.environ["NC_URL"]
benutzer = os.environ["NC_BENUTZER"]
passwort = os.environ["NC_APP_PASSWORT"]

with caldav.DAVClient(url=url, username=benutzer, password=passwort) as client:
    for kalender in client.principal().calendars():
        print(kalender.get_display_name())
