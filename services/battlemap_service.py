from pathlib import Path
import tkinter as tk

from PIL import Image, ImageDraw, ImageFont, ImageTk


class BattlemapService:
    """Verwaltet die Anzeige von Battlemaps auf dem Laptop."""

    def __init__(self) -> None:
        self.window = None
        self.image_label = None
        self.current_image = None
        self.original_image = None
        self.placeholder_mode = False

    def show_placeholder(self) -> bool:
        """Öffnet ein leeres Battlemap-Fenster mit großem Platzhalterbild."""
        try:
            self.placeholder_mode = True
            self.original_image = None

            if self.window is None or not self.window.winfo_exists():
                self.window = tk.Toplevel()
                self.window.title("Battlemap")
                self.window.geometry("1000x700")

                self.image_label = tk.Label(self.window, bg="black")
                self.image_label.pack(fill="both", expand=True)

                self.window.bind("<Configure>", self._resize_image)

            self._update_display_image()
            return True
        except Exception:
            return False

    def show_image(self, image_path: str) -> bool:
        """Öffnet oder aktualisiert ein Fenster zur Bildanzeige."""
        try:
            full_path = Path(image_path).resolve()

            if not full_path.exists():
                return False

            image = Image.open(full_path)

            # Hochformatbilder automatisch ins Querformat drehen
            if image.height > image.width:
                image = image.rotate(90, expand=True)

            self.placeholder_mode = False
            self.original_image = image

            if self.window is None or not self.window.winfo_exists():
                self.window = tk.Toplevel()
                self.window.title("Battlemap")
                self.window.geometry("1000x700")

                self.image_label = tk.Label(self.window, bg="black")
                self.image_label.pack(fill="both", expand=True)

                self.window.bind("<Configure>", self._resize_image)

            self._update_display_image()
            return True
        except Exception:
            return False

    def _resize_image(self, event=None) -> None:
        """Wird bei Größenänderung des Fensters aufgerufen."""
        self._update_display_image()

    def _create_placeholder_image(self, width: int, height: int) -> Image.Image:
        """Erstellt ein großes zentriertes Platzhalterbild im Fantasy-Stil."""
        image = Image.new("RGB", (width, height), color=(20, 20, 20))
        draw = ImageDraw.Draw(image)

        big_letter = "B"
        rest_text = "attlemap bereit"

        big_font_size = max(120, min(width // 5, height // 2))
        rest_font_size = max(40, min(width // 12, height // 8))

        font_path = Path("assets/fonts/UnifrakturCook-Bold.ttf")

        try:
            # Beide Texte im gleichen Stil
            big_font = ImageFont.truetype(str(font_path), big_font_size)
            rest_font = ImageFont.truetype(str(font_path), rest_font_size)
        except Exception:
            big_font = ImageFont.load_default()
            rest_font = ImageFont.load_default()

        big_bbox = draw.textbbox((0, 0), big_letter, font=big_font)
        rest_bbox = draw.textbbox((0, 0), rest_text, font=rest_font)

        big_width = big_bbox[2] - big_bbox[0]
        big_height = big_bbox[3] - big_bbox[1]

        rest_width = rest_bbox[2] - rest_bbox[0]
        rest_height = rest_bbox[3] - rest_bbox[1]

        spacing = 20
        total_width = big_width + spacing + rest_width
        total_height = max(big_height, rest_height)

        start_x = (width - total_width) // 2
        start_y = (height - total_height) // 2

        # Großes B
        draw.text(
            (start_x, start_y),
            big_letter,
            fill=(230, 220, 180),
            font=big_font
        )

        # Resttext unten am B ausgerichtet
        rest_x = start_x + big_width + spacing
        rest_y = start_y + big_height - rest_height - 8

        draw.text(
            (rest_x, rest_y),
            rest_text,
            fill=(220, 220, 220),
            font=rest_font
        )

        return image

    def _update_display_image(self) -> None:
        """Skaliert das Originalbild passend zur aktuellen Fenstergröße."""
        if self.window is None or self.image_label is None:
            return

        window_width = self.window.winfo_width()
        window_height = self.window.winfo_height()

        if window_width < 50 or window_height < 50:
            return

        if self.placeholder_mode:
            image = self._create_placeholder_image(window_width, window_height)
        else:
            if self.original_image is None:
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
            self.placeholder_mode = False

