class OnDeck:
    def __init__(self):
        self.heap = []

    def is_empty(self):
        """
        Returns true if the deck is empty.
        """
        return not self.heap

    def add_to_deck(self, track):
        """
        Appends selected track to deck.
        The track is then percolated up until its priority is lower than its parent.
        """
        self.heap.append(track)
        self.percolate_up()

    def percolate_up(self):
        """
        Swaps the recently added track with its parent until its less than its parent.
        """
        track_index = len(self.heap) - 1
        track_parent_index = (track_index - 1) // 2

        while (
            track_index != 0
            and has_higher_priority(
                self.heap[track_index], self.heap[track_parent_index]
            )
        ):
            self.heap[track_parent_index], self.heap[track_index] = (
                self.heap[track_index], self.heap[track_parent_index]
            )
            track_index = track_parent_index
            track_parent_index = (track_index - 1) // 2

    def percolate_down(self):
        """
        Swaps the root with its child with the highest
        priority until the heap order is valid.
        """
        cur_index = 0
        left_index = (2 * cur_index) + 1
        right_index = (2 * cur_index) + 2

        while left_index < len(self.heap):
            high_priority_index = left_index

            if (
                right_index < len(self.heap)
                and has_higher_priority(
                    self.heap[right_index], self.heap[high_priority_index]
                )
            ): # Check if right child exists in heap.
                high_priority_index = right_index

            if has_higher_priority(self.heap[cur_index], self.heap[high_priority_index]):
                break

            self.heap[cur_index], self.heap[high_priority_index] = (
                self.heap[high_priority_index], self.heap[cur_index]
            )
            cur_index = high_priority_index
            left_index = (2 * cur_index) + 1
            right_index = (2 * cur_index) + 2

    def play_next(self):
        """
        Saves the track at the root to play, and pops the track at
        the end of the list so the heap doesn't have to be rechecked.
        The root is replaced by the popped track and that track gets percolated down.
        """
        if self.is_empty():
            return None

        track_to_play = self.heap[0]
        last_track = self.heap.pop()
        track_to_play.play_count += 1
        if not self.is_empty():
            self.heap[0] = last_track
            self.percolate_down()

        return track_to_play


def has_higher_priority(track1, track2):
    """
    Helps the max heap priority queue find if track1 has higher
    priority than track2 based on their play counts.
    Returns True if track1 has higher priority, False otherwise.
    If both tracks have the same play count,
    the function will compare the tracks IDs as a tiebreaker,
    returning True if track1's ID is less than track2's ID, False otherwise.
    """
    if track1.play_count > track2.play_count:
        return True

    return track1.play_count == track2.play_count and track1.track_id < track2.track_id
