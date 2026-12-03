from flask import Flask, url_for

app = Flask(__name__)

@app.route("/employee")
def employee():
    return "Employee Page"

@app.route("/home")
def home():
    return url_for("employee")

app.run(debug=True)
