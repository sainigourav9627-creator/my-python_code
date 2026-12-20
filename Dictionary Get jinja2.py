{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

<h2>{{ student.get("name") }}</h2>
<h2>{{ student.get("marks") }}</h2>
<h2>{{ student.get("course", "Not Available") }}</h2>
