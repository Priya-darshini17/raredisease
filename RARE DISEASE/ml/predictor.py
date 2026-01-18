import pickle
import numpy as np
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')
SYMPTOMS_PATH = os.path.join(os.path.dirname(__file__), 'symptoms.pkl')

_model = None
_symptoms = None

def load_artifacts():
    global _model, _symptoms
    if _model is None:
        if os.path.exists(MODEL_PATH):
            with open(MODEL_PATH, 'rb') as f:
                _model = pickle.load(f)
        else:
            print("Model not found. Please run train_model.py")
            
    if _symptoms is None:
        if os.path.exists(SYMPTOMS_PATH):
            with open(SYMPTOMS_PATH, 'rb') as f:
                _symptoms = pickle.load(f)

def predict_rare_disease(selected_symptoms):
    """
    Args:
        selected_symptoms: List of strings (symptom names)
    Returns:
        dict: {disease, confidence, stage}
    """
    load_artifacts()
    
    if not _model or not _symptoms:
        return {"error": "Model not loaded"}
    
    # Create feature vector
    input_vector = [0] * len(_symptoms)
    for s in selected_symptoms:
        if s in _symptoms:
            index = _symptoms.index(s)
            input_vector[index] = 1
            
    # Predict
    probas = _model.predict_proba([input_vector])[0]
    best_idx = np.argmax(probas)
    predicted_disease = _model.classes_[best_idx]
    confidence = probas[best_idx] * 100
    
    # Basic logic for stage based on confidence/number of symptoms
    # This is mock logic for the requirement
    stage = "Early"
    if confidence > 80:
        stage = "Severe"
    elif confidence > 50:
        stage = "Moderate"
        
    return {
        "disease": str(predicted_disease),
        "confidence": float(round(confidence, 2)),
        "stage": str(stage),
        "all_probs": {str(cls): float(round(prob*100, 1)) for cls, prob in zip(_model.classes_, probas) if prob > 0.05}
    }

def get_all_symptoms():
    load_artifacts()
    return _symptoms if _symptoms else []
