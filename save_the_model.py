import joblib

# Save the trained model
joblib.dump(model, 'flight_fare_predictor.pkl')

# Load the model later
loaded_model = joblib.load('flight_fare_predictor.pkl')
