{% set student = {
    "name": "Amit",
    "marks": 85
} %}

{% set _ = student.update({
    "city": "Meerut",
    "course": "Python"
}) %}

<h2>{{ student }}</h2>
