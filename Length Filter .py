
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    names = ["Amit", "Ravi", "Neha", "Sumit", "Karan", "Priya"]

    return render_template("about.html", names=names)

app.run(debug=True)



   <h1>Total Students: {{ names | length }}</h1>
