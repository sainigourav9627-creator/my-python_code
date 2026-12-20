{% set courses = ["Python", "Flask", "Jinja2"] %}

{% if "Python" in courses %}
    <h1>Python Available</h1>
{% else %}
    <h1>Not Available</h1>
{% endif %}
