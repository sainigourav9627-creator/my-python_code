from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():

    students = {
        "Class 10": ["Amit", "Rahul"],
        "Class 12": ["Anil", "Sumit"]
    }

    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)


<h1>Student List</h1>

{% for class_name, student_list in students.items() %}

    <h2>{{ class_name }}</h2>

    {% for student in student_list %}
        <h3>{{ student }}</h3>
    {% endfor %}

{% endfor %}
