🚗 Vehicle Carbon Emission Prediction

Predict vehicle carbon emissions using machine learning (Linear Regression) with an interactive Streamlit application and comprehensive Exploratory Data Analysis (EDA) to understand data insights.

📌 Project Overview

This project aims to predict the carbon emissions (e.g., CO₂) of vehicles based on their specifications (like engine size, cylinders, fuel consumption, etc.) using a Linear Regression model. It includes:

Exploratory Data Analysis (EDA) to understand and visualize relationships in the data.

Machine Learning Model built with Linear Regression.

Streamlit Web App to interactively make predictions and visualize results.

This project helps analyze how vehicle features influence emissions and provides a simple UI to forecast emissions based on user input. 
GitHub
+1

🧠 Features

📊 Exploratory Data Analysis (EDA):

Data cleaning (handling missing values & outliers).

Visualizations (scatter plots, correlation heatmap, feature distributions).

Insight into feature-target relationships.

🤖 Linear Regression Model:

Trained using scikit-learn.

Evaluated with metrics like R², MAE, RMSE.

Shows model performance and prediction accuracy.

🌐 Interactive Streamlit App:

Users input car features.

Real-time prediction of carbon emissions.

Visual feedback and model explanations.

🧾 Getting Started
🛠 Prerequisites

Install the necessary Python libraries:

pip install -r requirements.txt


Typical requirements include:

pandas

numpy

scikit-learn

matplotlib

seaborn

streamlit

📁 Project Structure
├── data/
│   └── vehicle_emissions.csv      # Dataset
├── notebooks/
│   └── eda.ipynb                  # EDA notebook
├── models/
│   └── linear_regression.pkl      # Saved model
├── app.py                         # Streamlit app
├── requirements.txt
├── README.md
└── utils.py                       # Helper functions (optional)

🕵️ Exploratory Data Analysis (EDA)

EDA helps you understand:

Dataset overview: shape, data types, missing values.

Feature correlations: which vehicle features affect emissions the most.

Distribution plots: how variables are spread across values.

Examples of EDA visualizations:

import seaborn as sns
import matplotlib.pyplot as plt

sns.scatterplot(x="EngineSize", y="CO2Emissions", data=df)
plt.show()


These steps help identify patterns before modeling. 
Project Gurukul

🧪 Model Training & Evaluation

You’ll:

Split the dataset into training and testing sets.

Fit a Linear Regression model:

from sklearn.linear_model import LinearRegression
model = LinearRegression()


Evaluate model performance:

R² Score

Mean Absolute Error (MAE)

Root Mean Squared Error (RMSE)

Print evaluation results:

print("R2:", r2_score(y_test, y_pred))

🚀 Run the Streamlit App

To launch the interactive app:

streamlit run app.py


Once the app opens in your browser, you can enter vehicle specs to get predicted emissions — ideal for demos or user-friendly ML interfaces.

📊 Example Output

The app displays:

Input sliders/forms for features.

Predicted emission values.

Graphs to visualize input vs predicted emissions.

📝 Credits

Data sourced from standard vehicle CO₂ emissions datasets and adapted for this machine learning project. Multiple open-source examples use similar setups for vehicle emissions prediction — combining EDA, modeling, and deployment. 
GitHub

📌 License

This project is open-source — feel free to reuse or build upon it for your own learning or research.
