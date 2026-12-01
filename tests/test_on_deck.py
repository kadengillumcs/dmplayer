from on_deck import has_higher_priority
from track import Track


def test_higher_play_count_wins():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=8)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=5)

    assert has_higher_priority(cobra, selfless) is True


def test_lower_play_count_loses():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=8)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=5)

    assert has_higher_priority(selfless, cobra) is False


def test_higher_id_loses():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=8)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=8)

    assert has_higher_priority(cobra, selfless) is False


def test_lower_id_wins():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=8)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=8)

    assert has_higher_priority(selfless, cobra) is True
