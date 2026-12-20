{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

{% set removed = student.pop("city") %}

<h2>{{ student }}</h2>
<h2>{{ removed }}</h2>
