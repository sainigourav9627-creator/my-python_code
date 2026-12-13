@app.route("/reverse")
def reverse_demo():

    students = ["Rahul", "Amit", "Ravi", "Sunil"]

    return render_template("reverse.html", students=students)




<h2>Original List</h2>
{{ students }}

<h2>Reverse List</h2>
{{ students | reverse | list }}
