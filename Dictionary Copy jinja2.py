{% set student = {
    "name": "Amit",
    "marks": 85
} %}

{% set new_student = student.copy() %}

<h2>{{ new_student }}</h2>
