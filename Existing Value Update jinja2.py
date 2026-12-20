{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

{% set _ = student.update({"marks": 95}) %}

<h2>{{ student }}</h2>
