import tkinter as tk
from tkinter import messagebox

from history import TrackHistory
from library import Library
from on_deck import OnDeck
from sort_library import merge_sort
from track import Track


class DMPlayerApp(tk.Tk):
    """
    Main application window for the DMPlayer.
    """
    def __init__(self):
        """
        Initialize GUI window with the library, deck, and track history.
        """
        super().__init__()

        self.title("DMPlayer")
        self.geometry("300x400")

        self.user_library = Library()
        self.user_deck = OnDeck()
        self.user_track_history = TrackHistory()

        self.load_sample_tracks()

        self.is_sorted = False
        self.on_deck_window = None

        self.create_widgets()

    def load_sample_tracks(self):
        """
        Populates a library with sample tracks.
        """
        cobra = Track("Geese", "Cobra", 181, track_id=1, play_count=25)
        selfless = Track("The Strokes", "Selfless", 218, track_id=2, play_count=22)
        pardon_me = Track("Incubus", "Pardon Me", 221, track_id=3, play_count=15)
        jackie_down_the_line = Track(
            "Fontaines D.C.",
            "Jackie Down The Line",
            240,
            track_id=4,
            play_count=48
            )
        test_track = Track("Fontaines D.C.", "Roman Holiday", 269, track_id=5, play_count=15)

        self.user_library.add_track(cobra)
        self.user_library.add_track(selfless)
        self.user_library.add_track(pardon_me)
        self.user_library.add_track(jackie_down_the_line)
        self.user_library.add_track(test_track)

    def create_widgets(self):
        """
        Create the main frames and buttons for the application.
        """
        # Top frame for add, remove, and sort tracks buttons
        self.top_nav = tk.Frame(self, bg="#2c3e50", height=50)
        self.top_nav.pack(side="top", fill="x")

        add_track_btn = tk.Button(self.top_nav, text="Add Track", command=self.add_track)
        add_track_btn.pack(side="left", padx=5, pady=5)

        remove_track_btn = tk.Button(self.top_nav, text="Remove Track", command=self.remove_track)
        remove_track_btn.pack(side="left", padx=5, pady=5)

        sort_tracks_btn = tk.Button(self.top_nav, text="Sort Tracks", command=self.sort_tracks)
        sort_tracks_btn.pack(side="right", padx=5, pady=5)

        # Bottom frame for the playback history navigation,
        # now playing track, and Add To Deck and On Deck buttons.
        self.bottom_nav = tk.Frame(self, bg="#2c3e50", height=50)
        self.bottom_nav.pack(side="bottom", fill="x")

        self.audio_nav_frame = tk.Frame(self.bottom_nav, bg="#34495e")
        self.audio_nav_frame.pack(side="top", fill="x")

        audio_back_btn = tk.Button(self.audio_nav_frame, text="<<", command=self.audio_back)
        audio_back_btn.pack(side="left", padx=5, pady=5)

        audio_forward_btn = tk.Button(self.audio_nav_frame, text=">>", command=self.audio_forward)
        audio_forward_btn.pack(side="right", padx=5, pady=5)

        self.now_playing_label = tk.Label(self.audio_nav_frame, text="Now Playing: None")
        self.now_playing_label.pack(padx=5, pady=5)

        add_to_deck_btn = tk.Button(self.bottom_nav, text="Add To Deck", command=self.add_to_deck)
        add_to_deck_btn.pack(side="left", padx=5, pady=5)

        play_next_btn = tk.Button(self.bottom_nav, text="Play Next", command=self.play_next)
        play_next_btn.pack(side="right", padx=5, pady=5)

        on_deck_btn = tk.Button(self.bottom_nav, text="On Deck", command=self.show_on_deck)
        on_deck_btn.pack(side="right", padx=5, pady=5)

        # Library frame for displaying the list of tracks in the library.
        self.library_frame = tk.Frame(self, bg="#619682")
        self.library_listbox = tk.Listbox(self.library_frame)
        self.library_frame.pack(fill="both", expand=True)
        self.library_listbox.pack(fill="both", expand=True)

        # keep track of track so indexes can easily be found
        self.inserted_tracks = []

        self.update_library()

    def update_library(self, sorted_library=None):
        """
        Clears the library listbox and current inserted tracks to replace it
        with the most update versions, checking to see if it is sorted or not.
        """
        self.library_listbox.delete(0, tk.END)
        self.inserted_tracks.clear()

        if sorted_library is None:
            for track in self.user_library.get_all_tracks():
                self.library_listbox.insert(
                    tk.END,
                    f"{track.title} - {track.artist} || {track.play_count} plays"
                )
                self.inserted_tracks.append(track)

        else:
            for track in sorted_library:
                self.library_listbox.insert(
                    tk.END,
                    f"{track.title} - {track.artist} || {track.play_count} plays"
                )
                self.inserted_tracks.append(track)

    def update_library_helper(self):
        """
        If the library is sorted the library will be updated and show it sorted,
        otherwise it'll just show the current library unsorted.
        """
        if self.is_sorted:
            self.update_library(merge_sort(
                    self.user_library.get_all_tracks(),
                    key=lambda track: (-track.play_count, track.track_id)
                ))
        else:
            self.update_library()

    def update_deck_helper(self):
        """
        If the On Deck window is not None and is currently open,
        the deck will update live as each Track is played.
        """
        if self.on_deck_window and self.on_deck_window.winfo_exists():
            self.on_deck_window.update_deck()

    def play_next(self):
        """
        Update the now playing label to None if the deck is empty
        or the highest priority track and logs that to the track history.
        """
        track = self.user_deck.play_next()
        if track is None:
            self.now_playing_label.config(text="Deck is empty.")
            return

        self.user_track_history.add_current_track(track)
        self.now_playing_label.config(text=f"Now Playing: {track.title}")
        self.update_library_helper()
        self.update_deck_helper()

    def remove_track(self):
        """
        Removes the selected track from the library and updates the library.
        """
        track_selection = self.library_listbox.curselection()
        if track_selection:
            index = track_selection[0]
            value = self.inserted_tracks[index]

            self.user_library.remove_track(value.track_id)
            self.update_library_helper()

    def add_track(self):
        """
        Opens the AddTrackWindow to add a new track to the library.
        """
        AddTrackWindow(self)

    def sort_tracks(self):
        """
        Sorts the tracks in the library.
        """
        self.update_library(merge_sort(
                self.user_library.get_all_tracks(),
                key=lambda track: (-track.play_count, track.track_id)
            ))
        self.is_sorted = True

    def audio_back(self):
        """
        Navigate to the previous track in the playback history.
        """
        prev_track = self.user_track_history.prev_track()
        if prev_track is None:
            return

        self.now_playing_label.config(text=f"Now Playing: {prev_track.title}")

    def audio_forward(self):
        """
        Navigate to the next track in the playback history.
        """
        next_track = self.user_track_history.next_track()
        if next_track is None:
            return

        self.now_playing_label.config(text=f"Now Playing: {next_track.title}")

    def add_to_deck(self):
        """
        Adds the selected track to the deck for playback.
        """
        track_selection = self.library_listbox.curselection()
        if not track_selection:
            return

        track_to_add = self.inserted_tracks[track_selection[0]]
        self.user_deck.add_to_deck(track_to_add)

        self.update_deck_helper()

    def show_on_deck(self):
        """
        Opens the OnDeckWindow to display the tracks currently on deck for playback.
        """
        self.on_deck_window = OnDeckWindow(self, self.user_deck)

### WINDOW TO ADD A TRACK TO THE DECK ###
class AddTrackWindow(tk.Toplevel):
    """
    A window for adding a new track to the library.
    """
    def __init__(self, parent):
        """
        Initialize add track gui window.
        """
        self.parent = parent
        super().__init__(self.parent)

        self.title("Add Track")
        self.geometry("400x200")

        self.create_widgets()

    def create_widgets(self):
        """
        Create Artist, Title, and duration label and entry box with the submit button.
        """
        # Artist, Title, and Duration labels and text boxes
        artist_label = tk.Label(self, text="Track Artist:")
        self.artist_entry = tk.Entry(self, width=25)

        artist_label.grid(row=0, column=0, padx=10, pady=10)
        self.artist_entry.grid(row=0, column=1, padx=10, pady=10)

        title_label = tk.Label(self, text="Track Title:")
        self.title_entry = tk.Entry(self, width=25)

        title_label.grid(row=1, column=0, padx=10, pady=10)
        self.title_entry.grid(row=1, column=1, padx=10, pady=10)

        duration_label = tk.Label(self, text="Track Duration (in seconds):")
        self.duration_entry = tk.Entry(self, width=15)

        duration_label.grid(row=2, column=0, padx=10, pady=10)
        self.duration_entry.grid(row=2, column=1, padx=10, pady=10)

        # Submit button
        submit_btn = tk.Button(self, text="Submit", command=self.submit_track)

        submit_btn.grid(row=3, column=0, padx=10, pady=10)

    def submit_track(self):
        """
        Get inputted tracks Artist, Title, and Duration.
        Validates inputs and shows an error if artist, title, or duration entries are empty,
        or if duration entry is not an integer.
        Adds inputted track to library and updates library.
        """
        artist = self.artist_entry.get().strip().title()
        title = self.title_entry.get().strip().title()

        if not artist:
            messagebox.showerror("Invalid Input", "Enter tracks Artist")
            return
        
        if not title:
            messagebox.showerror("Invalid Input", "Enter tracks Title")
            return

        try:
            duration = int(self.duration_entry.get())
            if duration <= 0:
                messagebox.showerror("Invalid Input", "Enter tracks Duration in seconds (e.g. 120)")
                return

        except ValueError:
            messagebox.showerror("Invalid Input", "Enter tracks Duration in seconds (e.g. 120)")
            return

        new_track = Track(artist, title, duration)
        cur_library = self.parent.user_library.get_all_tracks()

        for track in cur_library:
            if (
                new_track.artist.lower() == track.artist.lower()
                and new_track.title.lower() == track.title.lower()
            ):
                messagebox.showerror(
                    "Invalid Input",
                    f"{new_track.title} by {new_track.artist} already added to library."
                )
                return

        self.title_entry.delete(0, tk.END)
        self.artist_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)

        self.parent.user_library.add_track(new_track)
        self.parent.update_library_helper()


### WINDOW TO DISPLAY TRACKS ON DECK###
class OnDeckWindow(tk.Toplevel):
    """
    A window for displaying the tracks currently on deck for playback.
    """
    def __init__(self, parent, user_deck):
        """
        Initialize on deck gui window.
        """
        super().__init__(parent)

        self.title("On Deck")
        self.geometry("275x350")

        self.user_deck = user_deck

        self.create_widgets()

    def create_widgets(self):
        """
        Create the OnDeck frame for the application. Populates its listbox with a copy
        of the users deck sorted by play count to match what will be playing next.
        Deck is updated after a track is added to deck or played.
        """
        self.on_deck_frame = tk.Frame(self, bg="#619682")
        self.on_deck_listbox = tk.Listbox(self.on_deck_frame)

        self.on_deck_frame.pack(fill="both", expand=True)
        self.on_deck_listbox.pack(fill="both", expand=True)

        self.update_deck()

    def update_deck(self):
        """
        Clears the On Deck listbox to replace it with the most
        update versions in the order the tracks will play.
        """
        self.on_deck_listbox.delete(0, tk.END)

        self.deck_order = merge_sort(
            self.user_deck.heap,
            key=lambda track: (-track.play_count, track.track_id)
        )

        if not self.deck_order:
            self.on_deck_listbox.insert(tk.END, "Deck is empty. Add a track to start listening.")
            return

        for track in self.deck_order:
            self.on_deck_listbox.insert(
                tk.END,
                f"{track.title} - {track.artist} || {track.play_count} plays"
            )


if __name__ == "__main__":
    app = DMPlayerApp()
    app.mainloop()
