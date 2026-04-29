# DnD Control Panel

## Projektidee

Das Projekt "DnD Control Panel" ist eine Pythonbasierte Steuerzentrale für DnD-Sessions.  
Die Anwendung soll verschiedene Komponenten eines Spielablauf mit ambiente unterstützen.

Geplant sind folgende Hauptfunktionen:
- Steuerung von Musik / Audio
- Timer-Funktion mit separater Anzeige
- Battlemap-Ausgabe auf einem zweiten Bildschirm
- LED-Ambiente-Beleuchtung
- Verwaltung von Presets / Szenen

Die Anwendung wird auf einem Raspberry Pi ausgeführt.  
Die grafische Oberfläche läuft auf einem Touchdisplay.  
Die Battlemap wird über einen zweiten HDMI-Ausgang dargestellt.  
Ein kleines OLED-Display zeigt den Timer separat an.

---

## Ziel des Projekts

Ziel ist die Entwicklung eines sauberen Python-Projekts mit objektorientierter Struktur.  
Im Fokus stehen dabei:
- saubere OOP-Struktur
- klare Trennung von Zuständigkeiten
- gute Erweiterbarkeit
- praktische Nutzbarkeit im realen Einsatz

Die Umsetzung orientiert sich an den Prinzipien:
- **KISS**
- **DRY**
- **SOLID**

---

## Minimalziel

Das Minimalziel des Projekts umfasst:

- eine funktionierende grafische Benutzeroberfläche
- einen Timer mit Start / Pause / Reset
- Presets zur Kombination von Medien und Lichteinstellungen
- Verwaltung von Battlemap-Dateien
- Verwaltung von Audio-Dateien
- Speicherung von Daten in einer SQLite-Datenbank
- saubere Projektstruktur in Python

---

## Erweiterte Ziele

Mögliche Erweiterungen:
- OLED-Timeranzeige
- LED-Steuerung über RGB / RGBW-Strip
- Audio-Ausgabe über DAC + Verstärker + Lautsprecher
- Touch-optimierte Benutzeroberfläche
- spätere Hardware-Erweiterungen

---

## Projektstruktur

dnd-control-panel/
├─ app.py
├─ requirements.txt
├─ README.md
├─ .gitignore
├─ assets/
│  ├─ audio/
│  ├─ maps/
│  ├─ images/
│  └─ icons/
├─ data/
│  └─ app.db
├─ models/
│  ├─ __init__.py
│  ├─ preset.py
│  ├─ media_file.py
│  └─ timer_state.py
├─ services/
│  ├─ __init__.py
│  ├─ timer_service.py
│  ├─ audio_service.py
│  ├─ battlemap_service.py
│  ├─ light_service.py
│  └─ preset_service.py
├─ repositories/
│  ├─ __init__.py
│  ├─ preset_repository.py
│  ├─ media_repository.py
│  └─ database.py
├─ gui/
│  ├─ __init__.py
│  ├─ main_window.py
│  └─ widgets/
│     └─ __init__.py
├─ hardware/
│  ├─ __init__.py
│  ├─ oled_display.py
│  ├─ led_strip.py
│  └─ audio_output.py
└─ tests/
   ├─ __init__.py
   └─ test_timer_service.py

