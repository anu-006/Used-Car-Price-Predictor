import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
df = pd.read_csv("car data.csv")

# Basic cleaning
df.drop_duplicates(inplace=True)

# Create model_name from name column
df['model_name'] = df['name'].apply(lambda x: x.split()[1] if len(x.split()) > 1 else x)

# Create company column
df['company'] = df['name'].apply(lambda x: x.split()[0])

# Drop original name column
df.drop(columns=['name'], inplace=True)

# Features and target
X = df.drop(columns=['selling_price'])
y = df['selling_price']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Columns to encode
categorical_features = ['company', 'model_name', 'fuel', 'seller_type', 'transmission']

# Column transformer
column_transformer = ColumnTransformer(
    transformers=[
        ('onehot', OneHotEncoder(handle_unknown='ignore'), categorical_features)
    ],
    remainder='passthrough'
)

# Pipeline
pipe = Pipeline([
    ('preprocessor', column_transformer),
    ('model', LinearRegression())
])

# Train model
pipe.fit(X_train, y_train)

# Save pipeline
pickle.dump(pipe, open('pipe.pkl', 'wb'))

# Save data for Streamlit dropdowns
pickle.dump(df, open('data.pkl', 'wb'))

print("Model training complete. pipe.pkl and data.pkl created.")