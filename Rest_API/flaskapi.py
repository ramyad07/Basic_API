

from flask import Flask ,jsonify

app = Flask(__name__)

@app.route("/users")
def users():
    return jsonify({
        "name":"Ramya",
        "role":"Data Analyst"
    })

app.run(debug=True)


