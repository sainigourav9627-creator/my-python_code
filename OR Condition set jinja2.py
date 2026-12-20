{% set course = "Python" %}
{% set skill = "Flask" %}

{% if course == "Python" or skill == "Flask" %}
    <h1>Available</h1>
{% else %}
    <h1>Not Available</h1>
{% endif %}
