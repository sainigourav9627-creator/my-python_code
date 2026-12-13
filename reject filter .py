@app.route("/reject")
def reject_demo():
    marks = [45, 80, 65, 30, 90, 55]

    return render_template("reject.html", marks=marks)



<h2>Not Greater than 60</h2>
{{ marks | reject("gt", 60) | list }}

<h2>Not Less than 50</h2>
{{ marks | reject("lt", 50) | list }}

<h2>Not Even</h2>
{{ marks | reject("even") | list }}

<h2>Not Odd</h2>
{{ marks | reject("odd") | list }}
