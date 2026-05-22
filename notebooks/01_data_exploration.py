"""
Check actual column names in your dataset
Run this first to verify everything
"""

import pandas as pd
import os

print("="*60)
print("📂 CHECKING DATASET COLUMNS")
print("="*60)

# Check if files exist
train_path = 'data/raw/train.csv'
test_path = 'data/raw/test.csv'

if not os.path.exists(train_path):
    print(f"❌ File not found: {train_path}")
    print("   Please place train.csv in data/raw/ folder")
else:
    print(f"✅ Found: {train_path}")
    train_df = pd.read_csv(train_path)
    print(f"\n📊 TRAIN.CSV - Shape: {train_df.shape}")
    print(f"📋 Columns: {train_df.columns.tolist()}")

if not os.path.exists(test_path):
    print(f"\n❌ File not found: {test_path}")
else:
    print(f"\n✅ Found: {test_path}")
    test_df = pd.read_csv(test_path)
    print(f"📊 TEST.CSV - Shape: {test_df.shape}")
    print(f"📋 Columns: {test_df.columns.tolist()}")

# Combine datasets
df = pd.concat([train_df, test_df], ignore_index=True)
print(f"\n📊 COMBINED DATASET - Shape: {df.shape}")
print(f"✅ Combined dataset ready!")

# Show target distribution
print(f"\n🎯 FAKE vs REAL Distribution:")
print(df['fake'].value_counts())
print(f"Real accounts (0): {len(df[df['fake']==0])}")
print(f"Fake accounts (1): {len(df[df['fake']==1])}")
print(f"Fake percentage: {df['fake'].mean()*100:.1f}%")

# First few rows
print(f"\n👀 FIRST 5 ROWS:")
print(df.head())

# Save combined dataset
df.to_csv('data/processed/cleaned_dataset.csv', index=False)
print(f"\n✅ Saved to: data/processed/cleaned_dataset.csv")

print("\n" + "="*60)
print("✅ VERIFICATION COMPLETE!")