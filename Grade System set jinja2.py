{% set marks = 85 %}

{% if marks >= 90 %}
    <h1>Grade A</h1>
{% elif marks >= 70 %}
    <h1>Grade B</h1>
{% elif marks >= 40 %}
    <h1>Grade C</h1>
{% else %}
    <h1>Fail</h1>
{% endif %}
