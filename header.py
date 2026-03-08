import tkinter as tk


class Header:
    def __init__(self, parent, app):
        self.app = app
        self.frame = tk.Frame(parent, bg="white", relief="raised", bd=2)
        self.update_header()

    def update_header(self):

        for widget in self.frame.winfo_children():
            widget.destroy()

        tk.Label(
            self.frame,
            text="図鑑",
            font=("Arial", 18, "bold"),
            fg="#ff6b6b",
            bg="white"
        ).pack(side=tk.LEFT, padx=10)

        tk.Label(
            self.frame,
            text="オンライン図鑑",
            font=("Arial", 12),
            fg="gray",
            bg="white"
        ).pack(side=tk.LEFT)

        if self.app.current_user:

            tk.Label(
                self.frame,
                text=f"ようこそ、{self.app.current_user.name} さん",
                bg="white",
                font=("Arial", 10)
            ).pack(side=tk.RIGHT, padx=10)

            tk.Button(
                self.frame,
                text="アップロード",
                command=self.app.open_upload,
                bg="#ff6b6b",
                fg="white"
            ).pack(side=tk.RIGHT, padx=5)

            tk.Button(
                self.frame,
                text="フレンド検索",
                command=self.app.open_friend_search,
                bg="#ff6b6b",
                fg="white"
            ).pack(side=tk.RIGHT, padx=5)

            tk.Button(
                self.frame,
                text="フレンドリスト",
                command=self.app.open_friends,
                bg="#ff6b6b",
                fg="white"
            ).pack(side=tk.RIGHT, padx=5)

            if self.app.current_user.id == 2:
                tk.Button(
                    self.frame,
                    text="ユーザ一覧",
                    command=self.app.open_users,
                    bg="#ff6b6b",
                    fg="white"
                ).pack(side=tk.RIGHT, padx=5)

            tk.Button(
                self.frame,
                text="アカウント設定",
                command=self.app.open_reveal,
                bg="#ff6b6b",
                fg="white"
            ).pack(side=tk.RIGHT, padx=5)

        tk.Button(
            self.frame,
            text="ログアウト",
            command=self.app.logout,
            bg="#ff6b6b",
            fg="white"
        ).pack(side=tk.RIGHT, padx=5)