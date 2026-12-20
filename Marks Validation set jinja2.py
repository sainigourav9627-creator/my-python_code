{% set marks = 120 %}

{% if marks >= 40 and marks <= 100 %}
    <h1>Valid Marks</h1>
{% else %}
    <h1>Invalid Marks</h1>
{% endif %}
