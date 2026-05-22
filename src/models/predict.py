"""
Prediction Module - Connects OSINT data to ML model
"""

import pandas as pd
import joblib
import os

class FakeAccountPredictor:
    def __init__(self):
        """Load the trained model"""
        self.model = None
        self.feature_columns = None
        self._load_model()
    
    def _load_model(self):
        """Load model from saved files"""
        model_path = 'models_saved/fake_account_model.pkl'
        features_path = 'models_saved/feature_columns.pkl'
        
        if os.path.exists(model_path) and os.path.exists(features_path):
            self.model = joblib.load(model_path)
            self.feature_columns = joblib.load(features_path)
            print("✅ Model loaded successfully")
            return True
        else:
            print("❌ Model not found. Run train_model.py first")
            return False
    
    def prepare_features(self, profile_data):
        """
        Convert scraped profile data to model features
        Matches the format your model expects
        """
        features = {
            'profile pic': profile_data.get('has_profile_pic', 0),
            'nums/length username': profile_data.get('username_has_numbers', 0) / max(len(profile_data.get('username', '')), 1),
            'fullname words': len(profile_data.get('full_name', '').split()),
            'nums/length fullname': 0,  # Default if not available
            'name==username': 1 if profile_data.get('username', '').lower() == profile_data.get('full_name', '').lower() else 0,
            'description length': profile_data.get('bio_length', 0),
            'external URL': profile_data.get('has_external_url', 0),
            'private': profile_data.get('is_private', 0),
            '#posts': profile_data.get('posts', 0),
            '#followers': profile_data.get('followers', 0),
            '#follows': profile_data.get('following', 0)
        }
        return features
    
    def predict(self, profile_data):
        """
        Make prediction from profile data
        """
        if self.model is None:
            return {'error': 'Model not loaded'}
        
        # Prepare features
        features = self.prepare_features(profile_data)
        
        # Create DataFrame
        df = pd.DataFrame([features])
        
        # Ensure columns match training
        df = df[self.feature_columns]
        
        # Predict
        prediction = self.model.predict(df)[0]
        probabilities = self.model.predict_proba(df)[0]
        
        return {
            'verdict': 'FAKE' if prediction == 1 else 'REAL',
            'risk_score': int(probabilities[1] * 100),
            'confidence': round(max(probabilities) * 100, 1),
            'prob_real': round(probabilities[0], 3),
            'prob_fake': round(probabilities[1], 3)
        }