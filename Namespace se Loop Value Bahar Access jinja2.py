{% set ns = namespace(name="") %}

{% for course in ["Python", "Flask", "Jinja2"] %}

    {% set ns.name = course %}

{% endfor %}

<h2>{{ ns.name }}</h2>
