"""
Basic Data Quality Validation Example

This example demonstrates how to use the data quality framework
to validate a simple dataset.
"""

import pandas as pd
import sys
import os

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.validators.completeness import CompletenessValidator
from src.validators.accuracy import AccuracyValidator


def main():
    """Main example function"""
    print("=" * 60)
    print("Data Quality Framework - Basic Validation Example")
    print("=" * 60)
    print()
    
    # Create sample data with some quality issues
    data = pd.DataFrame({
        'customer_id': [1, 2, 3, None, 5, 6],
        'email': [
            'alice@example.com',
            'bob@example.com',
            'invalid-email',  # Invalid format
            'charlie@example.com',
            None,  # Missing
            'david@example.com'
        ],
        'age': [25, 30, 35, 150, 45, -5],  # Some invalid ages
        'order_amount': [100.50, 200.75, 300.00, 400.25, 500.50, 600.00],
        'order_date': [
            '2024-01-15',
            '2024-02-20',
            '2024-03-10',
            'invalid-date',  # Invalid format
            '2024-05-05',
            '2024-06-12'
        ]
    })
    
    print("Sample Data:")
    print(data)
    print()
    print("-" * 60)
    print()
    
    # Initialize validators
    completeness_validator = CompletenessValidator()
    accuracy_validator = AccuracyValidator()
    
    # Run completeness checks
    print("Running Completeness Checks...")
    print("-" * 60)
    completeness_result = completeness_validator.validate(
        data,
        rules=['not_null', 'column_presence', 'no_empty_strings'],
        config={
            'not_null_columns': ['customer_id', 'email'],
            'required_columns': ['customer_id', 'email', 'age', 'order_amount'],
            'string_columns': ['email']
        }
    )
    
    print(f"Status: {'✅ PASSED' if completeness_result['passed'] else '❌ FAILED'}")
    print(f"Errors: {len(completeness_result['errors'])}")
    if completeness_result['errors']:
        for error in completeness_result['errors']:
            print(f"  - {error}")
    print(f"Statistics: {completeness_result['statistics']}")
    print()
    
    # Run accuracy checks
    print("Running Accuracy Checks...")
    print("-" * 60)
    accuracy_result = accuracy_validator.validate(
        data,
        rules=['email_format', 'range', 'date_format'],
        config={
            'email_columns': ['email'],
            'range_rules': {
                'age': {'min': 0, 'max': 120}
            },
            'date_columns': ['order_date']
        }
    )
    
    print(f"Status: {'✅ PASSED' if accuracy_result['passed'] else '❌ FAILED'}")
    print(f"Errors: {len(accuracy_result['errors'])}")
    if accuracy_result['errors']:
        for error in accuracy_result['errors']:
            print(f"  - {error}")
    print(f"Statistics: {accuracy_result['statistics']}")
    print()
    
    # Summary
    print("=" * 60)
    print("Validation Summary")
    print("=" * 60)
    print(f"Completeness: {'✅ PASSED' if completeness_result['passed'] else '❌ FAILED'}")
    print(f"Accuracy: {'✅ PASSED' if accuracy_result['passed'] else '❌ FAILED'}")
    print(f"Overall: {'✅ PASSED' if (completeness_result['passed'] and accuracy_result['passed']) else '❌ FAILED'}")
    print()


if __name__ == '__main__':
    main()

