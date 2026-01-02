from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return "Web container is running!"

if __name__ == "__main__":
    print("Starting Flask app...")
    app.run(host="0.0.0.0", port=5000)