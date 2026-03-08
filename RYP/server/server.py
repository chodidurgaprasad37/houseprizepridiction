from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import json
import numpy as np

app = Flask(__name__)
CORS(app)   # allow frontend requests

# load model
model = pickle.load(open("../model/house_price_model.pkl", "rb"))

# load columns
with open("../model/columns.json", "r") as f:
    data_columns = json.load(f)["data_columns"]


@app.route('/get_location_names')
def get_location_names():

    locations = [col for col in data_columns if "location_" in col]
    locations = [loc.replace("location_", "") for loc in locations]

    return jsonify({
        "locations": locations
    })


@app.route('/predict_home_price', methods=['POST'])
def predict_home_price():

    data = request.get_json()

    area = float(data['area'])
    rate = float(data['rate'])
    bhk = int(data['bhk'])
    location = "location_" + data['location']
    status = "building_status_" + data['status']

    x = np.zeros(len(data_columns))

    x[data_columns.index("area_insqft")] = area
    x[data_columns.index("rate_persqft")] = rate
    x[data_columns.index("bhk")] = bhk

    if location in data_columns:
        x[data_columns.index(location)] = 1

    if status in data_columns:
        x[data_columns.index(status)] = 1

    price = model.predict([x])[0]

    return jsonify({
        "estimated_price": round(price, 2)
    })


if __name__ == "__main__":
    app.run(debug=True)
