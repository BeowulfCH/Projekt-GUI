# Arbeitstag 1

## Datum
29.04.2026

## Ziele des Tages
- Projektidee definieren    (Diesen teil wurde bereits vorgängig erledigt, jedoch bevor Dokumentation geführt wurde)
- Hardware grob planen      (Dito "Projektidee definieren")
- Projektstruktur erstellen
- README vorbereiten

## Erledigte Arbeiten
- Projektname "DnD Control Panel" festgelegt
- Grundidee und Minimalziel definiert
- Projektstruktur in VS Code erstellt
- README mit Projektbeschreibung ergänzt
- erste Audio- und Map-Dateien vorbereitet und umbenannt

## Entscheidungen
- Steuerung im MVP bleibt rein softwarebasiert
- keine externen Taster in der ersten Version
- Timer auf separatem OLED
- Audioausgabe über Audioadapter + Verstärker
- Battlemap über zweiten HDMI-Ausgang

## Bezug zu KISS, DRY, SOLID
### KISS
- Minimalziel bewusst klein gehalten
- Hardwareumfang reduziert
- Projekt zuerst ohne unnötige Eingabegeräte geplant

### DRY
- Medien als eigene Objekte geplant
- Wiederverwendbare Struktur für Presets vorgesehen

### SOLID
- klare Trennung in models, services, repositories, gui und hardware vorbereitet
- Verantwortlichkeiten früh getrennt

## Probleme / offene Punkte
- Auswahl geeigneter Audio-Komponenten war zunächst unklar
- LED-Lösung musste geklärt werden,aufgrund Leistung

## Nächste Schritte
- Datenmodelle implementieren
- Timerlogik bauen
- Konzept-Dokument ergänzen