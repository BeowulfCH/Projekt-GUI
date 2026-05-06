from models.timer_state import TimerState


class TimerService:
    """Enthält die Logik für Start, Pause, Reset und Countdown."""

    def __init__(self) -> None:
        self.state = TimerState()

    def set_duration(self, seconds: int) -> None:
        """Setzt die Dauer des Timers."""
        self.state.total_seconds = max(0, seconds)
        self.state.remaining_seconds = max(0, seconds)
        self.state.running = False

    def start(self) -> None:
        """Startet den Timer."""
        if self.state.remaining_seconds > 0:
            self.state.running = True

    def pause(self) -> None:
        """Pausiert den Timer."""
        self.state.running = False

    def reset(self) -> None:
        """Setzt den Timer auf die ursprüngliche Dauer zurück."""
        self.state.remaining_seconds = self.state.total_seconds
        self.state.running = False

    def tick(self) -> None:
        """Zählt den Timer um eine Sekunde herunter."""
        if self.state.running and self.state.remaining_seconds > 0:
            self.state.remaining_seconds -= 1

        if self.state.remaining_seconds <= 0:
            self.state.remaining_seconds = 0
            self.state.running = False

    def get_time_string(self) -> str:
        """Gibt die aktuelle Restzeit zurück."""
        return self.state.formatted_time()