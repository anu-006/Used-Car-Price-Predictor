import streamlit as st
import pickle
import pandas as pd

# Load model and data
pipe = pickle.load(open('pipe.pkl', 'rb'))
data = pickle.load(open('data.pkl', 'rb'))

st.set_page_config(page_title="Car Price Predictor", page_icon="🚗")

st.title("Used Car Price Predictor")

# Inputs
km_driven = st.number_input("Enter kilometers driven")

owner = st.selectbox(
    "Select number of owners",
    data['Owner'].unique()
)

transmission = st.selectbox(
    "Select transmission type",
    data['Transmission'].unique()
)

insurance = st.selectbox(
    "Select insurance type",
    data['Insurance'].unique()
)

car_condition = st.number_input(
    "Car condition (0-5)",
    min_value=0,
    max_value=5
)

current_price = st.number_input(
    "Enter current price of car"
)

company = st.selectbox(
    "Select car company",
    data['company'].unique()
)


# remove NaN values and convert everything to string
clean_models = (
    data['model_name']
    .dropna()
    .astype(str)
)

# remove very short or broken names
# remove NaN values and convert everything to string
clean_models = (
    data['model_name']
    .dropna()
    .astype(str)
)

# remove very short or broken names
clean_models = (
    data['model_name']
    .dropna()
    .astype(str)
)
clean_models = (
    data['model_name']
    .dropna()
    .astype(str)
)

# remove very short or broken names




year = st.number_input(
    "Enter purchase year",
    min_value=1990,
    max_value=2026
)

fuel_type = st.selectbox(
    "Select fuel type",
    ["Petrol", "Diesel", "CNG", "LPG"]
)

# Helper Functions
def trans_check(trans):
    if trans in ['MANUAL', 'AUTOMATIC']:
        return trans
    else:
        return None

def func(model):
  if model=='Hyundaii10' or model=='Hyundaii20':
    return "Hyundai"
  elif model=='B':
    return 'BMW'
  else :
    return model
  
def check_insurance(value):
    if 'Expired' in value:
        return 0
    else:
        return 1


def rating(rate):
    if rate >= 3.0 and rate < 4.0:
        return "Average"
    elif rate >= 4.0 and rate < 5.0:
        return "Good"
    else:
        return "Excellent"


# Predict Button
if st.button("Predict Price"):

    try:

        transmission_checked = trans_check(transmission)

        if transmission_checked is None:
            st.error("Invalid transmission type")
            st.stop()

        insurance_checked = check_insurance(insurance)

        condition_rated = rating(car_condition)

        # One-hot encoding for fuel type
        Fuel1_Diesel = 1 if fuel_type == "Diesel" else 0
        Fuel1_Petrol = 1 if fuel_type == "Petrol" else 0
        Fuel1_CNG = 1 if fuel_type == "CNG" else 0
        Fuel1_LPG = 1 if fuel_type == "LPG" else 0

        # Create dataframe
        input_df = pd.DataFrame(
            [[company, model_name, year, km_driven, owner,
              transmission_checked, insurance_checked,
              condition_rated, current_price,
              Fuel1_Diesel, Fuel1_Petrol, Fuel1_CNG, Fuel1_LPG]],

            columns=[
                'company',
                'model_name',
                'year',
                'km_driven',
                'Owner',
                'Transmission',
                'Insurance',
                'Car_Condition',
                'Current_Price',
                'Fuel1_Diesel',
                'Fuel1_Petrol',
                'Fuel1_CNG',
                'Fuel1_LPG'
            ]
        )

        # Prediction
        price = pipe.predict(input_df)[0]

        st.success(f"Predicted Car Price: ₹{price:,.2f}")

    except Exception as e:
        st.error(f"Prediction failed: {str(e)}")
