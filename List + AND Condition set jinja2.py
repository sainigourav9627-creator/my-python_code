{% set courses = ["Python", "Flask", "Jinja2"] %}

{% if "Flask" in courses and "Python" in courses %}
    <h1>Both Courses Available</h1>
{% else %}
    <h1>Not Available</h1>
{% endif %}
