import pickle

tier_1_cities = [
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Chennai",
    "Kolkata",
    "Pune",
    "Ahmedabad"
]

tier_2_cities = [
    "Jaipur",
    "Lucknow",
    "Chandigarh",
    "Indore",
    "Bhopal",
    "Nagpur",
    "Surat",
    "Vadodara",
    "Coimbatore",
    "Kochi",
    "Visakhapatnam",
    "Patna",
    "Ranchi",
    "Kanpur",
    "Agra",
    "Nashik",
    "Faridabad",
    "Ghaziabad",
    "Aurangabad",
    "Mysore"
]

def load_model():
    with open('app/models/model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model
