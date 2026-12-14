
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    marks = [45, 80, 65, 30, 90, 55]

    return render_template("about.html", marks=marks)

app.run(debug=True)



 <h1>Minimum Marks: {{ marks | min }}</h1>
 <h1>Maximum Marks: {{ marks | max }}</h1>
