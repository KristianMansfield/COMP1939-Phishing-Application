from sqlalchemy.orm import Mapped, mapped_column

from app.database import db


class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str]
    password: Mapped[str]

    def __repr__(self):
        return f'<User {self.username}>'
