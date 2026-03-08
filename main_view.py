import tkinter as tk
from tkinter import ttk
from models import User, Date, Like, Friend
from db import db_session


class MainView:

    def __init__(self, parent, app):

        self.app = app
        self.frame = tk.Frame(parent, bg="#fff7f0")

        search_frame = tk.Frame(self.frame, bg="#fff7f0")
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="名前で検索:",
            bg="#fff7f0",
            fg="#ff6b6b"
        ).pack(side=tk.LEFT)

        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side=tk.LEFT, padx=5)

        tk.Button(
            search_frame,
            text="検索",
            command=self.app.search_dates
        ).pack(side=tk.LEFT)

        self.date_tree = ttk.Treeview(
            self.frame,
            columns=("name", "place", "subject", "likes"),
            show="headings"
        )

        for col in ("name", "place", "subject", "likes"):
            self.date_tree.heading(col, text=col)

        self.date_tree.pack(fill=tk.BOTH, expand=True)

        self.date_tree.bind("<Double-1>", self.app.show_date_detail)

    def load_dates(self):

        self.date_tree.delete(*self.date_tree.get_children())

        dates = db_session.query(Date).all()

        for d in dates:

            likes = db_session.query(Like).filter_by(date_id=d.id).count()

            self.date_tree.insert(
                "",
                tk.END,
                values=(d.name, d.place, d.subject, likes)
            )