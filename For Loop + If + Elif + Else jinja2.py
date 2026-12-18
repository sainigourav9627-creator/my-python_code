from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    marks = [80, 30, 60, 90]

    return render_template("index.html", marks=marks)

if __name__ == "__main__":
    app.run(debug=True)


<h1>Student Grade</h1>

{% for mark in marks %}

    {% if mark >= 75 %}
        <h2>{{ mark }} - Excellent</h2>

    {% elif mark >= 40 %}
        <h2>{{ mark }} - Pass</h2>

    {% else %}
        <h2>{{ mark }} - Fail</h2>
    {% endif %}

{% endfor %}
