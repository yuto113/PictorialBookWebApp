from tkinter import messagebox
from models import User
from db import db_session

class Auth:

    def __init__(self, app):
        self.app = app

    def login(self, username, password):

        user = db_session.query(User).filter_by(
            name=username,
            password=password
        ).first()

        if user:
            self.app.current_user = user
            self.app.show_user()
        else:
            messagebox.showerror(
                "エラー",
                "ユーザー名またはパスワードが間違っています"
            )

    def signup(self, name, password):

        existing = db_session.query(User).filter_by(name=name).first()

        if existing:

            messagebox.showerror(
                "エラー",
                "そのユーザー名は既に使われています"
            )

            return

        new_user = User(
            name=name,
            password=password
        )

        db_session.add(new_user)

        db_session.commit()

        messagebox.showinfo(
            "成功",
            "アカウントを作成しました"
        )