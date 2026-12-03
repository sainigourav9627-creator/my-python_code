from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/employee", methods=["GET", "POST"])
def employee():
    if request.method == "POST":
        name = request.form.get("name")
        return "Employee Name: " + name

    return render_template("employee.html")

app.run(debug=True)
