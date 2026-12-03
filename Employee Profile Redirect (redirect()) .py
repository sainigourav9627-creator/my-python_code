from flask import Flask, redirect

app = Flask(__name__)

@app.route("/employee")
def employee():
    return redirect("/profile")

@app.route("/profile")
def profile():
    return "Welcome to Employee Profile"

app.run(debug=True)
