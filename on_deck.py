def has_higher_priority(track1, track2):
    """
    Helps the max heap priority queue find if track1 has higher priority than track2 based on their play counts.
    Returns True if track1 has higher priority, False otherwise.
    If both tracks have the same play count, the function will compare the tracks IDs as a tiebreaker,
    returning True if track1's ID is less than track2's ID, False otherwise.
    """
    if track1.play_count > track2.play_count:
        return True

    return track1.play_count == track2.play_count and track1.track_id < track2.track_id
