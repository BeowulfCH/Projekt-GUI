from services.timer_service import TimerService


def test_timer_counts_down_correctly():
    """Prüft, ob der Timer nach 5 Ticks korrekt herunterzählt."""

    timer = TimerService()
    timer.set_duration(30)
    timer.start()

    for _ in range(5):
        timer.tick()

    assert timer.state.remaining_seconds == 25
    assert timer.get_time_string() == "00:00:25"