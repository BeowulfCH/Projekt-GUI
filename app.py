from models.media_file import MediaFile
from models.preset import Preset
from services.timer_service import TimerService


def main() -> None:
    audio = MediaFile(
        name="Village Festival",
        path="assets/audio/village_festival.mp3",
        media_type="audio",
        category="village"
    )

    battlemap = MediaFile(
        name="Orc Camp",
        path="assets/maps/camp_orc.jpg",
        media_type="map",
        category="camp"
    )

    preset = Preset(
        name="Orc Camp Encounter",
        audio=audio,
        battlemap=battlemap,
        light_color="red",
        brightness=70,
        timer_seconds=30
    )

    timer = TimerService()
    timer.set_duration(preset.timer_seconds)
    timer.start()

    print("Preset:", preset.name)
    print("Audio vorhanden:", preset.has_audio())
    print("Battlemap vorhanden:", preset.has_battlemap())
    print("Timer aktiv:", preset.has_timer())
    print("Startzeit:", timer.get_time_string())

    for _ in range(5):
        timer.tick()

    print("Nach 5 Sekunden:", timer.get_time_string())


if __name__ == "__main__":
    main()
    