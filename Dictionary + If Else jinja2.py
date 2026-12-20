{% set student = {
    "name": "Amit",
    "marks": 85
} %}

{% if student["marks"] >= 40 %}
    <h2>Pass</h2>
{% else %}
    <h2>Fail</h2>
{% endif %}
