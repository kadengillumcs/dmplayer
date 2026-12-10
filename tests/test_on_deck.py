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


def test_percolate_multiple_times():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=18)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=8)
    pardon_me = Track("Incubus", "Pardon Me", 221, track_id=8, play_count=10)

    deck = OnDeck()

    deck.add_to_deck(cobra)
    deck.add_to_deck(selfless)
    deck.add_to_deck(pardon_me)

    assert deck.heap[0] is cobra
    assert deck.heap[1] is selfless
    assert deck.heap[2] is pardon_me

    jackie_down_the_line = Track("Fontaines DC", "Jackie Down The Line", 240, track_id=10, play_count=20)

    deck.add_to_deck(jackie_down_the_line)

    assert deck.heap[0] is jackie_down_the_line
    assert deck.heap[1] is cobra
    assert deck.heap[2] is pardon_me
    assert deck.heap[3] is selfless


def test_play_empty_deck():
    deck = OnDeck()

    playing = deck.play_next()

    assert playing is None


def test_play_one_track_on_deck():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=18)

    deck = OnDeck()

    deck.add_to_deck(cobra)
    playing = deck.play_next()

    assert playing is cobra
    assert deck.is_empty() is True


def test_play_next_multiple_tracks():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=18)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=8)
    pardon_me = Track("Incubus", "Pardon Me", 221, track_id=8, play_count=10)
    jackie_down_the_line = Track("Fontaines DC", "Jackie Down The Line", 240, track_id=10, play_count=20)
    
    deck = OnDeck()

    deck.add_to_deck(cobra)
    deck.add_to_deck(selfless)
    deck.add_to_deck(pardon_me)
    deck.add_to_deck(jackie_down_the_line)

    playing = deck.play_next()

    assert playing is jackie_down_the_line
    assert deck.heap[0] is cobra
    assert len(deck.heap) == 3


def test_duplicate_tracks():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=18)
    selfless = Track("The Strokes", "Selfless", 218, track_id=3, play_count=8)

    deck = OnDeck()

    deck.add_to_deck(selfless)
    deck.add_to_deck(cobra)
    deck.add_to_deck(selfless)

    first_played = deck.play_next()
    sec_played = deck.play_next()
    third_played = deck.play_next()

    assert first_played is cobra
    assert sec_played is selfless
    assert third_played is selfless


def test_play_count_increments():
    cobra = Track("Geese", "Cobra", 181, track_id=9, play_count=18)

    deck = OnDeck()
    
    deck.add_to_deck(cobra)

    playing = deck.play_next()

    assert playing is cobra
    assert cobra.play_count == 19
