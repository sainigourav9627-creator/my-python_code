{% set courses = ["Python", "Flask", "Python", "Jinja2"] %}

<h2>Original: {{ courses }}</h2>

<!-- Filters -->
<h2>Sort: {{ courses | sort }}</h2>
<h2>Reverse: {{ courses | reverse | list }}</h2>
<h2>Length: {{ courses | length }}</h2>

<!-- List Methods -->
<h2>Count Python: {{ courses.count("Python") }}</h2>
<h2>Index Flask: {{ courses.index("Flask") }}</h2>

{% set _ = courses.append("Django") %}
<h2>Append: {{ courses }}</h2>

{% set _ = courses.remove("Flask") %}
<h2>Remove: {{ courses }}</h2>

{% set _ = courses.pop(1) %}
<h2>Pop: {{ courses }}</h2>

{% set _ = courses.insert(1, "HTML") %}
<h2>Insert: {{ courses }}</h2>

{% set new_courses = courses.copy() %}
<h2>Copy: {{ new_courses }}</h2>

{% set _ = courses.extend(["CSS", "JavaScript"]) %}
<h2>Extend: {{ courses }}</h2>

{% set _ = courses.clear() %}
<h2>Clear: {{ courses }}</h2>
