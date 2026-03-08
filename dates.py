from models import Date, Like
from tkinter import messagebox
from db import db_session

class Dates:

    def __init__(self, app):
        self.app = app

    def like_date(self, date_name):

        date_obj = db_session.query(Date).filter_by(
            name=date_name
        ).first()

        existing_like = db_session.query(Like).filter_by(
            user_id=self.app.current_user.id,
            date_id=date_obj.id
        ).first()

        if not existing_like:

            new_like = Like(
                user_id=self.app.current_user.id,
                date_id=date_obj.id
            )

            db_session.add(new_like)

            date_obj.goodpoint += 1

            db_session.commit()

            messagebox.showinfo(
                "成功",
                "いいねしました"
            )