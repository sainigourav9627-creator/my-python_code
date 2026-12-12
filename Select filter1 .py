
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/students")
def students():

    marks = [35, 60, 80, 25, 90, 45]

    return render_template(
        "students.html",
        marks=marks
    )

if __name__ == "__main__":
    app.run(debug=True)




<!DOCTYPE html>
<html>
<head>
    <title>Select Filters</title>
</head>
<body>

    <h1>Jinja2 Select Filters</h1>

    <h2>1. Even</h2>
    {{ values | select("even") | list }}

    <h2>2. Odd</h2>
    {{ values | select("odd") | list }}

    <h2>3. Less Than (lt)</h2>
    {{ values | select("lt", 50) | list }}

    <h2>4. Greater Than (gt)</h2>
    {{ values | select("gt", 50) | list }}

</body>
</html>




