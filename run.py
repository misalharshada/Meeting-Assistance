#!/usr/bin/env python3
"""
MeetAssist - Quick Start Script
Installs dependencies and launches the app.
"""
import subprocess, sys, os

def run(cmd, **kw):
    print(f"  → {cmd}")
    subprocess.run(cmd, shell=True, check=True, **kw)

print("\n🚀 MeetAssist — Starting up...\n")

print("📦 Installing dependencies...")
run(f"{sys.executable} -m pip install flask flask-sqlalchemy flask-login flask-wtf werkzeug wtforms python-dotenv sumy nltk --quiet")

print("\n✅ Dependencies installed.")
print("🌐 Starting Flask server at http://localhost:5000\n")
print("   Demo login: alice@meetassist.com / password123\n")

os.environ["FLASK_APP"] = "app.py"
os.environ["FLASK_ENV"] = "development"

from app import create_app
app = create_app()
app.run(debug=True, port=5000, host="0.0.0.0")
