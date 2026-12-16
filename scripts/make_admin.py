import sys

from app import app
from extensions import db
from models import User

if len(sys.argv) != 2:
    sys.exit('Usage: python -m scripts.make_admin <email>')

with app.app_context():
    user = User.get_by_email(sys.argv[1].strip().lower())
    if not user:
        sys.exit('No user with that email.')
    user.is_admin = True
    db.session.commit()
    print(user.email, 'is now an admin.')
