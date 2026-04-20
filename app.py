
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from modules.detector_ml import detect_attack_ml
from modules.healer import heal_system
from modules.report import generate_report

app = Flask(__name__)
app.secret_key = "final_secret"

logs = [
    {"ip": "192.168.1.1", "fail": 2},
    {"ip": "192.168.1.2", "fail": 7},
    {"ip": "10.0.0.5", "fail": 1},
    {"ip": "172.16.0.9", "fail": 12}
]

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("user")
    pwd = request.form.get("pwd")
    if user == "admin" and pwd == "admin":
        session["user"] = user
        return redirect(url_for("dashboard"))
    return "Invalid credentials"

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("home"))

    results = detect_attack_ml(logs)
    return render_template("dashboard.html", logs=logs, results=results)

@app.route("/simulate")
def simulate():
    logs.append({"ip": "192.168.1.99", "fail": 15})
    results = detect_attack_ml(logs)
    heal_system(results["alerts"])
    return jsonify(results)

@app.route("/report")
def report():
    path = generate_report(logs)
    return jsonify({"report_path": path})

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
