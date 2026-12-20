{% set courses = ["Python", "Flask", "Jinja2"] %}

{% set new_courses = courses.copy() %}
{% set _ = new_courses.append("Django") %}
{% set _ = new_courses.remove("Flask") %}

<h1>Original: {{ courses }}</h1>
<h1>Copy: {{ new_courses }}</h1>
