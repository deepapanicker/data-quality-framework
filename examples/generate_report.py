"""
Generate Report Example

This example demonstrates how to generate HTML and JSON reports
from data quality validation results.
"""

import pandas as pd
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.validators.completeness import CompletenessValidator
from src.validators.accuracy import AccuracyValidator
from src.reporters.html_reporter import HTMLReporter
from src.reporters.json_reporter import JSONReporter


def main():
    """Main example function"""
    print("=" * 60)
    print("Generate Report Example")
    print("=" * 60)
    print()
    
    # Create sample data with quality issues
    data = pd.DataFrame({
        'customer_id': [1, 2, 3, None, 5],
        'email': [
            'alice@example.com',
            'invalid-email',
            'bob@example.com',
            'charlie@example.com',
            None
        ],
        'age': [25, 30, 150, 35, -5],
        'order_amount': [100.50, 200.75, 300.00, 400.25, 500.50]
    })
    
    print("Running validations...")
    
    # Run validations
    completeness_validator = CompletenessValidator()
    accuracy_validator = AccuracyValidator()
    
    completeness_result = completeness_validator.validate(
        data,
        rules=['not_null', 'column_presence'],
        config={
            'not_null_columns': ['customer_id', 'email'],
            'required_columns': ['customer_id', 'email', 'age', 'order_amount']
        }
    )
    
    accuracy_result = accuracy_validator.validate(
        data,
        rules=['email_format', 'range'],
        config={
            'email_columns': ['email'],
            'range_rules': {
                'age': {'min': 0, 'max': 120}
            }
        }
    )
    
    # Combine results
    combined_results = {
        'passed': completeness_result['passed'] and accuracy_result['passed'],
        'errors': completeness_result['errors'] + accuracy_result['errors'],
        'warnings': completeness_result.get('warnings', []) + accuracy_result.get('warnings', []),
        'statistics': {
            **completeness_result.get('statistics', {}),
            **accuracy_result.get('statistics', {}),
            'records_validated': len(data),
            'records_passed': len(data) - len([e for e in (completeness_result['errors'] + accuracy_result['errors']) if 'record' in str(e).lower()])
        }
    }
    
    # Generate HTML report
    print("\nGenerating HTML report...")
    html_reporter = HTMLReporter()
    html_path = html_reporter.generate_report(
        combined_results,
        output_path='reports/quality_report.html',
        title='Customer Data Quality Report'
    )
    print(f"✅ HTML report generated: {html_path}")
    
    # Generate JSON report
    print("Generating JSON report...")
    json_reporter = JSONReporter()
    json_path = json_reporter.generate_report(
        combined_results,
        output_path='reports/quality_report.json'
    )
    print(f"✅ JSON report generated: {json_path}")
    
    print("\n" + "=" * 60)
    print("Reports generated successfully!")
    print("=" * 60)
    print(f"\nOpen the HTML report in your browser:")
    print(f"  open {html_path}")


if __name__ == '__main__':
    main()

