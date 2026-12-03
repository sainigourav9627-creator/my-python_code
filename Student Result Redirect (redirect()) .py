from flask import Flask, redirect

app = Flask(__name__)

@app.route("/student")
def student():
    return redirect("/result")

@app.route("/result")
def result():
    return "Student Result Page"

app.run(debug=True)
