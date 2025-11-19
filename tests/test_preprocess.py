"""
Unit test for preprocessing functions.
"""

import pandas as pd
from src.preprocess import clean_data

def test_missing_values_filled():
    # Create sample data
    df = pd.DataFrame({
        "pH": [7.0, None, 8.1],
        "Turbidity": [4.0, 5.5, None]
    })

    cleaned = clean_data(df)

    # No missing values should remain
    assert cleaned.isnull().sum().sum() == 0
