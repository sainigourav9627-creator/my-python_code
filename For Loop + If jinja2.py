from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    marks = [45, 80, 30, 90, 55]

    return render_template("index.html", marks=marks)

if __name__ == "__main__":
    app.run(debug=True)


<h1>Pass Marks</h1>

{% for mark in marks %}

    {% if mark >= 40 %}
        <h2>{{ mark }}</h2>
    {% endif %}

{% endfor %}
