from flask import Flask, render_template

app = Flask(__name__)

@app.route("/home")
def home():

    return render_template(
        "home.html",
        name="Gourav",
        city="Sambhal"
    )

app.run(debug=True)




templates/home.html


<h1>Welcome {{ name }}</h1>

<h2>City: {{ city }}</h2>
