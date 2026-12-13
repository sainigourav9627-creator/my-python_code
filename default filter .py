@app.route("/default")
def default_demo():

    name = None

    return render_template("default.html", name=name)



<h2>Normal Default</h2>
{{ name | default("Guest") }}

<h2>Default with True</h2>
{{ name | default("Guest", true) }}
