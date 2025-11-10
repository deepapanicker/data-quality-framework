"""
Unit tests for ConsistencyValidator
"""

import pytest
import pandas as pd
from src.validators.consistency import ConsistencyValidator


class TestConsistencyValidator:
    """Test cases for ConsistencyValidator"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.validator = ConsistencyValidator()
    
    def test_check_uniqueness_no_duplicates(self):
        """Test uniqueness check with no duplicates"""
        data = pd.DataFrame({
            'id': [1, 2, 3, 4, 5],
            'email': ['a@test.com', 'b@test.com', 'c@test.com', 'd@test.com', 'e@test.com']
        })
        
        result = self.validator.validate(
            data,
            rules=['uniqueness'],
            config={'unique_columns': ['id', 'email']}
        )
        
        assert result['passed'] is True
    
    def test_check_uniqueness_with_duplicates(self):
        """Test uniqueness check with duplicates"""
        data = pd.DataFrame({
            'id': [1, 2, 2, 4, 5],
            'email': ['a@test.com', 'b@test.com', 'b@test.com', 'd@test.com', 'e@test.com']
        })
        
        result = self.validator.validate(
            data,
            rules=['uniqueness'],
            config={'unique_columns': ['id', 'email']}
        )
        
        assert result['passed'] is False
        assert len(result['errors']) > 0

