{% set ns = namespace(name="Amit", marks=85) %}

{% set ns.marks = 95 %}
{% set ns.name = "Rahul" %}

<h2>{{ ns.name }}</h2>
<h2>{{ ns.marks }}</h2>
