from on_deck import OnDeck, has_higher_priority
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


def test_empty_deck():
    empty_deck = OnDeck()

    assert empty_deck.is_empty() is True


def test_populated_deck():
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=5)
    deck = OnDeck()
    
    deck.add_to_deck(selfless)

    assert deck.is_empty() is False


def test_add_high_priority_to_deck():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=8)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=5)

    deck = OnDeck()

    deck.add_to_deck(selfless)
    deck.add_to_deck(cobra)

    assert deck.heap[0] is cobra


def test_add_low_priority_to_deck():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=8)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=5)

    deck = OnDeck()

    deck.add_to_deck(cobra)
    deck.add_to_deck(selfless)

    assert deck.heap[1] is selfless


def test_add_high_priority_tie_to_deck():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=8)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=8)

    deck = OnDeck()

    deck.add_to_deck(cobra)
    deck.add_to_deck(selfless)

    assert deck.heap[0] is selfless
