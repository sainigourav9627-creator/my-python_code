
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    fruits = ["Apple", "Mango", "Banana"]

    return render_template("index.html", fruits=fruits)

if __name__ == "__main__":
    app.run(debug=True)




<h1>Fruit List</h1>

{% for fruit in fruits %}

    <h2>{{ fruit }}</h2>

{% endfor %}
