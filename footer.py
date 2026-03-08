import tkinter as tk


class Footer:

    def __init__(self, parent, app):

        self.app = app

        self.frame = tk.Frame(parent, bg="#fff7f0")

        tk.Button(
            self.frame,
            text="いいね",
            command=self.app.like_date,
            bg="#ff6b6b",
            fg="white",
            font=("Arial", 12)
        ).pack(pady=5)