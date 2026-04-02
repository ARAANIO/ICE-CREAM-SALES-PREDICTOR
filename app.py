from flask import Flask, request, render_template
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Get temperature from form
    temperature = float(request.form['temperature'])
    
    # Make prediction
    prediction = model.predict(np.array([[temperature]]))[0]
    
    # Round to 2 decimal places
    prediction = round(prediction, 2)
    
    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)