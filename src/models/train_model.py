"""
Model Training Module
Instagram Fake Account Detector
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os

def load_and_prepare_data():
    """
    Load dataset and prepare features/target
    """
    print("📂 Loading dataset...")
    
    # Load combined dataset
    combined_path = 'data/processed/cleaned_dataset.csv'
    
    if not os.path.exists(combined_path):
        print("❌ Combined dataset not found!")
        print("   Please run notebooks/01_data_exploration.py first")
        return None, None, None
    
    df = pd.read_csv(combined_path)
    
    print(f"\n📊 Dataset shape: {df.shape}")
    print(f"\n📋 Columns:")
    for col in df.columns:
        print(f"   - {col}")
    
    # Separate features and target
    feature_columns = [col for col in df.columns if col != 'fake']
    target_column = 'fake'
    
    X = df[feature_columns]
    y = df[target_column]
    
    # Calculate fake percentage correctly
    fake_count = sum(y)
    total_count = len(y)
    fake_percentage = (fake_count / total_count) * 100
    
    print(f"\n✅ Features: {len(feature_columns)} columns")
    print(f"✅ Target column: '{target_column}'")
    print(f"✅ Samples: {len(X)}")
    print(f"✅ Fake accounts (1): {fake_count} ({fake_percentage:.1f}%)")
    print(f"✅ Real accounts (0): {total_count - fake_count} ({100 - fake_percentage:.1f}%)")
    
    return X, y, feature_columns

def train_random_forest(X, y, feature_columns):
    """
    Train Random Forest classifier
    """
    print("\n🌲 Training Random Forest Classifier...")
    
    # Split into train and test (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"📊 Training set: {len(X_train)} samples")
    print(f"📊 Testing set: {len(X_test)} samples")
    
    # Create Random Forest model
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        class_weight='balanced',
        n_jobs=-1
    )
    
    print("⏳ Training in progress...")
    model.fit(X_train, y_train)
    print("✅ Model training complete!")
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\n🎯 Model Accuracy: {accuracy:.2%}")
    
    # Classification report
    print("\n📋 Classification Report:")
    print(classification_report(y_test, y_pred, target_names=['Real (0)', 'Fake (1)']))
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    print("\n📊 Confusion Matrix:")
    print(f"   True Real: {cm[0,0]}, False Fake: {cm[0,1]}")
    print(f"   False Real: {cm[1,0]}, True Fake: {cm[1,1]}")
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': feature_columns,
        'importance': model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\n📊 Top 10 Most Important Features:")
    for i in range(min(10, len(feature_importance))):
        print(f"   {i+1}. {feature_importance.iloc[i]['feature']}: {feature_importance.iloc[i]['importance']:.3f}")
    
    return model, accuracy

def save_model(model, feature_columns, accuracy):
    """Save trained model"""
    os.makedirs('models_saved', exist_ok=True)
    
    # Save model
    model_path = 'models_saved/fake_account_model.pkl'
    joblib.dump(model, model_path)
    print(f"\n💾 Model saved to: {model_path}")
    
    # Save feature columns
    features_path = 'models_saved/feature_columns.pkl'
    joblib.dump(feature_columns, features_path)
    print(f"💾 Feature columns saved to: {features_path}")

def main():
    """Main training pipeline"""
    print("="*60)
    print("🤖 INSTAGRAM FAKE ACCOUNT DETECTOR - MODEL TRAINING")
    print("="*60)
    
    # Load data
    X, y, feature_columns = load_and_prepare_data()
    
    if X is None:
        return
    
    # Train model
    model, accuracy = train_random_forest(X, y, feature_columns)
    
    # Save model
    save_model(model, feature_columns, accuracy)
    
    print("\n" + "="*60)
    print("✅ TRAINING COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()