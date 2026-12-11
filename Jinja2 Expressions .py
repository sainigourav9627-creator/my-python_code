from flask import Flask, render_template

app = Flask(__name__)

@app.route("/result")
def result():

    return render_template(
        "result.html",
        marks=80
    )

app.run(debug=True)




templates/result.html





<h1>Marks: {{ marks }}</h1>

<h2>Total: {{ marks + 20 }}</h2>

<h2>Double: {{ marks * 2 }}</h2>

<h2>Pass: {{ marks >= 40 }}</h2>
