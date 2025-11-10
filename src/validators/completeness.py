"""
Completeness Validator
Validates data completeness (null checks, empty values, etc.)
"""

import logging
from typing import Dict, List, Any, Optional
import pandas as pd
import numpy as np

logger = logging.getLogger(__name__)


class CompletenessValidator:
    """Validate data completeness"""
    
    def validate(
        self,
        data: pd.DataFrame,
        rules: List[str],
        config: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Validate data completeness
        
        Args:
            data: DataFrame to validate
            rules: List of validation rules to apply
            config: Optional configuration dictionary
            
        Returns:
            Dictionary with validation results
        """
        results = {
            'passed': True,
            'errors': [],
            'warnings': [],
            'statistics': {}
        }
        
        config = config or {}
        
        for rule in rules:
            try:
                if rule == 'not_null':
                    result = self._check_not_null(data, config.get('not_null_columns', []))
                elif rule == 'no_empty_strings':
                    result = self._check_no_empty_strings(data, config.get('string_columns', []))
                elif rule == 'record_count':
                    result = self._check_record_count(data, config.get('expected_count', None))
                elif rule == 'column_presence':
                    result = self._check_column_presence(data, config.get('required_columns', []))
                else:
                    logger.warning(f"Unknown completeness rule: {rule}")
                    continue
                
                if not result['passed']:
                    results['passed'] = False
                    results['errors'].extend(result['errors'])
                
                if result.get('warnings'):
                    results['warnings'].extend(result['warnings'])
                
                if result.get('statistics'):
                    results['statistics'].update(result['statistics'])
                    
            except Exception as e:
                logger.error(f"Error applying rule {rule}: {str(e)}")
                results['errors'].append(f"Error in rule {rule}: {str(e)}")
                results['passed'] = False
        
        return results
    
    def _check_not_null(
        self,
        data: pd.DataFrame,
        columns: List[str]
    ) -> Dict[str, Any]:
        """Check for null values in specified columns"""
        errors = []
        statistics = {}
        
        if not columns:
            # Check all columns
            columns = data.columns.tolist()
        
        for col in columns:
            if col not in data.columns:
                errors.append(f"Column {col} not found in data")
                continue
            
            null_count = data[col].isnull().sum()
            null_percentage = (null_count / len(data)) * 100
            
            statistics[f'{col}_null_count'] = int(null_count)
            statistics[f'{col}_null_percentage'] = round(null_percentage, 2)
            
            if null_count > 0:
                errors.append(
                    f"Column {col} has {null_count} null values ({null_percentage:.2f}%)"
                )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_no_empty_strings(
        self,
        data: pd.DataFrame,
        columns: List[str]
    ) -> Dict[str, Any]:
        """Check for empty strings in specified columns"""
        errors = []
        statistics = {}
        
        if not columns:
            # Check all string columns
            columns = data.select_dtypes(include=['object']).columns.tolist()
        
        for col in columns:
            if col not in data.columns:
                continue
            
            empty_count = (data[col].astype(str).str.strip() == '').sum()
            empty_percentage = (empty_count / len(data)) * 100
            
            statistics[f'{col}_empty_count'] = int(empty_count)
            statistics[f'{col}_empty_percentage'] = round(empty_percentage, 2)
            
            if empty_count > 0:
                errors.append(
                    f"Column {col} has {empty_count} empty strings ({empty_percentage:.2f}%)"
                )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_record_count(
        self,
        data: pd.DataFrame,
        expected_count: Optional[int]
    ) -> Dict[str, Any]:
        """Check if record count matches expected value"""
        errors = []
        statistics = {}
        
        actual_count = len(data)
        statistics['actual_count'] = actual_count
        
        if expected_count is not None:
            statistics['expected_count'] = expected_count
            statistics['count_difference'] = actual_count - expected_count
            
            if actual_count != expected_count:
                errors.append(
                    f"Record count mismatch: expected {expected_count}, got {actual_count}"
                )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_column_presence(
        self,
        data: pd.DataFrame,
        required_columns: List[str]
    ) -> Dict[str, Any]:
        """Check if required columns are present"""
        errors = []
        
        missing_columns = set(required_columns) - set(data.columns)
        
        if missing_columns:
            errors.append(
                f"Missing required columns: {', '.join(missing_columns)}"
            )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': {
                'required_columns': required_columns,
                'present_columns': list(set(required_columns) & set(data.columns)),
                'missing_columns': list(missing_columns)
            }
        }



