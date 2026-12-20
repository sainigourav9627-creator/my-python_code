{% set ns = namespace(total=100) %}

{% set ns.total = ns.total + 50 %}
{% set ns.total = ns.total - 20 %}

<h2>{{ ns.total }}</h2>
