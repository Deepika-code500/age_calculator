

from flask import Flask, render_template, request
from datetime import datetime, date

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    age = None
    dob_str = ""
    if request.method == "POST":
        dob_str = request.form["dob"]
        dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return render_template("index.html", age=age, dob=dob_str)

if __name__ == "__main__":
    app.run(debug=True)
