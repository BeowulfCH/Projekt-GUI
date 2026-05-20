from guizero import App, Box, Text, PushButton, TextBox, Combo

from repositories.database import Database
from repositories.preset_repository import PresetRepository
from services.timer_service import TimerService


class MainWindow:
    """Hauptoberfläche des DnD Control Panels."""

    def __init__(self) -> None:
        self.timer_service = TimerService()
        self.timer_service.set_duration(10)

        self.database = Database()
        self.database.create_tables()
        self.preset_repository = PresetRepository(self.database)

        self.app = App(
            title="DnD Control Panel",
            width=800,
            height=480,
            layout="auto"
        )
        self.app.bg = "#f4f4f4"

        self.title_text = Text(
            self.app,
            text="DnD Control Panel",
            size=28
        )

        self.main_box = Box(self.app, layout="grid", width="fill", height="fill")

        # Musik
        self.music_box = Box(
            self.main_box,
            grid=[0, 0],
            border=True,
            width=360,
            height=140
        )
        Text(self.music_box, text="Musik", size=18)
        Text(self.music_box, text="Noch nicht implementiert", size=12)

        # Background
        self.background_box = Box(
            self.main_box,
            grid=[1, 0],
            border=True,
            width=360,
            height=140
        )
        Text(self.background_box, text="Background", size=18)
        Text(self.background_box, text="Noch nicht implementiert", size=12)

        # Timer
        self.timer_box = Box(
            self.main_box,
            grid=[0, 1],
            border=True,
            width=360,
            height=220,
            layout="grid"
        )

        Text(self.timer_box, text="Timer", size=18, grid=[0, 0, 3, 1])

        self.timer_text = Text(
            self.timer_box,
            text=self.timer_service.get_time_string(),
            size=28,
            font="Consolas",
            grid=[0, 1, 3, 1]
        )

        Text(self.timer_box, text="Sekunden eingeben:", size=11, grid=[0, 2, 3, 1])

        self.timer_input = TextBox(
            self.timer_box,
            text="10",
            width=8,
            grid=[0, 3]
        )

        self.set_button = PushButton(
            self.timer_box,
            text="Übernehmen",
            command=self.set_timer_from_input,
            grid=[1, 3]
        )

        self.start_button = PushButton(
            self.timer_box,
            text="Start",
            command=self.start_timer,
            grid=[0, 4]
        )

        self.pause_button = PushButton(
            self.timer_box,
            text="Pause",
            command=self.pause_timer,
            grid=[1, 4]
        )

        self.reset_button = PushButton(
            self.timer_box,
            text="Reset",
            command=self.reset_timer,
            grid=[2, 4]
        )

        # Presets
        self.presets_box = Box(
            self.main_box,
            grid=[1, 1],
            border=True,
            width=360,
            height=220,
            layout="grid"
        )

        Text(self.presets_box, text="Presets", size=18, grid=[0, 0, 2, 1])

        preset_names = self.load_preset_names()

        self.preset_dropdown = Combo(
            self.presets_box,
            options=preset_names,
            selected="-- Preset wählen --",
            width=22,
            grid=[0, 1]
        )

        self.show_preset_button = PushButton(
            self.presets_box,
            text="Anzeigen",
            command=self.show_selected_preset,
            grid=[1, 1]
        )

        self.preset_info = Text(
            self.presets_box,
            text="Noch kein Preset ausgewählt",
            size=11,
            grid=[0, 2, 2, 1]
        )

        self.app.repeat(1000, self.update_timer)

    def load_preset_names(self) -> list[str]:
        """Lädt alle Presetnamen aus der Datenbank für das Dropdown."""
        presets = self.preset_repository.get_all_presets()
        preset_names = ["-- Preset wählen --"]
        unique_names = []

        for preset in presets:
            if preset.name not in unique_names:
                unique_names.append(preset.name)

        preset_names.extend(unique_names)
        return preset_names

    def get_preset_by_name(self, preset_name: str):
        """Sucht ein Preset anhand seines Namens in der Datenbank."""
        presets = self.preset_repository.get_all_presets()

        for preset in presets:
            if preset.name == preset_name:
                return preset

        return None

    def show_selected_preset(self) -> None:
        """Zeigt das ausgewählte Preset an und übernimmt optional den Timer."""
        selected_name = self.preset_dropdown.value

        if selected_name == "-- Preset wählen --":
            self.preset_info.value = "Noch kein Preset ausgewählt"
            return

        preset = self.get_preset_by_name(selected_name)

        if preset is None:
            self.preset_info.value = "Preset nicht gefunden"
            return

        # Timer nur übernehmen, wenn im Preset einer gesetzt ist
        if preset.timer_seconds > 0:
            self.timer_service.set_duration(preset.timer_seconds)
            self.timer_text.value = self.timer_service.get_time_string()
            self.timer_input.value = str(preset.timer_seconds)
            timer_info = f"Timer: {preset.timer_seconds}s"
        else:
            timer_info = "Kein Timer"

        self.preset_info.value = f"{preset.name} | {timer_info}"

    def set_timer_from_input(self) -> None:
        """Übernimmt den Wert aus dem Eingabefeld als Timerdauer in Sekunden."""
        try:
            seconds = int(self.timer_input.value)
            if seconds < 0:
                seconds = 0
            self.timer_service.set_duration(seconds)
            self.timer_text.value = self.timer_service.get_time_string()
        except ValueError:
            self.timer_input.value = "10"

    def start_timer(self) -> None:
        """Startet den Timer."""
        self.timer_service.start()

    def pause_timer(self) -> None:
        """Pausiert den Timer."""
        self.timer_service.pause()

    def reset_timer(self) -> None:
        """Setzt den Timer zurück."""
        self.timer_service.reset()
        self.timer_text.value = self.timer_service.get_time_string()

    def update_timer(self) -> None:
        """Aktualisiert den Timer jede Sekunde."""
        if self.timer_service.state.running:
            self.timer_service.tick()
            self.timer_text.value = self.timer_service.get_time_string()

    def run(self) -> None:
        """Startet die GUI."""
        self.app.display()

        