import pandas as pd
import numpy as np
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Define diseases and their characteristic symptoms (simplified for demo)
DISEASES = {
    "Kawasaki Disease": ["fever", "rash", "swollen_lymph_nodes", "red_eyes", "red_tongue"],
    "Progeria": ["hair_loss", "aged_skin", "joint_stiffness", "slow_growth", "small_face"],
    "Fibrodysplasia Ossificans Progressiva": ["bone_growth_in_muscles", "joint_stiffness", "toe_deformity", "restricted_movement"],
    "Paraneoplastic Pemphigus": ["mouth_sores", "skin_blisters", "lung_problems", "redness"],
    "Gaucher Disease": ["enlarged_liver", "enlarged_spleen", "anemia", "fatigue", "bone_pain"],
    "Fabry Disease": ["pain_in_hands", "dark_spots_on_skin", "decreased_sweating", "cloudy_cornea"]
}

ALL_SYMPTOMS = sorted(list(set([s for symptoms in DISEASES.values() for s in symptoms])))

def generate_synthetic_data(num_samples=500):
    data = []
    labels = []
    
    for _ in range(num_samples):
        disease_name = np.random.choice(list(DISEASES.keys()))
        disease_symptoms = DISEASES[disease_name]
        
        # Create a feature vector
        sample = {s: 0 for s in ALL_SYMPTOMS}
        
        # Add characteristic symptoms
        for sym in disease_symptoms:
            # 80-100% chance to have the core symptom
            if np.random.random() > 0.1:
                sample[sym] = 1
                
        # Add some random noise (other symptoms)
        for sym in ALL_SYMPTOMS:
            if sym not in disease_symptoms and np.random.random() > 0.95:
                sample[sym] = 1
                
        data.append(list(sample.values()))
        labels.append(disease_name)
        
    return np.array(data), np.array(labels)

def train():
    print("Generating synthetic data...")
    X, y = generate_synthetic_data()
    
    print(f"Training on {len(X)} samples with {len(ALL_SYMPTOMS)} features.")
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    print(f"Model Accuracy: {accuracy_score(y_test, y_pred):.2f}")
    
    # Save model and symptom list
    with open('ml/model.pkl', 'wb') as f:
        pickle.dump(clf, f)
        
    with open('ml/symptoms.pkl', 'wb') as f:
        pickle.dump(ALL_SYMPTOMS, f)
        
    print("Model and symptoms saved to ml/ folder.")

if __name__ == "__main__":
    train()
