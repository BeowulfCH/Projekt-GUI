from pathlib import Path
import tkinter as tk

from PIL import Image, ImageTk


class BattlemapService:
    """Verwaltet die Anzeige von Battlemaps auf dem Laptop."""

    def __init__(self) -> None:
        self.window = None
        self.image_label = None
        self.current_image = None
        self.original_image = None

    def show_image(self, image_path: str) -> bool:
        """Öffnet oder aktualisiert ein Fenster zur Bildanzeige."""
        try:
            full_path = Path(image_path).resolve()

            if not full_path.exists():
                return False

            image = Image.open(full_path)

            # Hochformatbilder für die Anzeige automatisch drehen
            if image.height > image.width:
                image = image.rotate(90, expand=True)

            self.original_image = image

            if self.window is None or not self.window.winfo_exists():
                self.window = tk.Toplevel()
                self.window.title("Battlemap")
                self.window.geometry("1000x700")

                self.image_label = tk.Label(self.window)
                self.image_label.pack(fill="both", expand=True)

                self.window.bind("<Configure>", self._resize_image)

            self._update_display_image()

            return True
        except Exception:
            return False

    def _resize_image(self, event=None) -> None:
        """Wird bei Größenänderung des Fensters aufgerufen."""
        self._update_display_image()

    def _update_display_image(self) -> None:
        """Skaliert das Originalbild passend zur aktuellen Fenstergröße."""
        if self.window is None or self.original_image is None or self.image_label is None:
            return

        window_width = self.window.winfo_width()
        window_height = self.window.winfo_height()

        # Schutz gegen zu kleine Initialwerte beim Erstellen
        if window_width < 50 or window_height < 50:
            return

        image = self.original_image.copy()
        image.thumbnail((window_width, window_height))

        self.current_image = ImageTk.PhotoImage(image)
        self.image_label.config(image=self.current_image)

    def close_image(self) -> None:
        """Schließt das Bildfenster."""
        if self.window is not None and self.window.winfo_exists():
            self.window.destroy()
            self.window = None
            self.image_label = None
            self.current_image = None
            self.original_image = None

