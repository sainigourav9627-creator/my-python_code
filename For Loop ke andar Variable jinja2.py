{% for course in ["Python", "Flask", "Jinja2"] %}

    {% set name = course %}

    <h2>{{ name }}</h2>

{% endfor %}
