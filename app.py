from flask import Flask, request, render_template
from pymongo import MongoClient
import os

app = Flask(__name__)

# MongoDB connection (from environment variable)
client = MongoClient(os.getenv("MONGO_URI"))
db = client["contact_form"]
collection = db["messages"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    phone = request.form.get("phone")
    email = request.form.get("email")
    subject = request.form.get("subject")
    message = request.form.get("message")

    collection.insert_one({
        "name": name,
        "phone": phone,
        "email": email,
        "subject": subject,
        "message": message
    })

    return "Form submitted successfully!"

# Local run only (Render ignores this)
if __name__ == "__main__":
    app.run(debug=True)
