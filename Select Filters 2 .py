from flask import Flask, render_template

app = Flask(__name__)

@app.route("/students")
def students():

    values = [
        "Amit",
        "Rahul",
        80,
        90,
        {"name": "Sunil"},
        ["Python", "Flask"],
        None
    ]

    return render_template("students.html", values=values)

if __name__ == "__main__":
    app.run(debug=True)




<!DOCTYPE html>
<html>
<head>
    <title>Jinja2 Select Filters</title>
</head>
<body>

    <h1>Jinja2 Select Filters Practice</h1>

    <h2>1. Defined</h2>
    {{ values | select("defined") | list }}

    <h2>2. Undefined</h2>
    {{ values | select("undefined") | list }}

    <h2>3. String</h2>
    {{ values | select("string") | list }}

    <h2>4. Number</h2>
    {{ values | select("number") | list }}

    <h2>5. Mapping</h2>
    {{ values | select("mapping") | list }}

    <h2>6. Sequence</h2>
    {{ values | select("sequence") | list }}

    <h2>7. Iterable</h2>
    {{ values | select("iterable") | list }}

    <h2>8. None</h2>
    {{ values | select("none") | list }}

    <h2>9. In</h2>
    {{ values | select("in", ["Amit", "Rahul"]) | list }}

</body>
</html>
