{% set is_login = false %}

{% if not is_login %}
    <h1>Please Login</h1>
{% else %}
    <h1>Welcome</h1>
{% endif %}
