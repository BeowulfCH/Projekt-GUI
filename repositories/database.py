import sqlite3
from pathlib import Path


class Database:
    """Verwaltet die Verbindung zur SQLite-Datenbank."""

    def __init__(self, db_path: str = "data/app.db") -> None:
        self.db_path = db_path
        self._ensure_data_folder_exists()

    def _ensure_data_folder_exists(self) -> None:
        """Stellt sicher, dass der Datenordner existiert."""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

    def connect(self) -> sqlite3.Connection:
        """Erstellt und gibt eine Verbindung zur SQLite-Datenbank zurück."""
        return sqlite3.connect(self.db_path)

    def create_tables(self) -> None:
        """Erstellt die benötigten Tabellen, falls sie noch nicht existieren."""
        with self.connect() as connection:
            cursor = connection.cursor()
            #nachfolgend handelt es sich nicht um einen Komentar, sondern um einen SQL-Befehl, der die Tabelle "presets" erstellt, falls sie noch nicht existiert. Die Tabelle enthält Spalten für die ID, den Namen, die zugehörigen Audio- und Battlemap-Dateien, die Lichtfarbe, die Helligkeit und die Timer-Dauer in Sekunden. Es gibt auch Fremdschlüsselbeziehungen zu den Medien-Dateien.
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS media_files (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    path TEXT NOT NULL UNIQUE,
                    media_type TEXT NOT NULL,
                    category TEXT NOT NULL
                )
            """)

            cursor.execute("""                                                 
                CREATE TABLE IF NOT EXISTS presets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    audio_id INTEGER,
                    battlemap_id INTEGER,
                    light_color TEXT NOT NULL,
                    brightness INTEGER NOT NULL,
                    timer_seconds INTEGER NOT NULL,
                    FOREIGN KEY (audio_id) REFERENCES media_files(id),
                    FOREIGN KEY (battlemap_id) REFERENCES media_files(id)
                )
            """)

            connection.commit()