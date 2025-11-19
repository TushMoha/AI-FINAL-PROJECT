"""
data_loader.py
Loads training and testing datasets from the Water Probability folder.
"""

import pandas as pd

def load_data(train_path, test_path):
    """
    Loads train and test datasets from CSV files.

    Args:
        train_path (str): file path to training dataset
        test_path (str): file path to testing dataset

    Returns:
        train_df (DataFrame), test_df (DataFrame)
    """
    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)
    return train_df, test_df
