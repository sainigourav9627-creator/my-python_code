{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

<h2>{{ student.values() | list }}</h2>
