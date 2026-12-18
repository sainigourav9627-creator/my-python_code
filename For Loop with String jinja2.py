from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    message = "PYTHON"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)


<h1>String Characters</h1>

{% for letter in message %}
    <h2>{{ letter }}</h2>
{% endfor %}
