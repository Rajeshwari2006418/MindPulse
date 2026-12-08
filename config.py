import os

class Config:
    SECRET_KEY="mindpulse"

    SQLALCHEMY_DATABASE_URI="sqlite:///mindpulse.db"

    SQLALCHEMY_TRACK_MODIFICATIONS=False