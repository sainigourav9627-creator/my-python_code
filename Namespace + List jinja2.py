{% set ns = namespace(courses=["Python", "Flask", "Jinja2"]) %}

<h2>{{ ns.courses }}</h2>
<h2>{{ ns.courses[0] }}</h2>
<h2>{{ ns.courses[1] }}</h2>
