from guizero import App, Box, Text, PushButton, TextBox, Combo, Slider

from models.preset import Preset
from repositories.database import Database
from repositories.media_repository import MediaRepository
from repositories.preset_repository import PresetRepository
from services.audio_service import AudioService
from services.battlemap_service import BattlemapService
from services.timer_service import TimerService


class MainWindow:
    """Hauptoberfläche des DnD Control Panels."""

    def __init__(self) -> None:                 # erstellt die GUI und initialisiert alle Services und Repositories
        self.timer_service = TimerService()
        self.timer_service.set_duration(10)

        self.database = Database()
        self.database.create_tables()

        self.media_repository = MediaRepository(self.database)
        self.media_repository.import_media_from_folders()

        self.preset_repository = PresetRepository(self.database)
        self.audio_service = AudioService()
        self.battlemap_service = BattlemapService()

        self.current_audio_name = None
        self.current_background_name = None
        self.audio_is_playing = False
        self.current_volume = 50

        self.app = App(
            title="DnD Control Panel",
            width=900,
            height=560,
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
            width=400,
            height=180,
            layout="grid"
        )

        Text(self.music_box, text="Musik", size=18, grid=[0, 0, 3, 1])

        audio_names = self.load_audio_names()

        self.audio_dropdown = Combo(
            self.music_box,
            options=audio_names,
            selected="-- Audio wählen --",
            width=22,
            grid=[0, 1]
        )

        self.show_audio_button = PushButton(
            self.music_box,
            text="Anzeigen",
            command=self.show_selected_audio,
            grid=[1, 1]
        )

        self.audio_info = Text(
            self.music_box,
            text="Noch kein Audio ausgewählt",
            size=11,
            grid=[0, 2, 3, 1]
        )

        self.play_button = PushButton(
            self.music_box,
            text="Play",
            command=self.play_selected_audio,
            grid=[0, 3]
        )

        self.stop_button = PushButton(
            self.music_box,
            text="Stop",
            command=self.stop_audio,
            grid=[1, 3]
        )

        self.reset_audio_button = PushButton(
            self.music_box,
            text="Reset",
            command=self.reset_audio_selection,
            grid=[2, 3]
        )

        Text(self.music_box, text="Lautstärke", size=11, grid=[0, 4])
        self.volume_slider = Slider(
            self.music_box,
            start=0,
            end=100,
            command=self.update_volume,
            grid=[1, 4]
        )
        self.volume_slider.value = self.current_volume

        self.volume_text = Text(
            self.music_box,
            text=f"{self.current_volume}%",
            size=11,
            grid=[2, 4]
        )

        # Background
        self.background_box = Box(
            self.main_box,
            grid=[1, 0],
            border=True,
            width=400,
            height=180,
            layout="grid"
        )

        Text(self.background_box, text="Background", size=18, grid=[0, 0, 2, 1])

        background_names = self.load_background_names()

        self.background_dropdown = Combo(
            self.background_box,
            options=background_names,
            selected="-- Background wählen --",
            width=22,
            grid=[0, 1]
        )

        self.show_background_button = PushButton(
            self.background_box,
            text="Anzeigen",
            command=self.show_selected_background,
            grid=[1, 1]
        )

        self.background_info = Text(
            self.background_box,
            text="Noch kein Background ausgewählt",
            size=11,
            grid=[0, 2, 2, 1]
        )

        # Timer
        self.timer_box = Box(
            self.main_box,
            grid=[0, 1],
            border=True,
            width=400,
            height=250,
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
            width=400,
            height=250,
            layout="grid"
        )

        Text(self.presets_box, text="Presets", size=18, grid=[0, 0, 3, 1])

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

        self.delete_preset_button = PushButton(
            self.presets_box,
            text="Löschen",
            command=self.delete_selected_preset,
            grid=[2, 1]
        )

        self.preset_name_input = TextBox(
            self.presets_box,
            text="Neues Preset",
            width=18,
            grid=[0, 2]
        )

        self.save_preset_button = PushButton(
            self.presets_box,
            text="Speichern",
            command=self.save_current_preset,
            grid=[1, 2]
        )

        self.preset_info = Text(
            self.presets_box,
            text="Noch kein Preset ausgewählt",
            size=11,
            grid=[0, 3, 3, 1]
        )

        self.audio_service.set_volume(self.current_volume)
        self.battlemap_service.show_placeholder()
        self.app.repeat(1000, self.update_timer)

    def load_audio_names(self) -> list[str]:
        """Lädt alle Audionamen aus der Datenbank für das Dropdown."""
        media_files = self.media_repository.get_all_media_files()
        audio_names = ["-- Audio wählen --"]

        for media_file in media_files:
            if media_file.media_type == "audio":
                audio_names.append(media_file.name)

        return audio_names

    def get_audio_by_name(self, audio_name: str):
        """Sucht eine Audiodatei anhand ihres Namens."""
        media_files = self.media_repository.get_all_media_files()

        for media_file in media_files:
            if media_file.media_type == "audio" and media_file.name == audio_name:
                return media_file

        return None

    def show_selected_audio(self) -> None:
        """Zeigt das aktuell ausgewählte Audio im GUI an."""
        selected_name = self.audio_dropdown.value

        if selected_name == "-- Audio wählen --":
            self.current_audio_name = None
            self.audio_info.value = "Noch kein Audio ausgewählt"
            return

        self.current_audio_name = selected_name
        self.audio_info.value = f"Ausgewählt: {selected_name}"

    def play_selected_audio(self) -> None:
        """Startet die Wiedergabe des ausgewählten Audio-Titels."""
        selected_name = self.audio_dropdown.value

        if selected_name == "-- Audio wählen --":
            self.audio_info.value = "Bitte zuerst ein Audio auswählen"
            return

        audio_file = self.get_audio_by_name(selected_name)

        if audio_file is None:
            self.audio_info.value = "Audiodatei nicht gefunden"
            return

        loaded = self.audio_service.load(audio_file.path)
        if not loaded:
            self.audio_info.value = "Audio konnte nicht geladen werden"
            return

        self.audio_service.set_volume(self.current_volume)
        played = self.audio_service.play()

        if played:
            self.current_audio_name = selected_name
            self.audio_is_playing = True
            self.audio_info.value = f"Spielt: {selected_name} | Lautstärke: {self.current_volume}%"
        else:
            self.audio_info.value = "Audio konnte nicht abgespielt werden"

    def stop_audio(self) -> None:
        """Stoppt die Audio-Wiedergabe."""
        if self.current_audio_name is None:
            self.audio_info.value = "Kein Audio aktiv"
            return

        self.audio_service.stop()
        self.audio_is_playing = False
        self.audio_info.value = f"Gestoppt: {self.current_audio_name}"

    def reset_audio_selection(self) -> None:
        """Setzt die Audio-Auswahl zurück."""
        self.audio_service.stop()
        self.audio_dropdown.value = "-- Audio wählen --"
        self.current_audio_name = None
        self.audio_is_playing = False
        self.audio_info.value = "Noch kein Audio ausgewählt"

    def update_volume(self, value) -> None:
        """Aktualisiert die Lautstärkeanzeige."""
        self.current_volume = int(value)
        self.volume_text.value = f"{self.current_volume}%"
        self.audio_service.set_volume(self.current_volume)

        if self.audio_is_playing and self.current_audio_name is not None:
            self.audio_info.value = f"Spielt: {self.current_audio_name} | Lautstärke: {self.current_volume}%"

    def load_background_names(self) -> list[str]:
        """Lädt alle Background-Namen aus der Datenbank für das Dropdown."""
        media_files = self.media_repository.get_all_media_files()
        background_names = ["-- Background wählen --"]

        for media_file in media_files:
            if media_file.media_type == "map":
                background_names.append(media_file.name)

        return background_names

    def get_background_by_name(self, background_name: str):
        """Sucht eine Background-Datei anhand ihres Namens."""
        media_files = self.media_repository.get_all_media_files()

        for media_file in media_files:
            if media_file.media_type == "map" and media_file.name == background_name:
                return media_file

        return None

    def show_selected_background(self) -> None:
        """Zeigt den aktuell ausgewählten Background im GUI und als Bildfenster an."""
        selected_name = self.background_dropdown.value

        if selected_name == "-- Background wählen --":
            self.current_background_name = None
            self.background_info.value = "Noch kein Background ausgewählt"
            self.battlemap_service.close_image()
            return

        background_file = self.get_background_by_name(selected_name)

        if background_file is None:
            self.background_info.value = "Background-Datei nicht gefunden"
            return

        self.current_background_name = selected_name

        shown = self.battlemap_service.show_image(background_file.path)

        if shown:
            self.background_info.value = f"Ausgewählt: {selected_name}"
        else:
            self.background_info.value = "Bild konnte nicht angezeigt werden"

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

    def preset_name_exists(self, preset_name: str) -> bool:
        """Prüft, ob ein Presetname bereits existiert."""
        presets = self.preset_repository.get_all_presets()

        for preset in presets:
            if preset.name == preset_name:
                return True

        return False

    def get_preset_by_name(self, preset_name: str):
        """Sucht ein Preset anhand seines Namens in der Datenbank."""
        presets = self.preset_repository.get_all_presets()

        for preset in presets:
            if preset.name == preset_name:
                return preset

        return None

    def show_selected_preset(self) -> None:
        """Lädt ein Preset, setzt den Timer, startet Audio und öffnet die Battlemap."""
        selected_name = self.preset_dropdown.value

        if selected_name == "-- Preset wählen --":
            self.preset_info.value = "Noch kein Preset ausgewählt"
            return

        preset = self.get_preset_by_name(selected_name)

        if preset is None:
            self.preset_info.value = "Preset nicht gefunden"
            return

        # Timerwert übernehmen, aber nicht automatisch starten
        if preset.timer_seconds > 0:
            self.timer_service.set_duration(preset.timer_seconds)
            self.timer_text.value = self.timer_service.get_time_string()
            self.timer_input.value = str(preset.timer_seconds)
            timer_info = f"Timer gesetzt: {preset.timer_seconds}s"
        else:
            timer_info = "Kein Timer gesetzt"

        # Audio im GUI setzen und direkt starten
        if preset.audio:
            self.audio_dropdown.value = preset.audio.name
            self.current_audio_name = preset.audio.name
            self.audio_info.value = f"Ausgewählt: {preset.audio.name}"

            loaded = self.audio_service.load(preset.audio.path)
            if loaded:
                self.audio_service.set_volume(self.current_volume)
                played = self.audio_service.play()

                if played:
                    self.audio_is_playing = True
                    self.audio_info.value = f"Spielt: {preset.audio.name} | Lautstärke: {self.current_volume}%"
                else:
                    self.audio_info.value = f"Audio gewählt, aber nicht gestartet: {preset.audio.name}"

        # Background im GUI setzen und direkt anzeigen
        if preset.battlemap:
            self.background_dropdown.value = preset.battlemap.name
            self.current_background_name = preset.battlemap.name

            shown = self.battlemap_service.show_image(preset.battlemap.path)
            if shown:
                self.background_info.value = f"Ausgewählt: {preset.battlemap.name}"
            else:
                self.background_info.value = f"Bild konnte nicht angezeigt werden: {preset.battlemap.name}"

        self.preset_info.value = f"{preset.name} geladen | {timer_info}"

    def save_current_preset(self) -> None:
        """Speichert die aktuelle GUI-Konfiguration als Preset."""
        preset_name = self.preset_name_input.value.strip()

        if not preset_name:
            self.preset_info.value = "Bitte einen Presetnamen eingeben"
            return

        if preset_name == "Neues Preset":
            self.preset_info.value = "Bitte einen eigenen Presetnamen eingeben"
            return

        if self.preset_name_exists(preset_name):
            self.preset_info.value = f"Presetname existiert bereits: {preset_name}"
            return

        selected_audio_name = self.audio_dropdown.value
        selected_background_name = self.background_dropdown.value

        audio = None
        battlemap = None

        if selected_audio_name != "-- Audio wählen --":
            audio = self.get_audio_by_name(selected_audio_name)

        if selected_background_name != "-- Background wählen --":
            battlemap = self.get_background_by_name(selected_background_name)

        preset = Preset(
            name=preset_name,
            audio=audio,
            battlemap=battlemap,
            light_color="white",
            brightness=100,
            timer_seconds=self.timer_service.state.total_seconds
        )

        self.preset_repository.add_preset(preset)

        new_preset_names = self.load_preset_names()
        self.preset_dropdown.clear()

        for name in new_preset_names:
            self.preset_dropdown.append(name)

        self.preset_dropdown.value = preset_name
        self.preset_name_input.value = "Neues Preset"
        self.preset_info.value = f"Preset gespeichert: {preset_name}"

    def delete_selected_preset(self) -> None:
        """Löscht das aktuell ausgewählte Preset."""
        selected_name = self.preset_dropdown.value

        if selected_name == "-- Preset wählen --":
            self.preset_info.value = "Bitte zuerst ein Preset auswählen"
            return

        self.preset_repository.delete_preset_by_name(selected_name)

        new_preset_names = self.load_preset_names()
        self.preset_dropdown.clear()

        for name in new_preset_names:
            self.preset_dropdown.append(name)

        self.preset_dropdown.value = "-- Preset wählen --"
        self.preset_name_input.value = "Neues Preset"
        self.preset_info.value = f"Preset gelöscht: {selected_name}"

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
