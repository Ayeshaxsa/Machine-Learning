import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

# Load data
df = pd.read_csv('Housing.csv')

# Convert yes/no to 1/0
binary_cols = [
    'mainroad', 'guestroom', 'basement',
    'prefarea', 'airconditioning', 'hotwaterheating'
]

for col in binary_cols:
    df[col] = df[col].map({'yes': 1, 'no': 0})

# Select features
features = ['area', 'bedrooms', 'bathrooms', 'airconditioning', 'stories', 'parking']
X = df[features]
y = df['price']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ model.pkl saved successfully")
