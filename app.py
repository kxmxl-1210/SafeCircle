from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "safecircle123"

# Demo users
users = {
    "priya@gmail.com": {"name": "Priya", "password": "1234"},
    "demo@gmail.com":  {"name": "Demo User", "password": "demo"},
}

contacts = [
    {"name": "Mom",         "phone": "9876543210", "emoji": "👩"},
    {"name": "Dad",         "phone": "9123456789", "emoji": "👨"},
    {"name": "Best Friend", "phone": "9012345678", "emoji": "👯"},
]

alerts = []

tips = [
    "Stay in well-lit areas at night",
    "Share your live location when travelling alone",
    "Keep your phone charged at all times",
    "Trust your instincts — leave if uncomfortable",
    "Save emergency contacts on speed dial",
]

@app.route("/")
def index():
    if "user" in session:
        return redirect(url_for("dashboard"))
    return render_template("index.html", error="")

@app.route("/login", methods=["POST"])
def login():
    email    = request.form["email"]
    password = request.form["password"]
    if email in users and users[email]["password"] == password:
        session["user"]  = users[email]["name"]
        session["email"] = email
        return redirect(url_for("dashboard"))
    return render_template("index.html", error="❌ Wrong email or password. Try again.")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("index"))
    return render_template("dashboard.html",
                           name=session["user"],
                           contacts=contacts,
                           alerts=alerts,
                           tips=tips)

@app.route("/sos", methods=["POST"])
def sos():
    if "user" not in session:
        return redirect(url_for("index"))
    msg = f"🚨 SOS by {session['user']}"
    alerts.insert(0, msg)
    return render_template("sos_sent.html", name=session["user"], contacts=contacts)

@app.route("/checkin", methods=["POST"])
def checkin():
    if "user" not in session:
        return redirect(url_for("index"))
    msg = f"✅ Safe check-in by {session['user']}"
    alerts.insert(0, msg)
    return redirect(url_for("dashboard"))

@app.route("/fakecall")
def fakecall():
    if "user" not in session:
        return redirect(url_for("index"))
    return render_template("fakecall.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
