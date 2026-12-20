{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

{% set _ = student.clear() %}

<h2>{{ student }}</h2>
