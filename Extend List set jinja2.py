{% set courses = ["Python", "Flask"] %}
{% set extra = ["Django", "Jinja2"] %}

{% set _ = courses.extend(extra) %}

<h1>{{ courses }}</h1>
