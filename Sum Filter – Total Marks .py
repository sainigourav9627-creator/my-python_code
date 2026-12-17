
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    marks = [45, 80, 65, 30, 90, 55]

    return render_template("index.html", marks=marks)

if __name__ == "__main__":
    app.run(debug=True)



    <h1>Total Marks</h1>

    {{ marks | sum }}
