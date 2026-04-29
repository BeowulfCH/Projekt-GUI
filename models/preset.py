from dataclasses import dataclass
from typing import Optional             #für die Angabe, dass ein Attribut optional ist, also auch None sein kann

from models.media_file import MediaFile #damit die Klasse MediaFile importiert wird, die in der Klasse Preset als Attribut verwendet wird


@dataclass
class Preset:

    name: str
    audio: Optional[MediaFile] = None       # Optional, da es auch Presets ohne Audio geben kann
    battlemap: Optional[MediaFile] = None
    light_color: str = "white"
    brightness: int = 100
    timer_seconds: int = 0

    def has_audio(self) -> bool:
        return self.audio is not None

    def has_battlemap(self) -> bool:
        return self.battlemap is not None

    def has_timer(self) -> bool:
        return self.timer_seconds > 0
    
