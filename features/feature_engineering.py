"""
Feature Engineering Module
Matches your exact CSV column names
"""

import pandas as pd
import numpy as np

def calculate_features_from_row(row):
    """
    Convert raw data row to features for model
    (Already in correct format - just return as is)
    """
    features = {}
    
    # Map your columns directly
    features['profile_pic'] = row.get('profile pic', 0)
    features['nums_length_username'] = row.get('nums/length username', 0)
    features['fullname_words'] = row.get('fullname words', 0)
    features['nums_length_fullname'] = row.get('nums/length fullname', 0)
    features['name_equals_username'] = row.get('name==username', 0)
    features['description_length'] = row.get('description length', 0)
    features['external_url'] = row.get('external URL', 0)
    features['private'] = row.get('private', 0)
    features['posts'] = row.get('#posts', 0)
    features['followers'] = row.get('#followers', 0)
    features['follows'] = row.get('#follows', 0)
    
    # Calculate derived features
    if features['follows'] > 0:
        features['follower_following_ratio'] = round(features['followers'] / features['follows'], 3)
    else:
        features['follower_following_ratio'] = features['followers']
    
    if features['followers'] > 0:
        features['posts_per_follower'] = round(features['posts'] / features['followers'], 3)
    else:
        features['posts_per_follower'] = features['posts']
    
    return features

def prepare_features_for_model(df):
    """
    Prepare DataFrame for model training
    """
    # Separate features (all except 'fake') and target
    feature_cols = [col for col in df.columns if col != 'fake']
    target_col = 'fake'
    
    X = df[feature_cols]
    y = df[target_col]
    
    return X, y, feature_cols