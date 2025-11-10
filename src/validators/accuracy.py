"""
Accuracy Validator
Validates data accuracy (data types, ranges, formats, etc.)
"""

import logging
from typing import Dict, List, Any, Optional
import pandas as pd
import re
from datetime import datetime

logger = logging.getLogger(__name__)


class AccuracyValidator:
    """Validate data accuracy"""
    
    def validate(
        self,
        data: pd.DataFrame,
        rules: List[str],
        config: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Validate data accuracy
        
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
                if rule == 'data_type':
                    result = self._check_data_types(data, config.get('type_rules', {}))
                elif rule == 'range':
                    result = self._check_ranges(data, config.get('range_rules', {}))
                elif rule == 'email_format':
                    result = self._check_email_format(data, config.get('email_columns', []))
                elif rule == 'phone_format':
                    result = self._check_phone_format(data, config.get('phone_columns', []))
                elif rule == 'date_format':
                    result = self._check_date_format(data, config.get('date_columns', []))
                elif rule == 'referential_integrity':
                    result = self._check_referential_integrity(
                        data,
                        config.get('foreign_keys', [])
                    )
                else:
                    logger.warning(f"Unknown accuracy rule: {rule}")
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
    
    def _check_data_types(
        self,
        data: pd.DataFrame,
        type_rules: Dict[str, str]
    ) -> Dict[str, Any]:
        """Check if columns have correct data types"""
        errors = []
        statistics = {}
        
        for col, expected_type in type_rules.items():
            if col not in data.columns:
                errors.append(f"Column {col} not found for type check")
                continue
            
            actual_type = str(data[col].dtype)
            statistics[f'{col}_actual_type'] = actual_type
            statistics[f'{col}_expected_type'] = expected_type
            
            # Type mapping
            type_mapping = {
                'int': ['int64', 'int32', 'int'],
                'float': ['float64', 'float32', 'float'],
                'string': ['object', 'string'],
                'datetime': ['datetime64[ns]', 'datetime'],
                'bool': ['bool', 'boolean']
            }
            
            expected_types = type_mapping.get(expected_type.lower(), [expected_type])
            
            if actual_type not in expected_types:
                errors.append(
                    f"Column {col} has type {actual_type}, expected {expected_type}"
                )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_ranges(
        self,
        data: pd.DataFrame,
        range_rules: Dict[str, Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Check if numeric values are within specified ranges"""
        errors = []
        statistics = {}
        
        for col, range_config in range_rules.items():
            if col not in data.columns:
                continue
            
            min_val = range_config.get('min')
            max_val = range_config.get('max')
            
            if min_val is not None:
                below_min = (data[col] < min_val).sum()
                if below_min > 0:
                    errors.append(
                        f"Column {col} has {below_min} values below minimum {min_val}"
                    )
                    statistics[f'{col}_below_min'] = int(below_min)
            
            if max_val is not None:
                above_max = (data[col] > max_val).sum()
                if above_max > 0:
                    errors.append(
                        f"Column {col} has {above_max} values above maximum {max_val}"
                    )
                    statistics[f'{col}_above_max'] = int(above_max)
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_email_format(
        self,
        data: pd.DataFrame,
        email_columns: List[str]
    ) -> Dict[str, Any]:
        """Check email format"""
        errors = []
        statistics = {}
        
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not email_columns:
            # Auto-detect email columns
            email_columns = [col for col in data.columns if 'email' in col.lower()]
        
        for col in email_columns:
            if col not in data.columns:
                continue
            
            invalid_emails = data[
                ~data[col].astype(str).str.match(email_pattern, na=False)
            ]
            invalid_count = len(invalid_emails)
            
            statistics[f'{col}_invalid_email_count'] = invalid_count
            
            if invalid_count > 0:
                errors.append(
                    f"Column {col} has {invalid_count} invalid email formats"
                )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_phone_format(
        self,
        data: pd.DataFrame,
        phone_columns: List[str]
    ) -> Dict[str, Any]:
        """Check phone number format"""
        errors = []
        statistics = {}
        
        # Basic phone pattern (customize as needed)
        phone_pattern = r'^[\d\s\-\(\)\+]{10,}$'
        
        if not phone_columns:
            phone_columns = [col for col in data.columns if 'phone' in col.lower()]
        
        for col in phone_columns:
            if col not in data.columns:
                continue
            
            invalid_phones = data[
                ~data[col].astype(str).str.match(phone_pattern, na=False)
            ]
            invalid_count = len(invalid_phones)
            
            statistics[f'{col}_invalid_phone_count'] = invalid_count
            
            if invalid_count > 0:
                errors.append(
                    f"Column {col} has {invalid_count} invalid phone formats"
                )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_date_format(
        self,
        data: pd.DataFrame,
        date_columns: List[str]
    ) -> Dict[str, Any]:
        """Check date format and validity"""
        errors = []
        statistics = {}
        
        if not date_columns:
            date_columns = [col for col in data.columns if 'date' in col.lower()]
        
        for col in date_columns:
            if col not in data.columns:
                continue
            
            # Try to parse dates
            try:
                pd.to_datetime(data[col], errors='raise')
            except Exception as e:
                invalid_count = data[col].notna().sum() - pd.to_datetime(
                    data[col], errors='coerce'
                ).notna().sum()
                
                statistics[f'{col}_invalid_date_count'] = int(invalid_count)
                
                if invalid_count > 0:
                    errors.append(
                        f"Column {col} has {invalid_count} invalid date formats"
                    )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_referential_integrity(
        self,
        data: pd.DataFrame,
        foreign_keys: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Check referential integrity (requires parent table data)"""
        errors = []
        warnings = []
        
        # This is a placeholder - actual implementation would require
        # access to parent tables
        warnings.append(
            "Referential integrity check requires parent table data - "
            "implement based on your schema"
        )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'warnings': warnings
        }



