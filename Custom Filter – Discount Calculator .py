
from flask import Flask, render_template

app = Flask(__name__)

@app.template_filter("discount")
def discount(price):
    final_price = price - (price * 10 / 100)
    return round(final_price, 2)

@app.route("/")
def home():
    price = 1000

    return render_template("index.html", price=price)

if __name__ == "__main__":
    app.run(debug=True)



 <h1>Discount Calculator</h1>

    <p>Original Price: {{ price }}</p>

    <p>After Discount: {{ price | discount }}</p>
