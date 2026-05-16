

from flask import Flask ,jsonify

app = Flask(__name__)

'''@app.route("/users")
def users():
    return jsonify({
        "name":"Ramya",
        "role":"Data Analyst"
    })

app.run(debug=True)'''

@app.route("/")
def home():
    return jsonify({
        "message":"Hello Flask"
    })

if __name__ =="__main__":
    app.run(debug=True)

# Request Handling-POST
from flask import request

data=request.get_json()
name=data["name"]

# Synchronous 
from flask import Flask
import time

app=Flask(__name__)

@app.route("/")
def home():
    time.sleep(5)     # server block for 5 seconds & others request may wait
    return "Hello"




