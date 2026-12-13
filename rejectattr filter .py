@app.route("/rejectattr")
def rejectattr_demo():

    students = [
        {"name": "Rahul", "marks": 80, "city": "Delhi"},
        {"name": "Amit", "marks": 45, "city": "Meerut"},
        {"name": "Ravi", "marks": 90, "city": "Delhi"},
        {"name": "Sunil", "marks": 55, "city": "Noida"}
    ]

    return render_template("rejectattr.html", students=students)


<h2>Marks Not Greater than 60</h2>
{{ students | rejectattr("marks", "gt", 60) | list }}

<h2>Marks Not Less than 50</h2>
{{ students | rejectattr("marks", "lt", 50) | list }}

<h2>City Not Delhi</h2>
{{ students | rejectattr("city", "equalto", "Delhi") | list }}

<h2>Marks Equal to 80</h2>
{{ students | rejectattr("marks", "ne", 80) | list }}
