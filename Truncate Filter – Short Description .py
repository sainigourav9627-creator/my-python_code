
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    message = "HELLO PROGRAMMING WORLD"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)


   <h1>Original Message</h1>
    {{ message }}

    <h2>Short Message</h2>
    {{ message | truncate(15, false, " Read More") }}
