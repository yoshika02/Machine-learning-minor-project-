import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_absolute_error, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
from sklearn.metrics import f1_score

# === 1. Load Cleaned & Merged Dataset ===

X_scaled = StandardScaler().fit_transform(X)

# === 5. Train/Test Split ===
X_train, X_test, y_class_train, y_class_test, y_reg_train, y_reg_test = train_test_split(


print(f"Classification Accuracy: {acc:.4f}")
print(f"Classification F1 Score: {f1:.4f}")
print(f"Regression MAE: {mae:.4f}")
