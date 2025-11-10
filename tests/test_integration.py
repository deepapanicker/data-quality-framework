"""
Integration tests for data quality framework
"""

import pytest
import pandas as pd
from src.validators.completeness import CompletenessValidator
from src.validators.accuracy import AccuracyValidator
from src.monitors.quality_monitor import QualityMonitor


class TestIntegration:
    """Integration tests"""
    
    def test_full_validation_pipeline(self):
        """Test complete validation pipeline"""
        # Create test data with various issues
        data = pd.DataFrame({
            'customer_id': [1, 2, None, 4, 5],
            'email': ['valid@test.com', 'invalid-email', 'test@test.com', None, 'valid2@test.com'],
            'age': [25, 30, 150, 35, -5],  # Invalid ages
            'order_amount': [100.50, 200.75, 300.00, 400.25, 500.50],
            'order_date': ['2024-01-01', '2024-02-01', 'invalid-date', '2024-04-01', '2024-05-01']
        })
        
        # Run completeness checks
        completeness_validator = CompletenessValidator()
        completeness_result = completeness_validator.validate(
            data,
            rules=['not_null', 'column_presence'],
            config={
                'not_null_columns': ['customer_id', 'email'],
                'required_columns': ['customer_id', 'email', 'age', 'order_amount']
            }
        )
        
        # Run accuracy checks
        accuracy_validator = AccuracyValidator()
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
        
        # Both should fail due to data quality issues
        assert completeness_result['passed'] is False
        assert accuracy_result['passed'] is False
        
        # Verify errors are captured
        assert len(completeness_result['errors']) > 0
        assert len(accuracy_result['errors']) > 0
    
    def test_clean_data_passes_all_checks(self):
        """Test that clean data passes all validation checks"""
        # Create clean test data
        data = pd.DataFrame({
            'customer_id': [1, 2, 3, 4, 5],
            'email': [
                'user1@example.com',
                'user2@example.com',
                'user3@example.com',
                'user4@example.com',
                'user5@example.com'
            ],
            'age': [25, 30, 35, 40, 45],
            'order_amount': [100.50, 200.75, 300.00, 400.25, 500.50]
        })
        
        # Run completeness checks
        completeness_validator = CompletenessValidator()
        completeness_result = completeness_validator.validate(
            data,
            rules=['not_null', 'column_presence'],
            config={
                'not_null_columns': ['customer_id', 'email'],
                'required_columns': ['customer_id', 'email', 'age', 'order_amount']
            }
        )
        
        # Run accuracy checks
        accuracy_validator = AccuracyValidator()
        accuracy_result = accuracy_validator.validate(
            data,
            rules=['email_format', 'range'],
            config={
                'email_columns': ['email'],
                'range_rules': {
                    'age': {'min': 18, 'max': 100}
                }
            }
        )
        
        # Both should pass
        assert completeness_result['passed'] is True
        assert accuracy_result['passed'] is True


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

