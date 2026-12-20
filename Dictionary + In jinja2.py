{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

{% if "name" in student %}
    <h2>Name Available</h2>
{% else %}
    <h2>Name Not Available</h2>
{% endif %}
