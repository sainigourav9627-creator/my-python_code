{% set student = {
    "name": "Amit",
    "marks": 85,
    "city": "Meerut"
} %}

{% if "course" not in student %}
    <h2>Course Not Available</h2>
{% else %}
    <h2>Course Available</h2>
{% endif %}
