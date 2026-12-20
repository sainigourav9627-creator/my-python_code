{% set ns = namespace(courses=["Python", "Flask"]) %}

{% set _ = ns.courses.append("Django") %}

<h2>{{ ns.courses }}</h2>
