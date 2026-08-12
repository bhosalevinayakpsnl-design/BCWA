import sys
import os

# Include parent directory in sys.path so app.py and database.py are importable
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from firebase_functions import https_fn
from firebase_admin import initialize_app

# Initialize Firebase Admin SDK
try:
    initialize_app()
except Exception:
    pass

import app as bcwa_flask_app

@https_fn.on_request()
def bcwa_app(req: https_fn.Request) -> https_fn.Response:
    """
    Firebase Cloud Function 2nd Gen HTTPS Handler wrapping BCWA Flask Application.
    """
    return bcwa_flask_app.app(req.environ, req.start_response)
