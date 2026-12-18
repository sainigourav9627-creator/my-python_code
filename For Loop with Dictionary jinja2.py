from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    employee = {
        "name": "Amit",
        "age": 25,
        "city": "Delhi"
    }

    return render_template("index.html", employee=employee)

if __name__ == "__main__":
    app.run(debug=True)


<h1>Employee Details</h1>

{% for key, value in employee.items() %}
    <h2>{{ key }} : {{ value }}</h2>
{% endfor %}
