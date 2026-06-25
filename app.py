from flask import Flask, render_template, request, redirect, url_for
import json, os

app = Flask(__name__)
CONTACT_FILE = "contacts.json"

def load_contacts():
    if os.path.exists(CONTACT_FILE):
        with open(CONTACT_FILE, "r") as file:
            return json.load(file)
    return []

def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

@app.route("/")
def index():
    contacts = load_contacts()
    sorted_contacts = sorted(contacts, key=lambda x: x['first_name'].lower())
    return render_template("index.html", contacts=sorted_contacts)

@app.route("/add")
def add_page():
    return render_template("add.html")

@app.route("/add_contact", methods=["POST"])
def add_contact():
    first_name = request.form["first_name"]
    surname = request.form["surname"]
    phone = request.form["phone"]

    new_contact = {
        "first_name": first_name,
        "surname": surname,
        "phone": phone
    }

    contacts = load_contacts()
    contacts.append(new_contact)
    save_contacts(contacts)

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
