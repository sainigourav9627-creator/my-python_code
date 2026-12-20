{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

{% if student["marks"] >= 40 and student["city"] == "Meerut" %}
    <h2>Eligible</h2>
{% else %}
    <h2>Not Eligible</h2>
{% endif %}
