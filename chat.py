from models import Chat, User
from datetime import datetime
from zoneinfo import ZoneInfo
from db import db_session

class ChatSystem:

    def __init__(self, app):
        self.app = app

    def send_chat(self, date_id, message):

        new_chat = Chat(

            user_id=self.app.current_user.id,

            date_id=date_id,

            message=message,

            created_at=datetime.now(
                tz=ZoneInfo("Asia/Tokyo")
            ).replace(microsecond=0)
        )

        db_session.add(new_chat)

        db_session.commit()

    def load_chats(self, date_id):

        chats = db_session.query(Chat).filter_by(
            date_id=date_id
        ).all()

        return chats