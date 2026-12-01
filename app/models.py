from flask_login import UserMixin


class User(UserMixin):
    """Authenticated Smart Travel user."""

    def __init__(self, user_id, email):
        self.id = str(user_id)
        self.email = email
