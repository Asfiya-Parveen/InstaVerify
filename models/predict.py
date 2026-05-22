"""
Prediction Module
"""

import pandas as pd
import joblib
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class FakeAccountPredictor:
    def __init__(self):
        """Load the trained model"""
        self.model = None
        self.feature_columns = None
        self.load_model()
    
    def load_model(self):
        """Load model and feature columns"""
        model_path = 'models_saved/fake_account_model.pkl'
        features_path = 'models_saved/feature_columns.pkl'
        
        if os.path.exists(model_path) and os.path.exists(features_path):
            self.model = joblib.load(model_path)
            self.feature_columns = joblib.load(features_path)
            print("✅ Model loaded successfully")
            return True
        else:
            print("❌ Model not found. Please run train_model.py first")
            return False
    
    def predict_from_features(self, features_dict):
        """
        Make prediction from features dictionary
        
        Features should match your column names:
        - profile pic
        - nums/length username
        - fullname words
        - nums/length fullname
        - name==username
        - description length
        - external URL
        - private
        - #posts
        - #followers
        - #follows
        """
        if self.model is None:
            return {'error': 'Model not loaded'}
        
        # Create DataFrame with exact column names
        # Map your dictionary keys to actual column names
        column_mapping = {
            'profile_pic': 'profile pic',
            'nums_length_username': 'nums/length username',
            'fullname_words': 'fullname words',
            'nums_length_fullname': 'nums/length fullname',
            'name_equals_username': 'name==username',
            'description_length': 'description length',
            'external_url': 'external URL',
            'private': 'private',
            'posts': '#posts',
            'followers': '#followers',
            'follows': '#follows'
        }
        
        # Prepare row with correct column names
        row = {}
        for key, value in features_dict.items():
            if key in column_mapping:
                row[column_mapping[key]] = value
        
        # Ensure all required columns exist
        for col in self.feature_columns:
            if col not in row:
                row[col] = 0
        
        # Create DataFrame
        df = pd.DataFrame([row])
        
        # Ensure columns are in correct order
        df = df[self.feature_columns]
        
        # Make prediction
        prediction = self.model.predict(df)[0]
        probabilities = self.model.predict_proba(df)[0]
        
        return {
            'prediction': int(prediction),
            'verdict': 'FAKE' if prediction == 1 else 'REAL',
            'risk_score': int(probabilities[1] * 100),
            'confidence': round(max(probabilities) * 100, 1),
            'prob_real': round(probabilities[0], 3),
            'prob_fake': round(probabilities[1], 3)
        }

# For testing
if __name__ == "__main__":
    predictor = FakeAccountPredictor()
    
    if predictor.model:
        # Test with a sample profile (looks like a fake account pattern)
        test_features = {
            'profile_pic': 0,
            'nums_length_username': 0.5,
            'fullname_words': 1,
            'nums_length_fullname': 0,
            'name_equals_username': 0,
            'description_length': 0,
            'external_url': 0,
            'private': 0,
            'posts': 0,
            'followers': 10,
            'follows': 500
        }
        
        result = predictor.predict_from_features(test_features)
        print("\n📊 Test Prediction:")
        print(f"   Verdict: {result['verdict']}")
        print(f"   Risk Score: {result['risk_score']}%")
        print(f"   Confidence: {result['confidence']}%")