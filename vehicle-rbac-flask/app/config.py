import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

def parse_expiry(value: str):
    """
    Accepts formats like:
      '8h' → 8 hours
      '30m' → 30 minutes
      '7d' → 7 days
    """
    try:
        number = int(value[:-1])
        unit = value[-1].lower()

        if unit == 'h':
            return timedelta(hours=number)
        elif unit == 'm':
            return timedelta(minutes=number)
        elif unit == 'd':
            return timedelta(days=number)
        else:
            # default: treat as minutes
            return timedelta(minutes=number)
    except:
        # fallback to 1 hour
        return timedelta(hours=1)


class Config:
    SECRET_KEY = os.getenv('JWT_SECRET', 'ChangeThisToAStrongSecret')
    JWT_SECRET_KEY = SECRET_KEY
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///vehicledb.sqlite')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # FIXED: Convert string like "8h" → timedelta(hours=8)
    raw_expiry = os.getenv('JWT_EXPIRES_IN', '8h')
    JWT_ACCESS_TOKEN_EXPIRES = parse_expiry(raw_expiry)
