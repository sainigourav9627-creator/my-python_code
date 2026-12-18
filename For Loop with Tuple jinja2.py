from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    colors = ("Red", "Green", "Blue")

    return render_template("index.html", colors=colors)

if __name__ == "__main__":
    app.run(debug=True)


<h1>Color List</h1>

{% for color in colors %}
    <h2>{{ color }}</h2>
{% endfor %}
