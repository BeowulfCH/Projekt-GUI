# Arbeitstag 2

## Datum
06.05.2026

## Ziele des Tages
- Datenmodelle weiter aufbauen
- Timerlogik umsetzen
- ersten automatisierten Test erstellen
- laufende Dokumentation ergänzen und strukturieren

## Erledigte Arbeiten
- Projekt lokal von GitHub übernommen und in VS Code geöffnet
- `media_file.py` fertiggestellt
- `preset.py` erstellt und vervollständigt
- `timer_state.py` erstellt
- `timer_service.py` erstellt
- `app.py` für einen ersten manuellen Probelauf verwendet
- `pytest` installiert
- `test_timer_service.py` erstellt
- erster automatisierter Test erfolgreich ausgeführt
- Dokumentationsordner angelegt bzw. ergänzt
- Arbeitstag-Dokumentation nachträglich weitergeführt

## Ergebnisse
- Die Grundstruktur für Medien, Presets und Timer ist vorhanden.
- Der Timer funktioniert in einem manuellen Probelauf korrekt.
- Der erste automatisierte Test mit `pytest` wurde erfolgreich bestanden.

## Entscheidungen
- Tests werden mit `pytest` umgesetzt.
- `app.py` dient vorerst als einfacher manueller Probelauf und wird später angepasst oder ersetzt.
- Die README bleibt die zentrale Projektübersicht.
- Die laufende Arbeitsdokumentation wird separat im Dokumentationsordner geführt.

## Bezug zu KISS, DRY, SOLID

### KISS
- Fokus auf kleine, funktionierende Grundbausteine
- noch keine unnötige Erweiterung durch GUI-Komplexität oder Hardwareanbindung
- Timer zuerst in einfacher Form umgesetzt

### DRY
- Timerzustand in `TimerState` gekapselt
- Timerlogik zentral in `TimerService`
- Medien und Presets als wiederverwendbare Klassen aufgebaut

### SOLID
- `MediaFile`, `Preset` und `TimerState` haben jeweils eine klar abgegrenzte Verantwortung
- `TimerService` enthält nur die Timerlogik
- Tests wurden getrennt von der eigentlichen Programmausführung aufgebaut
- Trennung in `models`, `services` und `tests` wurde weitergeführt

## Probleme / offene Punkte
- Die Testdatei wurde anfangs direkt gestartet, was zu einem Importproblem führte.
- `pytest` musste zuerst installiert werden.
- Es ist noch offen, wann `app.py` vom Probelauf zur eigentlichen Startdatei umgebaut wird.

## Nächste Schritte
- weiteren Timer-Test ergänzen
- `requirements.txt` vervollständigen
- GUI mit guizero beginnen
- Datenbankanbindung vorbereiten
