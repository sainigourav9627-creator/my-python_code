@app.route("/unique")
def unique_demo():

    students = ["Rahul", "Amit", "Rahul", "Ravi",
                "Amit", "Sunil", "Ravi"]

    return render_template("unique.html", students=students)





<h2>Original List</h2>
{{ students }}

<h2>Unique Values</h2>
{{ students | unique | list }}
