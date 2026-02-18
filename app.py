from flask import Flask
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# MongoDB connection
client = MongoClient(os.getenv("MONGO_URI"))
db = client["mydatabase"]

@app.route("/")
def home():
    return "MongoDB Connected Successfully 🔥"

if __name__ == "__main__":
    app.run(debug=True)
