{% set ns = namespace(marks=85) %}

{% if ns.marks >= 40 %}
    <h2>Pass</h2>
{% else %}
    <h2>Fail</h2>
{% endif %}
