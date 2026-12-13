@app.route("/selectattr")
def selectattr_demo():

    students = [
        {"name": "Rahul", "marks": 80, "city": "Delhi"},
        {"name": "Amit", "marks": 45, "city": "Meerut"},
        {"name": "Ravi", "marks": 90, "city": "Delhi"},
        {"name": "Sunil", "marks": 55, "city": "Noida"}
    ]

    return render_template("selectattr.html", students=students)



<h2>Marks Greater than 60</h2>
{{ students | selectattr("marks", "gt", 60) | list }}

<h2>Marks Less than 50</h2>
{{ students | selectattr("marks", "lt", 50) | list }}

<h2>City Delhi</h2>
{{ students | selectattr("city", "equalto", "Delhi") | list }}

<h2>Marks Not Equal to 80</h2>
{{ students | selectattr("marks", "ne", 80) | list }}
