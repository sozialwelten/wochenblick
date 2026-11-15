# wochenblick

Zeigt die Termine der nächsten 7 Tage aus Nextcloud-Kalendern als Tabelle im Terminal, zum Abgleich mit anderen Quellen.

## Einrichtung

```
git clone git@github.com:sozialwelten/wochenblick.git
cd wochenblick
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

In der Nextcloud unter Persönliche Einstellungen → Sicherheit ein App-Passwort anlegen. Dann im Projektordner eine Datei `.env` mit diesem Inhalt anlegen und mit `chmod 600 .env` schützen:

```
NC_URL=https://nextcloud.example.org/remote.php/dav
NC_BENUTZER=benutzername
NC_APP_PASSWORT=app-passwort
```

Die `.env` gehört nicht ins Repository.

## Aufruf

```
.venv/bin/python wochenblick.py
```

## Anpassen

Oben in `wochenblick.py`:

- `KALENDER`: Anzeigenamen der Kalender, die abgefragt werden
- `FARBEN`: Farbe je Kalender in der Tabelle
- `TAGE`: wie viele Tage ab heute angezeigt werden
