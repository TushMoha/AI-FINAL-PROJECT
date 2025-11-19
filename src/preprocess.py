"""
preprocess.py
Handles cleaning and preparing water quality data for modeling.
"""

import pandas as pd
from sklearn.preprocessing import StandardScaler

def clean_data(df):
    """
    Cleans the dataset by filling missing values with medians.

    Args:
        df (DataFrame): raw dataset

    Returns:
        DataFrame: cleaned dataset
    """
    df = df.fillna(df.median())
    return df

def scale_features(X_train, X_test):
    """
    Scales numerical features using StandardScaler.

    Args:
        X_train (DataFrame): training features
        X_test (DataFrame): testing features

    Returns:
        scaled X_train, scaled X_test
    """
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    return X_train_scaled, X_test_scaled
