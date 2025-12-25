import tkinter as tk
from tkinter import filedialog, messagebox
import pygame
import os
from mutagen.mp3 import MP3
import time
from PIL import Image, ImageTk, ImageDraw
import urllib.request
import io


class MP3Player:
    def __init__(self, root):
        self.root = root
        self.root.title("MP3 Player")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")

        pygame.mixer.init()

        self.playlist = []
        self.current_index = -1
        self.current_file = None
        self.paused = False
        self.song_length = 0
        self.is_playing = False
        self.rotation_angle = 0

        # Load vinyl image
        self.load_vinyl_image()

        self.create_widgets()
        self.update_progress()
        self.rotate_vinyl()

    def create_widgets(self):
        # Title
        title = tk.Label(self.root, text="♫ MP3 Player ♫",
                         font=("Helvetica", 24, "bold"),
                         bg="#1a1a2e", fg="#00d9ff")
        title.pack(pady=20)

        # Vinyl disc (spinning album art)
        self.art_frame = tk.Frame(self.root, bg="#16213e",
                                  width=250, height=250, relief=tk.RAISED, bd=3)
        self.art_frame.pack(pady=10)
        self.art_frame.pack_propagate(False)

        self.art_label = tk.Label(self.art_frame, bg="#16213e")
        self.art_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Song info
        self.song_label = tk.Label(self.root, text="No song loaded",
                                   font=("Helvetica", 14, "bold"),
                                   bg="#1a1a2e", fg="#ffffff", wraplength=450)
        self.song_label.pack(pady=10)

        # Progress bar
        progress_frame = tk.Frame(self.root, bg="#1a1a2e")
        progress_frame.pack(pady=10, padx=20, fill=tk.X)

        self.time_label_start = tk.Label(progress_frame, text="0:00",
                                         font=("Helvetica", 9),
                                         bg="#1a1a2e", fg="#a0a0a0")
        self.time_label_start.pack(side=tk.LEFT)

        self.progress_slider = tk.Scale(progress_frame, from_=0, to=100,
                                        orient=tk.HORIZONTAL,
                                        bg="#16213e", fg="#00d9ff",
                                        troughcolor="#0f3460",
                                        highlightthickness=0,
                                        command=self.seek_song,
                                        showvalue=False, bd=0)
        self.progress_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)

        self.time_label_end = tk.Label(progress_frame, text="0:00",
                                       font=("Helvetica", 9),
                                       bg="#1a1a2e", fg="#a0a0a0")
        self.time_label_end.pack(side=tk.LEFT)

        # Control buttons
        control_frame = tk.Frame(self.root, bg="#1a1a2e")
        control_frame.pack(pady=20)

        btn_style = {"font": ("Arial", 16), "width": 4, "height": 2,
                     "bg": "#0f3460", "fg": "#ffffff",
                     "activebackground": "#00d9ff", "activeforeground": "#1a1a2e",
                     "bd": 0, "relief": tk.FLAT, "cursor": "hand2"}

        self.prev_btn = tk.Button(control_frame, text="⏮", command=self.prev_song, **btn_style)
        self.prev_btn.grid(row=0, column=0, padx=5)

        self.play_btn = tk.Button(control_frame, text="▶", command=self.play_song, **btn_style)
        self.play_btn.grid(row=0, column=1, padx=5)

        self.pause_btn = tk.Button(control_frame, text="⏸", command=self.pause_song, **btn_style)
        self.pause_btn.grid(row=0, column=2, padx=5)

        self.stop_btn = tk.Button(control_frame, text="⏹", command=self.stop_song, **btn_style)
        self.stop_btn.grid(row=0, column=3, padx=5)

        self.next_btn = tk.Button(control_frame, text="⏭", command=self.next_song, **btn_style)
        self.next_btn.grid(row=0, column=4, padx=5)

        # Volume control
        volume_frame = tk.Frame(self.root, bg="#1a1a2e")
        volume_frame.pack(pady=10)

        tk.Label(volume_frame, text="🔊", font=("Arial", 14),
                 bg="#1a1a2e", fg="#ffffff").pack(side=tk.LEFT, padx=5)

        self.volume_slider = tk.Scale(volume_frame, from_=0, to=100,
                                      orient=tk.HORIZONTAL,
                                      command=self.set_volume,
                                      bg="#16213e", fg="#00d9ff",
                                      troughcolor="#0f3460",
                                      highlightthickness=0, showvalue=False,
                                      length=200, bd=0)
        self.volume_slider.set(70)
        self.volume_slider.pack(side=tk.LEFT)

        self.volume_label = tk.Label(volume_frame, text="70%",
                                     font=("Helvetica", 10),
                                     bg="#1a1a2e", fg="#ffffff", width=4)
        self.volume_label.pack(side=tk.LEFT, padx=5)

        # File management buttons
        file_frame = tk.Frame(self.root, bg="#1a1a2e")
        file_frame.pack(pady=15)

        file_btn_style = {"font": ("Helvetica", 11), "bg": "#0f3460",
                          "fg": "#ffffff", "activebackground": "#00d9ff",
                          "activeforeground": "#1a1a2e", "bd": 0,
                          "padx": 15, "pady": 8, "cursor": "hand2"}

        tk.Button(file_frame, text="Add Song", command=self.add_song,
                  **file_btn_style).pack(side=tk.LEFT, padx=5)
        tk.Button(file_frame, text="Add Folder", command=self.add_folder,
                  **file_btn_style).pack(side=tk.LEFT, padx=5)
        tk.Button(file_frame, text="Clear Playlist", command=self.clear_playlist,
                  **file_btn_style).pack(side=tk.LEFT, padx=5)

        # Playlist
        playlist_label = tk.Label(self.root, text="Playlist",
                                  font=("Helvetica", 12, "bold"),
                                  bg="#1a1a2e", fg="#00d9ff")
        playlist_label.pack(pady=5)

        list_frame = tk.Frame(self.root, bg="#1a1a2e")
        list_frame.pack(pady=5, padx=20, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(list_frame, bg="#0f3460")
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.playlist_box = tk.Listbox(list_frame, bg="#16213e", fg="#ffffff",
                                       font=("Helvetica", 10),
                                       selectbackground="#00d9ff",
                                       selectforeground="#1a1a2e",
                                       yscrollcommand=scrollbar.set,
                                       bd=0, highlightthickness=0)
        self.playlist_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.playlist_box.bind('<Double-Button-1>', self.play_selected)

        scrollbar.config(command=self.playlist_box.yview)

    def add_song(self):
        files = filedialog.askopenfilenames(
            title="Select MP3 Files",
            filetypes=[("MP3 Files", "*.mp3"), ("All Files", "*.*")]
        )
        for file in files:
            if file not in self.playlist:
                self.playlist.append(file)
                self.playlist_box.insert(tk.END, os.path.basename(file))

    def add_folder(self):
        folder = filedialog.askdirectory(title="Select Folder")
        if folder:
            for file in os.listdir(folder):
                if file.endswith('.mp3'):
                    full_path = os.path.join(folder, file)
                    if full_path not in self.playlist:
                        self.playlist.append(full_path)
                        self.playlist_box.insert(tk.END, file)

    def clear_playlist(self):
        self.stop_song()
        self.playlist.clear()
        self.playlist_box.delete(0, tk.END)
        self.current_index = -1
        self.song_label.config(text="No song loaded")

    def play_selected(self, event):
        if self.playlist_box.curselection():
            self.current_index = self.playlist_box.curselection()[0]
            self.play_song()

    def play_song(self):
        if not self.playlist:
            messagebox.showwarning("No Songs", "Please add songs to the playlist first!")
            return

        if self.current_index == -1:
            self.current_index = 0

        try:
            if self.paused:
                pygame.mixer.music.unpause()
                self.paused = False
                self.is_playing = True
            else:
                self.current_file = self.playlist[self.current_index]
                pygame.mixer.music.load(self.current_file)
                pygame.mixer.music.play()
                self.is_playing = True

                audio = MP3(self.current_file)
                self.song_length = int(audio.info.length)
                self.progress_slider.config(to=self.song_length)

                self.song_label.config(text=os.path.basename(self.current_file))
                self.playlist_box.selection_clear(0, tk.END)
                self.playlist_box.selection_set(self.current_index)
                self.playlist_box.see(self.current_index)

        except Exception as e:
            messagebox.showerror("Error", f"Could not play file:\n{str(e)}")

    def pause_song(self):
        if self.is_playing:
            pygame.mixer.music.pause()
            self.paused = True
            self.is_playing = False

    def stop_song(self):
        pygame.mixer.music.stop()
        self.paused = False
        self.is_playing = False
        self.progress_slider.set(0)
        self.time_label_start.config(text="0:00")

    def next_song(self):
        if self.playlist and self.current_index < len(self.playlist) - 1:
            self.current_index += 1
            self.paused = False
            self.play_song()

    def prev_song(self):
        if self.playlist and self.current_index > 0:
            self.current_index -= 1
            self.paused = False
            self.play_song()

    def set_volume(self, val):
        volume = int(val) / 100
        pygame.mixer.music.set_volume(volume)
        self.volume_label.config(text=f"{val}%")

    def seek_song(self, val):
        if self.is_playing and not self.paused:
            pygame.mixer.music.set_pos(int(val))

    def update_progress(self):
        if self.is_playing and not self.paused:
            try:
                current_pos = pygame.mixer.music.get_pos() / 1000
                if current_pos >= 0:
                    self.progress_slider.set(int(current_pos))
                    self.time_label_start.config(text=self.format_time(int(current_pos)))
                    self.time_label_end.config(text=self.format_time(self.song_length))

                if not pygame.mixer.music.get_busy() and self.is_playing:
                    self.next_song()
            except:
                pass

        self.root.after(1000, self.update_progress)

    def format_time(self, seconds):
        mins = seconds // 60
        secs = seconds % 60
        return f"{mins}:{secs:02d}"

    def load_vinyl_image(self):
        try:
            # Download the vinyl image
            url = "https://thumbs.dreamstime.com/b/realistic-retro-vinyl-gramophone-record-disk-vector-lp-template-vintage-to-design-music-studio-102132613.jpg"
            with urllib.request.urlopen(url) as u:
                raw_data = u.read()

            self.original_vinyl = Image.open(io.BytesIO(raw_data))
            self.original_vinyl = self.original_vinyl.resize((230, 230), Image.Resampling.LANCZOS)
        except:
            # Create a simple vinyl disc if download fails
            self.original_vinyl = Image.new('RGB', (230, 230), '#1a1a1a')
            draw = ImageDraw.Draw(self.original_vinyl)
            draw.ellipse([0, 0, 230, 230], fill='#1a1a1a', outline='#333333', width=3)
            draw.ellipse([90, 90, 140, 140], fill='#0f3460', outline='#00d9ff', width=2)

    def rotate_vinyl(self):
        if self.is_playing and not self.paused:
            self.rotation_angle = (self.rotation_angle + 2) % 360
            rotated = self.original_vinyl.rotate(self.rotation_angle)
            self.vinyl_photo = ImageTk.PhotoImage(rotated)
            self.art_label.config(image=self.vinyl_photo)

        self.root.after(50, self.rotate_vinyl)


if __name__ == "__main__":
    root = tk.Tk()
    app = MP3Player(root)
    root.mainloop()