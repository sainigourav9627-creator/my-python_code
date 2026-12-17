
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    price = 456.89

    return render_template("index.html", price=price)

if __name__ == "__main__":
    app.run(debug=True)



    <h1>Original Price: {{ price }}</h1>

    <h2>Integer Price: {{ price | int }}</h2>
