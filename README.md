# wochenblick

Zeigt die Termine der nächsten 7 Tage aus Nextcloud-Kalendern als Tabelle im Terminal, zum Abgleich mit anderen Quellen. Ausführlich in `man wochenblick`.

## Einrichtung

    git clone git@github.com:sozialwelten/wochenblick.git
    wochenblick/einrichten

`einrichten` legt die venv an und installiert die Pakete aus `requirements.txt`, falls die venv fehlt, und verknüpft den Befehl `wochenblick` nach `~/bin` und die Manpage nach `~/.local/share/man/man1`.

In der Nextcloud unter Persönliche Einstellungen, Sicherheit, ein App-Passwort anlegen. Dann im Ordner des Repos eine Datei `.env` mit diesem Inhalt anlegen und mit `chmod 600 .env` schützen:

    NC_URL=https://nextcloud.example.org/remote.php/dav
    NC_BENUTZER=benutzername
    NC_APP_PASSWORT=app-passwort

Die `.env` gehört nicht ins Repository, `.gitignore` schließt sie aus.

## Aufruf

    wochenblick

## Anpassen

Oben in `wochenblick.py`:

- `KALENDER`: Anzeigenamen der Kalender, die abgefragt werden
- `FARBEN`: Farbe je Kalender in der Tabelle
- `TAGE`: wie viele Tage ab heute angezeigt werden

## Lizenz

GPL-3.0-or-later, Lizenztext in `LICENSE`.
