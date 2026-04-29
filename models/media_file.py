from dataclasses import dataclass   #damit nicht immer die ganzen Funktionen geschrieben werden muss, sondern nur die Attribute, welche gebraucht werden
from pathlib import Path            #damit nicht immer der kompletten Pfad angeben werden muss, sondern nur den Dateinamen


@dataclass
class MediaFile:                    #erstellt eine Klasse, die die Attribute name, path, media_type und category hat, und automatisch Funktionen wie __init__, __repr__, __eq__ usw. generiert

    name: str
    path: str
    media_type: str
    category: str

    def file_name(self) -> str:
        return Path(self.path).name

    def exists(self) -> bool:
        return Path(self.path).exists()

    def display_name(self) -> str:
        stem = Path(self.path).stem
        return stem.replace("_", " ").title()