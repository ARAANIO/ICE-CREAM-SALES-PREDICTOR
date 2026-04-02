# Ice Cream Sales Prediction Web Application

A simple Flask web application that predicts ice cream sales based on temperature using Linear Regression.

## Features

- Predict ice cream sales based on temperature input
- Simple and clean web interface
- Built with Flask and scikit-learn

## Installation

1. Clone or download the project files.

2. Install the required packages:

   ```
   pip install -r requirements.txt
   ```

3. Train the model (if not already done):

   ```
   python model.py
   ```

   This will generate `model.pkl`.

4. Run the Flask application:

   ```
   python app.py
   ```

5. Open your web browser and go to `http://127.0.0.1:5000/`

## Usage

1. Enter the temperature in °F in the input field.
2. Click the "Predict Sales" button.
3. The predicted number of ice creams sold will be displayed.

## Project Structure

```
ice cream sales/
│
├── app.py                # Flask application
├── model.py              # Model training script
├── ice-cream.csv         # Dataset
├── model.pkl             # Trained model (generated)
├── requirements.txt      # Python dependencies
│
├── templates/
│   └── index.html        # Web interface
│
└── static/
    └── style.css         # CSS styling
```

## Model Details

- Algorithm: Linear Regression
- Feature: Temperature
- Target: Ice Creams Sold
- Evaluation: MSE and R² Score

## Technologies Used

- Python
- Flask
- scikit-learn
- Pandas
- NumPy
- HTML/CSS
