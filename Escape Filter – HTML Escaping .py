
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    message = "<b>Python Developer</b>"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)


    <h1>Escape Filter</h1>

    {{ message | escape }}
