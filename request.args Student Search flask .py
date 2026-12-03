from flask import Flask, request

app = Flask(__name__)

@app.route("/student")
def student():
    name = request.args.get("name")
    return "Student Name: " + str(name)

app.run(debug=True)
