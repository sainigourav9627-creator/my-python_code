
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    students = [
        "Amit", "Rahul", "Sumit", "Rohit", "Vikas",
        "Ankit", "Deepak", "Mohit", "Karan", "Ajay"
    ]

    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)


    {{ students | batch(3) | list }}
