from flask import Flask, request, jsonify
app = Flask(__name__)
doner = []
@app.route("/")
def home():
       return "Blood doner is runnning"
@app.route("/register", methods=["POST"])
def register():
       data = request.json
       doner.append(data)
       return jsonify({"message": "Doner registered successfully", "data": data})
@app.route("/doners", methods = ["GET"])
def get_doners():
       return jsonify(doner)
if __name__ == "__main__":
       app.run(debug = True)