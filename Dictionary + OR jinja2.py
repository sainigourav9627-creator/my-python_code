{% set student = {
    "name": "Amit",
    "marks": 35,
    "city": "Meerut"
} %}

{% if student["marks"] >= 40 or student["city"] == "Meerut" %}
    <h2>Eligible</h2>
{% else %}
    <h2>Not Eligible</h2>
{% endif %}
