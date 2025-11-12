from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/press/<key>", methods=["POST"])
def press(key):
    os.system(f"xdotool key {key}")
    return "ok"
    
@app.route("/", methods=["GET"])
def home:
    return render_template("controller.html")

app.run(host="0.0.0.0", port=5000)
