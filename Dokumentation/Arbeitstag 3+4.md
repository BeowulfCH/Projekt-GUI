# Arbeitstag 3-4

## Datum
13.05.2026 - 20.05.2026

## Ziele des Tages
- GUI weiter ausbauen
- Medienverwaltung automatisieren
- Presets in SQLite speichern und laden
- Presets im GUI auswählbar machen
- laufende Dokumentation seit dem letzten Commit zusammenfassen

## Erledigte Arbeiten
- `database.py` erstellt und Tabellen für Medien und Presets erfolgreich angelegt
- `media_repository.py` erstellt
- automatisches Einlesen von Audio- und Map-Dateien aus `assets/audio` und `assets/maps` umgesetzt
- Medien erfolgreich in SQLite gespeichert und wieder ausgelesen
- `preset_repository.py` erstellt
- Presets erfolgreich in SQLite gespeichert und wieder geladen
- GUI mit guizero weiter ausgebaut
- Hauptoberfläche mit den Bereichen Musik, Background, Timer und Presets erstellt
- Timerbereich verbessert und mit Eingabefeld sowie Start / Pause / Reset ausgestattet
- Preset-Dropdown im GUI eingebaut
- Dubletten in der Preset-Auswahl über eindeutige Namen abgefangen
- Presetauswahl so erweitert, dass ein vorhandener Timerwert übernommen wird
- `app.py` mehrfach als manueller Test- und Startpunkt verwendet
- Struktur und Zusammenspiel zwischen GUI, Services, Repositories und Datenbank weiter gefestigt

## Entscheidungen
- Die README bleibt die zentrale Projektübersicht.
- Laufende Arbeiten werden zusätzlich in separaten Markdown-Dateien dokumentiert.
- Presets sollen über einen frei wählbaren Presetnamen im GUI auswählbar sein.
- Der Timer bleibt grundsätzlich frei bedienbar und wird nur optional durch ein Preset vorbelegt.
- Medien werden automatisch aus den Projektordnern eingelesen statt manuell hart codiert.
- Die GUI wird iterativ erweitert: zuerst nur Timer funktional, andere Bereiche zunächst als Platzhalter.

## Bezug zu KISS, DRY, SOLID

### KISS
- Die GUI wurde bewusst einfach gehalten und zunächst nur mit einer klaren 2x2-Struktur aufgebaut.
- Der Timer wurde als erster funktionaler GUI-Bereich umgesetzt.
- Presets übernehmen vorerst nur den Timerwert, statt sofort alle Bereiche vollständig zu steuern.

### DRY
- Medien werden zentral über `MediaFile` modelliert und nicht mehrfach separat definiert.
- Repository-Klassen kapseln wiederverwendbare Datenbanklogik.
- Presetnamen im Dropdown werden gefiltert, damit doppelte Einträge nicht mehrfach dargestellt werden.

### SOLID
- `Database` ist nur für die Datenbankverbindung und Tabellenerstellung zuständig.
- `MediaRepository` ist nur für Medienzugriffe zuständig.
- `PresetRepository` ist nur für Presets zuständig.
- `TimerService` enthält nur die Timerlogik.
- `MainWindow` kapselt die GUI und verwendet die vorhandenen Services und Repositories.
- Die Trennung zwischen `models`, `services`, `repositories` und `gui` wurde konsequent weitergeführt.

## Probleme / offene Punkte
- Beim Testen traten zeitweise Importprobleme durch falsche Startkontexte auf.
- Die Einrückung einzelner Methoden im GUI-Code musste mehrfach korrigiert werden.
- Presets wurden bei wiederholtem Testen mehrfach in die Datenbank geschrieben.
- Aktuell werden Presets im Dropdown nur als eindeutige Namen angezeigt, die doppelten Datensätze sind jedoch weiterhin in der Datenbank vorhanden.
- Die Bereiche Musik und Background sind im GUI weiterhin Platzhalter und noch nicht funktional angebunden.

## Nächste Schritte
- Musikbereich mit echten Mediendaten aus der Datenbank verbinden
- Background-Bereich mit Battlemap-Daten verbinden
- Presets nicht nur anzeigen, sondern später vollständig auf GUI-Werte anwenden
- Möglichkeit zum Speichern neuer Presets aus dem GUI vorbereiten
- Datenbankeinträge langfristig sauberer gegen doppelte Presets absichern