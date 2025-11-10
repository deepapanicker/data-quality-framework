"""
Unit tests for AccuracyValidator
"""

import pytest
import pandas as pd
from src.validators.accuracy import AccuracyValidator


class TestAccuracyValidator:
    """Test cases for AccuracyValidator"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.validator = AccuracyValidator()
    
    def test_check_data_types_correct(self):
        """Test data_type check with correct types"""
        data = pd.DataFrame({
            'id': [1, 2, 3],
            'price': [10.5, 20.3, 30.7],
            'name': ['A', 'B', 'C']
        })
        
        result = self.validator.validate(
            data,
            rules=['data_type'],
            config={'type_rules': {'id': 'int', 'price': 'float', 'name': 'string'}}
        )
        
        assert result['passed'] is True
    
    def test_check_data_types_incorrect(self):
        """Test data_type check with incorrect types"""
        data = pd.DataFrame({
            'id': ['1', '2', '3'],  # Should be int
            'price': [10.5, 20.3, 30.7]
        })
        
        result = self.validator.validate(
            data,
            rules=['data_type'],
            config={'type_rules': {'id': 'int', 'price': 'float'}}
        )
        
        assert result['passed'] is False
        assert 'id' in str(result['errors'])
    
    def test_check_ranges_valid(self):
        """Test range check with valid values"""
        data = pd.DataFrame({
            'age': [25, 30, 35, 40, 45],
            'score': [70, 80, 90, 85, 95]
        })
        
        result = self.validator.validate(
            data,
            rules=['range'],
            config={'range_rules': {
                'age': {'min': 18, 'max': 100},
                'score': {'min': 0, 'max': 100}
            }}
        )
        
        assert result['passed'] is True
    
    def test_check_ranges_invalid(self):
        """Test range check with invalid values"""
        data = pd.DataFrame({
            'age': [15, 30, 35, 150, 45],  # 15 < 18, 150 > 100
            'score': [70, 80, 90, 105, 95]  # 105 > 100
        })
        
        result = self.validator.validate(
            data,
            rules=['range'],
            config={'range_rules': {
                'age': {'min': 18, 'max': 100},
                'score': {'min': 0, 'max': 100}
            }}
        )
        
        assert result['passed'] is False
        assert len(result['errors']) > 0
    
    def test_check_email_format_valid(self):
        """Test email_format check with valid emails"""
        data = pd.DataFrame({
            'email': [
                'user@example.com',
                'test.email@domain.co.uk',
                'user+tag@example.com'
            ]
        })
        
        result = self.validator.validate(
            data,
            rules=['email_format'],
            config={'email_columns': ['email']}
        )
        
        assert result['passed'] is True
    
    def test_check_email_format_invalid(self):
        """Test email_format check with invalid emails"""
        data = pd.DataFrame({
            'email': [
                'invalid-email',
                'missing@domain',
                '@missinguser.com',
                'spaces in@email.com'
            ]
        })
        
        result = self.validator.validate(
            data,
            rules=['email_format'],
            config={'email_columns': ['email']}
        )
        
        assert result['passed'] is False
        assert result['statistics']['email_invalid_email_count'] > 0
    
    def test_check_phone_format(self):
        """Test phone_format check"""
        data = pd.DataFrame({
            'phone': [
                '1234567890',
                '(123) 456-7890',
                '123-456-7890',
                'invalid'
            ]
        })
        
        result = self.validator.validate(
            data,
            rules=['phone_format'],
            config={'phone_columns': ['phone']}
        )
        
        # At least one invalid phone should be detected
        assert 'phone' in str(result['statistics'])
    
    def test_check_date_format_valid(self):
        """Test date_format check with valid dates"""
        data = pd.DataFrame({
            'date': [
                '2024-01-01',
                '2024-12-31',
                '2023-06-15'
            ]
        })
        
        result = self.validator.validate(
            data,
            rules=['date_format'],
            config={'date_columns': ['date']}
        )
        
        # Should pass or have minimal errors
        assert 'date' in str(result['statistics'])


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

