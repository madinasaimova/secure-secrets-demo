# app.py
import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    api_key = os.getenv("API_KEY", "NO SECRET FOUND")
    return f"Your secret is: {api_key}"

if __name__ == "__main__":
    app.run()
