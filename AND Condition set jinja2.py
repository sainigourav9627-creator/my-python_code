{% set age = 25 %}
{% set marks = 80 %}

{% if age >= 18 and marks >= 40 %}
    <h1>Eligible</h1>
{% else %}
    <h1>Not Eligible</h1>
{% endif %}
