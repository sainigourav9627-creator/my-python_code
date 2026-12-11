from flask import Flask, render_template

app = Flask(__name__)

@app.route("/filters")
def filters():

    return render_template(
        "filters.html",
        name="gourav kumar",
        city="  sambhal  ",
        marks=85.678,
        students=["Amit", "Rahul", "Sumit"]
    )

app.run(debug=True)



templates/filters.html





<h2>{{ name | upper }}</h2>

<h2>{{ name | lower }}</h2>

<h2>{{ name | title }}</h2>

<h2>{{ name | capitalize }}</h2>

<h2>{{ name | length }}</h2>

<h2>{{ name | replace("gourav", "Amit") }}</h2>

<h2>{{ city | trim }}</h2>

<h2>{{ students | join(", ") }}</h2>

<h2>{{ students | first }}</h2>

<h2>{{ students | last }}</h2>

<h2>{{ students | reverse | list }}</h2>

<h2>{{ students | sort }}</h2>

<h2>{{ -50 | abs }}</h2>

<h2>{{ 85.678 | round(2) }}</h2>

<h2>{{ "25" | int }}</h2>

<h2>{{ "25.5" | float }}</h2>

<h2>{{ 100 | string }}</h2>

<h2>{{ "Python" | list }}</h2>

<h2>{{ unknown | default("Guest") }}</h2>
