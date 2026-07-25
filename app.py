from flask import Flask, render_template, request
import os

app = Flask(__name__)
APP_NAME = os.getenv("APP_NAME", "BMI Calculator")

# ─────────────────────────────
# Landing Page
# ─────────────────────────────
@app.route("/")
def landing():
    return render_template("index.html")


# ─────────────────────────────
# Health Check (DevOps endpoint)
# ─────────────────────────────
@app.route("/health")
def health():
    return {"status": "healthy"}


# ─────────────────────────────
# BMI Calculator Logic
# ─────────────────────────────
@app.route("/calculate", methods=["GET", "POST"])
def calculate():
    bmi = None
    name = ""

    if request.method == "POST":
        name = request.form.get("name")
        weight = float(request.form.get("weight"))
        height = float(request.form.get("height"))

        if height > 0:
            bmi = round(weight / (height ** 2), 2)

    return render_template("calculator.html", bmi=bmi, name=name)


# ─────────────────────────────
# Run App (Local Dev Only)
# ─────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
