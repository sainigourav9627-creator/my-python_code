
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    price = 456.789

    return render_template("about.html", price=price)

app.run(debug=True)


 <h1>Original Price: {{ price }}</h1>

    <h2>Round: {{ price | round }}</h2>

    <h2>Round 1: {{ price | round(1) }}</h2>

    <h2>Round 2: {{ price | round(2) }}</h2>

    <h2>Round 3: {{ price | round(3) }}</h2>
