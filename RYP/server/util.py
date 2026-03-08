import pickle
import json
import numpy as np

with open("../model/columns.json", "r") as f:
    data_columns = json.load(f)['data_columns']

model = pickle.load(open("../model/house_price_model.pkl", "rb"))


def get_location_names():
    return data_columns[3:]


def get_estimated_price(location, bhk, area):

    x = np.zeros(len(data_columns))

    x[0] = area
    x[1] = bhk

    if location in data_columns:
        loc_index = data_columns.index(location)
        x[loc_index] = 1

    return round(model.predict([x])[0], 2)
