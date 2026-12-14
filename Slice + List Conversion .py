
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    names = ["Amit", "Ravi", "Neha", "Sumit",
             "Karan", "Priya", "Vikas"]

    return render_template("about.html", names=names)

app.run(debug=True)


<h1>Slice 2</h1>
    <p>{{ names | slice(2) | list }}</p>

    <h1>Slice 3</h1>
    <p>{{ names | slice(3) | list }}</p>

    <h1>Slice 4</h1>
    <p>{{ names | slice(4) | list }}</p>
