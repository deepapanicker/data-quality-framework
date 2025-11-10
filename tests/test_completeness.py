"""
Unit tests for CompletenessValidator
"""

import pytest
import pandas as pd
from src.validators.completeness import CompletenessValidator


class TestCompletenessValidator:
    """Test cases for CompletenessValidator"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.validator = CompletenessValidator()
    
    def test_check_not_null_with_nulls(self):
        """Test not_null check with null values"""
        data = pd.DataFrame({
            'id': [1, 2, 3, None, 5],
            'name': ['Alice', 'Bob', None, 'David', 'Eve'],
            'email': ['a@test.com', 'b@test.com', 'c@test.com', 'd@test.com', None]
        })
        
        result = self.validator.validate(
            data,
            rules=['not_null'],
            config={'not_null_columns': ['id', 'name']}
        )
        
        assert result['passed'] is False
        assert len(result['errors']) > 0
        assert 'id' in str(result['errors'])
        assert 'name' in str(result['errors'])
    
    def test_check_not_null_no_nulls(self):
        """Test not_null check with no null values"""
        data = pd.DataFrame({
            'id': [1, 2, 3, 4, 5],
            'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve']
        })
        
        result = self.validator.validate(
            data,
            rules=['not_null'],
            config={'not_null_columns': ['id', 'name']}
        )
        
        assert result['passed'] is True
        assert len(result['errors']) == 0
    
    def test_check_no_empty_strings(self):
        """Test no_empty_strings check"""
        data = pd.DataFrame({
            'name': ['Alice', 'Bob', '', 'David', '   '],
            'description': ['Valid', '', 'Also valid', None, 'Valid']
        })
        
        result = self.validator.validate(
            data,
            rules=['no_empty_strings'],
            config={'string_columns': ['name', 'description']}
        )
        
        assert result['passed'] is False
        assert len(result['errors']) > 0
    
    def test_check_record_count_match(self):
        """Test record_count check with matching count"""
        data = pd.DataFrame({
            'id': range(100),
            'value': range(100)
        })
        
        result = self.validator.validate(
            data,
            rules=['record_count'],
            config={'expected_count': 100}
        )
        
        assert result['passed'] is True
        assert result['statistics']['actual_count'] == 100
    
    def test_check_record_count_mismatch(self):
        """Test record_count check with mismatched count"""
        data = pd.DataFrame({
            'id': range(50),
            'value': range(50)
        })
        
        result = self.validator.validate(
            data,
            rules=['record_count'],
            config={'expected_count': 100}
        )
        
        assert result['passed'] is False
        assert 'mismatch' in str(result['errors']).lower()
    
    def test_check_column_presence_all_present(self):
        """Test column_presence check with all columns present"""
        data = pd.DataFrame({
            'id': [1, 2, 3],
            'name': ['A', 'B', 'C'],
            'email': ['a@test.com', 'b@test.com', 'c@test.com']
        })
        
        result = self.validator.validate(
            data,
            rules=['column_presence'],
            config={'required_columns': ['id', 'name', 'email']}
        )
        
        assert result['passed'] is True
    
    def test_check_column_presence_missing(self):
        """Test column_presence check with missing columns"""
        data = pd.DataFrame({
            'id': [1, 2, 3],
            'name': ['A', 'B', 'C']
        })
        
        result = self.validator.validate(
            data,
            rules=['column_presence'],
            config={'required_columns': ['id', 'name', 'email', 'phone']}
        )
        
        assert result['passed'] is False
        assert 'email' in str(result['errors']) or 'phone' in str(result['errors'])


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

