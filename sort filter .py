@app.route("/sort")
def sort_demo():

    students = [
        {"name": "Rahul", "marks": 80},
        {"name": "Amit", "marks": 45},
        {"name": "Ravi", "marks": 90},
        {"name": "Sunil", "marks": 55}
    ]

    names = ["Rahul", "amit", "Ravi", "sunil"]

    return render_template(
        "sort.html",
        students=students,
        names=names
    )




<h2>Normal Sort</h2>
{{ marks | sort | list }}

<h2>Reverse Sort</h2>
{{ marks | sort(reverse=true) | list }}

<h2>Sort by Marks</h2>
{{ students | sort(attribute="marks") | list }}

<h2>Sort by Name</h2>
{{ students | sort(attribute="name") | list }}

<h2>Case Sensitive Sort</h2>
{{ names | sort(case_sensitive=true) | list }}
