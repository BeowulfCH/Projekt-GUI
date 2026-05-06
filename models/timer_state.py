from dataclasses import dataclass   # Einfache Klasse zur Speicherung des Timer-Zustands

@dataclass
class TimerState:  # Zustand des Timers

    total_seconds: int = 0
    remaining_seconds: int = 0
    running: bool = False

    def is_finished(self) -> bool:
        return self.remaining_seconds <= 0

    def formatted_time(self) -> str:
        """Gibt die verbleibende Zeit als HH:MM:SS zurück."""
        hours = self.remaining_seconds // 3600
        minutes = (self.remaining_seconds % 3600) // 60
        seconds = self.remaining_seconds % 60
        return f"{hours:02}:{minutes:02}:{seconds:02}"