
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    percentage = 85.6789

    return render_template("index.html", percentage=percentage)

if __name__ == "__main__":
    app.run(debug=True)


  <h1>Rounded Percentage</h1>

    {{ percentage | round(2) }}
