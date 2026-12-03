from flask import Flask, request

app = Flask(__name__)

@app.route("/home")
def home():
    return "Request Method: " + request.method

app.run(debug=True)
