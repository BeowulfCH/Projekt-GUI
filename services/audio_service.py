import pygame


class AudioService:
    """Verwaltet die Audio-Wiedergabe für das DnD Control Panel."""

    def __init__(self) -> None:
        self.initialized = False
        self.current_file = None
        self.current_volume = 0.5

        self._initialize_mixer()

    def _initialize_mixer(self) -> None:
        """Initialisiert den pygame-Mixer für Audio."""
        try:
            pygame.mixer.init()
            pygame.mixer.music.set_volume(self.current_volume)
            self.initialized = True
        except Exception:
            self.initialized = False

    def load(self, file_path: str) -> bool:
        """Lädt eine Audiodatei. Gibt True bei Erfolg zurück."""
        if not self.initialized:
            return False

        try:
            pygame.mixer.music.load(file_path)
            self.current_file = file_path
            return True
        except Exception:
            return False

    def play(self) -> bool:
        """Startet die Wiedergabe der geladenen Audiodatei."""
        if not self.initialized or self.current_file is None:
            return False

        try:
            pygame.mixer.music.play(-1)  # -1 für Endlosschleife
            return True
        except Exception:
            return False

    def stop(self) -> None:
        """Stoppt die Wiedergabe."""
        if self.initialized:
            pygame.mixer.music.stop()

    def set_volume(self, volume_percent: int) -> None:
        """Setzt die Lautstärke in Prozent (0 bis 100)."""
        volume_percent = max(0, min(100, volume_percent))
        self.current_volume = volume_percent / 100

        if self.initialized:
            pygame.mixer.music.set_volume(self.current_volume)

    def is_playing(self) -> bool:
        """Prüft, ob aktuell Audio abgespielt wird."""
        if not self.initialized:
            return False

        return pygame.mixer.music.get_busy()

