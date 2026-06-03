from models.preset import Preset
from models.media_file import MediaFile
from repositories.database import Database


class PresetRepository:
    """Verwaltet das Speichern und Laden von Presets in der Datenbank."""

    def __init__(self, database: Database) -> None:
        self.database = database

    def add_preset(self, preset: Preset) -> None:
        """Speichert ein Preset in der Datenbank."""

        audio_id = self._get_media_id_by_path(preset.audio.path) if preset.audio else None
        battlemap_id = self._get_media_id_by_path(preset.battlemap.path) if preset.battlemap else None

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                INSERT INTO presets (
                    name, audio_id, battlemap_id, light_color, brightness, timer_seconds
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    preset.name,
                    audio_id,
                    battlemap_id,
                    preset.light_color,
                    preset.brightness,
                    preset.timer_seconds
                )
            )
            connection.commit()

    def get_all_presets(self) -> list[Preset]:
        """Lädt alle Presets aus der Datenbank."""

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                SELECT
                    p.name,
                    p.light_color,
                    p.brightness,
                    p.timer_seconds,
                    a.name, a.path, a.media_type, a.category,
                    b.name, b.path, b.media_type, b.category
                FROM presets p
                LEFT JOIN media_files a ON p.audio_id = a.id
                LEFT JOIN media_files b ON p.battlemap_id = b.id
                """
            )
            rows = cursor.fetchall()

        presets = []

        for row in rows:
            audio = None
            battlemap = None

            if row[4] is not None:
                audio = MediaFile(
                    name=row[4],
                    path=row[5],
                    media_type=row[6],
                    category=row[7]
                )

            if row[8] is not None:
                battlemap = MediaFile(
                    name=row[8],
                    path=row[9],
                    media_type=row[10],
                    category=row[11]
                )

            preset = Preset(
                name=row[0],
                audio=audio,
                battlemap=battlemap,
                light_color=row[1],
                brightness=row[2],
                timer_seconds=row[3]
            )

            presets.append(preset)

        return presets

    def _get_media_id_by_path(self, path: str) -> int | None:
        """Sucht die ID einer Mediendatei anhand ihres Pfads."""
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                SELECT id
                FROM media_files
                WHERE path = ?
                """,
                (path,)
            )
            row = cursor.fetchone()

        return row[0] if row else None

    def delete_preset_by_name(self, preset_name: str) -> None:
        """Löscht ein Preset anhand seines Namens aus der Datenbank."""
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                DELETE FROM presets
                WHERE name = ?
                """,
                (preset_name,)
            )
            connection.commit()

