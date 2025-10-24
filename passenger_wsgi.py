import sys
import os

# Add your app's directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import and expose your Flask app
from app import application  # Assuming your file is app.py and it has 'application = app'