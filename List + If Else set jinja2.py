{% set courses = ["Python", "Flask", "Jinja2"] %}

{% if courses %}
    <h1>Courses Available</h1>
{% else %}
    <h1>Not Available</h1>
{% endif %}
