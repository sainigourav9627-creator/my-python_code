from flask import Flask, render_template

app = Flask(__name__)

app.jinja_env.add_extension("jinja2.ext.loopcontrols")

@app.route("/")
def home():

    students = {
        "Class 10": [
            {"name": "Amit", "marks": 80},
            {"name": "Rahul", "marks": 30}
        ],
        "Class 12": [
            {"name": "Anil", "marks": 60},
            {"name": "Sumit", "marks": 90}
        ]
    }

    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)


{% for class_name, student_list in students.items() %}

    <h2>{{ class_name }}</h2>

    {% for student in student_list %}

        {% if student.marks < 40 %}
            {% continue %}

        {% elif student.marks >= 75 %}
            <h3>{{ student.name }} - Excellent</h3>

        {% else %}
            <h3>{{ student.name }} - Pass</h3>
        {% endif %}

    {% endfor %}

{% endfor %}
