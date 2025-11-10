"""
Custom Validation Rules Example

This example demonstrates how to create and use custom validation rules.
"""

import pandas as pd
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.validators.completeness import CompletenessValidator
from src.validators.accuracy import AccuracyValidator


def custom_business_rule(df: pd.DataFrame) -> dict:
    """
    Custom validation rule: Check if order amount is positive
    and order date is in the past
    """
    errors = []
    warnings = []
    
    # Check if order_amount is positive
    if 'order_amount' in df.columns:
        negative_amounts = df[df['order_amount'] < 0]
        if len(negative_amounts) > 0:
            errors.append(f"Found {len(negative_amounts)} orders with negative amounts")
    
    # Check if order_date is in the past
    if 'order_date' in df.columns:
        from datetime import datetime
        df['order_date_parsed'] = pd.to_datetime(df['order_date'], errors='coerce')
        future_dates = df[df['order_date_parsed'] > pd.Timestamp.now()]
        if len(future_dates) > 0:
            warnings.append(f"Found {len(future_dates)} orders with future dates")
    
    return {
        'errors': errors,
        'warnings': warnings
    }


def custom_uniqueness_check(df: pd.DataFrame) -> dict:
    """Custom rule: Check for duplicate customer emails"""
    errors = []
    
    if 'email' in df.columns:
        duplicates = df[df.duplicated(subset=['email'], keep=False)]
        if len(duplicates) > 0:
            errors.append(f"Found {len(duplicates)} duplicate email addresses")
    
    return {
        'errors': errors,
        'warnings': []
    }


def main():
    """Main example function"""
    print("=" * 60)
    print("Custom Validation Rules Example")
    print("=" * 60)
    print()
    
    # Create sample data
    data = pd.DataFrame({
        'customer_id': [1, 2, 3, 4, 5],
        'email': [
            'alice@example.com',
            'bob@example.com',
            'alice@example.com',  # Duplicate
            'charlie@example.com',
            'david@example.com'
        ],
        'order_amount': [100.50, 200.75, -50.00, 400.25, 500.50],  # One negative
        'order_date': [
            '2024-01-15',
            '2024-02-20',
            '2024-03-10',
            '2025-12-31',  # Future date
            '2024-05-05'
        ]
    })
    
    print("Sample Data:")
    print(data)
    print()
    print("-" * 60)
    print()
    
    # Use custom rules with accuracy validator
    accuracy_validator = AccuracyValidator()
    
    result = accuracy_validator.validate(
        data,
        rules=['email_format'],
        custom_rules=[custom_business_rule, custom_uniqueness_check]
    )
    
    print("Custom Validation Results:")
    print("-" * 60)
    print(f"Status: {'✅ PASSED' if result['passed'] else '❌ FAILED'}")
    print(f"Errors: {len(result['errors'])}")
    if result['errors']:
        for error in result['errors']:
            print(f"  - {error}")
    print(f"Warnings: {len(result['warnings'])}")
    if result['warnings']:
        for warning in result['warnings']:
            print(f"  - {warning}")
    print()


if __name__ == '__main__':
    main()

