from tkinter import messagebox
from models import Friend
from db import db_session

class Friends:

    def __init__(self, app):
        self.app = app

    def request_friend(self, friend_id):

        existing = db_session.query(Friend).filter(
            ((Friend.user_id == self.app.current_user.id) &
             (Friend.friend_id == friend_id))
        ).first()

        if not existing:

            new_friend = Friend(
                user_id=self.app.current_user.id,
                friend_id=friend_id,
                status="pending"
            )

            db_session.add(new_friend)

            db_session.commit()

            messagebox.showinfo(
                "成功",
                "フレンド申請しました"
            )

        else:

            messagebox.showinfo(
                "情報",
                "すでに申請済みです"
            )