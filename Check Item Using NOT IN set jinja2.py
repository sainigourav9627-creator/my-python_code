{% set courses = ["Python", "Flask", "Jinja2"] %}

{% if "Java" not in courses %}
    <h1>Java Not Available</h1>
{% else %}
    <h1>Java Available</h1>
{% endif %}
