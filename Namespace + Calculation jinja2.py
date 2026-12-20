{% set ns = namespace(total=0) %}

{% set ns.total = 50 + 30 + 20 %}

<h2>Total Marks: {{ ns.total }}</h2>
