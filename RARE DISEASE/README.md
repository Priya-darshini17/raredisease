# Rare Disease Identification Assistant

A full-stack web application for identifying rare diseases based on symptoms using Machine Learning.

## Features
- **User Roles**: Patient and Doctor key workflows.
- **Disease Prediction**: Enter symptoms to get AI-powered predictions.
- **Visual Dashboard**: Track predictions and health stats.
- **Medical Report Upload**: Mock generic data extraction.
- **Disease Info**: Learn about various rare diseases.

## Tech Stack
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Backend**: Python Flask, SQLAlchemy, SQLite
- **ML**: Scikit-Learn (Random Forest)

## Installation

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize ML Model**
   Run the training script to generate the model and symptoms list:
   ```bash
   python ml/train_model.py
   ```

3. **Run the Application**
   ```bash
   python run.py
   ```

4. **Access the App**
   Open your browser and go to: `http://localhost:5000`

## Default Users
You can sign up as a new user.
- Select **Patient** role for symptom checking.
- Select **Doctor** role for patient oversight.

## Project Structure
- `backend/`: Flask application logic (routes, models).
- `ml/`: Machine learning training and prediction scripts.
- `templates/`: HTML templates.
- `static/`: Static assets.
