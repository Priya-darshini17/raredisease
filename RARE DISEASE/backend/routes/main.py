from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from backend.app import db
from backend.models import Prediction, User, MedicalReport
from ml.predictor import predict_rare_disease, get_all_symptoms
import json
import os
from werkzeug.utils import secure_filename

main = Blueprint('main', __name__)

@main.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('auth.login'))

@main.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == 'Doctor':
        # Stats for doctor
        total_patients = User.query.filter_by(role='Patient').count()
        total_predictions = Prediction.query.count()
        recent_predictions = Prediction.query.order_by(Prediction.date_posted.desc()).limit(5).all()
        return render_template('dashboard_doctor.html', 
                               total_patients=total_patients, 
                               total_predictions=total_predictions, 
                               recent_predictions=recent_predictions)
    else:
        # Stats for patient
        my_predictions = Prediction.query.filter_by(user_id=current_user.id).order_by(Prediction.date_posted.desc()).all()
        return render_template('dashboard_patient.html', predictions=my_predictions)

@main.route("/predict", methods=['GET', 'POST'])
@login_required
def predict():
    all_symptoms = get_all_symptoms()
    
    if request.method == 'POST':
        selected_symptoms = request.form.getlist('symptoms')
        if not selected_symptoms:
            flash('Please select at least one symptom.', 'warning')
            return redirect(url_for('main.predict'))
            
        result = predict_rare_disease(selected_symptoms)
        
        if "error" in result:
             flash('Prediction model error.', 'danger')
             return redirect(url_for('main.predict'))
             
        # Save prediction
        prediction = Prediction(
            symptoms=json.dumps(selected_symptoms),
            disease=result['disease'],
            confidence=result['confidence'],
            stage=result['stage'],
            author=current_user
        )
        db.session.add(prediction)
        db.session.commit()
        
        return render_template('result.html', result=result, symptoms=selected_symptoms)
        
    return render_template('predict.html', all_symptoms=all_symptoms)

@main.route("/upload_report", methods=['GET', 'POST'])
@login_required
def upload_report():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part', 'danger')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            flash('No selected file', 'danger')
            return redirect(request.url)
            
        if file:
            filename = secure_filename(file.filename)
            # Ensure upload folder exists
            upload_folder = os.path.join(os.path.abspath(os.path.dirname(__file__)), '../../static/uploads')
            if not os.path.exists(upload_folder):
                os.makedirs(upload_folder)
                
            file_path = os.path.join(upload_folder, filename)
            file.save(file_path)
            
            # Mock OCR
            extracted_text = "MOCK DATA EXTRACTED: Patient shows signs of fatigue and joint pain."
            
            report = MedicalReport(filename=filename, file_path=f"uploads/{filename}", extracted_data=extracted_text, owner=current_user)
            db.session.add(report)
            db.session.commit()
            
            flash('File uploaded successfully. Data extracted.', 'success')
            return redirect(url_for('main.dashboard'))
            
    return render_template('upload.html')

@main.route("/disease_info")
def disease_info():
    # Hardcoded list for demo
    diseases = [
        {"name": "Kawasaki Disease", "description": "A condition that causes inflammation in the walls of some blood vessels in the body.", "treatment": "Intravenous immunoglobulin (IVIG) and aspirin."},
        {"name": "Progeria", "description": "A progressive genetic disorder that causes children to age rapidly.", "treatment": "Regular monitoring for cardiovascular disease."},
        {"name": "Fibrodysplasia Ossificans Progressiva", "description": "Muscle tissue and connective tissue are gradually replaced by bone.", "treatment": "No cure, management of symptoms."},
        {"name": "Paraneoplastic Pemphigus", "description": "Autoimmune blistering disease.", "treatment": "Corticosteroids, immunosuppressants."}
    ]
    return render_template('disease_info.html', diseases=diseases)

@main.route("/profile")
@login_required
def profile():
    return render_template('profile.html')
