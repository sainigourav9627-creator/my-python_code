from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    students = ["Amit", "Rahul", "Anil"]

    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)


<h1>Student List</h1>

{% for student in students %}
    <h2>{{ student }} - {{ loop.revindex }}</h2>
{% endfor %}


