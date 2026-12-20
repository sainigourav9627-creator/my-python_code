{% set student = {
    "name": "Amit",
    "marks": 85
} %}

{% set _ = student.update({"city": "Meerut"}) %}

<h2>{{ student }}</h2>
