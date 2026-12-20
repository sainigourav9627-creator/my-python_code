{% set student = {
    "name": "Amit",
    "marks": 35,
    "city": "Meerut"
} %}

{% if not student["marks"] >= 40 %}
    <h2>Fail</h2>
{% else %}
    <h2>Pass</h2>
{% endif %}
