
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    students = ["A", "B", "C", "D", "E", "F", "G"]

    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)
   
  

{{ students | slice(3) | list }}
