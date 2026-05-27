from pathlib import Path

from models.media_file import MediaFile
from repositories.database import Database


class MediaRepository:
    """Verwaltet das Speichern und Laden von Mediendateien in der Datenbank."""

    def __init__(self, database: Database) -> None:
        self.database = database

    def add_media_file(self, media_file: MediaFile) -> None:
        """Speichert eine Mediendatei in der Datenbank."""
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                INSERT OR IGNORE INTO media_files (name, path, media_type, category)
                VALUES (?, ?, ?, ?)
                """,
                (
                    media_file.name,
                    media_file.path,
                    media_file.media_type,
                    media_file.category
                )
            )
            connection.commit()

    def get_all_media_files(self) -> list[MediaFile]:
        """Lädt alle Mediendateien aus der Datenbank."""
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                SELECT name, path, media_type, category
                FROM media_files
                """
            )
            rows = cursor.fetchall()

        return [
            MediaFile(
                name=row[0],
                path=row[1],
                media_type=row[2],
                category=row[3]
            )
            for row in rows
        ]

    def import_media_from_folders(
        self,
        audio_folder: str = "assets/audio",
        maps_folder: str = "assets/maps"
    ) -> None:
        """Liest Mediendateien aus den Ordnern ein und speichert sie in der Datenbank."""

        project_root = Path(__file__).resolve().parent.parent
        audio_path = project_root / audio_folder
        maps_path = project_root / maps_folder

        audio_extensions = {".mp3", ".wav", ".ogg"}
        map_extensions = {".jpg", ".jpeg", ".png"}

        if audio_path.exists():
            for file_path in audio_path.iterdir():
                if file_path.is_file() and file_path.suffix.lower() in audio_extensions:
                    media_file = MediaFile(
                        name=file_path.stem.replace("_", " ").title(),
                        path=str(file_path.relative_to(project_root)).replace("\\", "/"),
                        media_type="audio",
                        category=file_path.stem.split("_")[0]
                    )
                    self.add_media_file(media_file)

        if maps_path.exists():
            for file_path in maps_path.iterdir():
                if file_path.is_file() and file_path.suffix.lower() in map_extensions:
                    media_file = MediaFile(
                        name=file_path.stem.replace("_", " ").title(),
                        path=str(file_path.relative_to(project_root)).replace("\\", "/"),
                        media_type="map",
                        category=file_path.stem.split("_")[0]
                    )
                    self.add_media_file(media_file)
                    