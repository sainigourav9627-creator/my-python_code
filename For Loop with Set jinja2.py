from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    numbers = {10, 20, 30}

    return render_template("index.html", numbers=numbers)

if __name__ == "__main__":
    app.run(debug=True)


<h1>Number List</h1>

{% for number in numbers %}
    <h2>{{ number }}</h2>
{% endfor %}
