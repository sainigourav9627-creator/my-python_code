@app.route("/select")
def select_demo():
    marks = [45, 80, 65, 30, 90, 55]

    return render_template("select.html", marks=marks)


<h2>Greater than 60</h2>
{{ marks | select("gt", 60) | list }}

<h2>Less than 50</h2>
{{ marks | select("lt", 50) | list }}

<h2>Even Numbers</h2>
{{ marks | select("even") | list }}

<h2>Odd Numbers</h2>
{{ marks | select("odd") | list }}
