"""
Consistency Validator
Validates data consistency (uniqueness, business rules, cross-table consistency)
"""

import logging
from typing import Dict, List, Any, Optional
import pandas as pd

logger = logging.getLogger(__name__)


class ConsistencyValidator:
    """Validate data consistency"""
    
    def validate(
        self,
        data: pd.DataFrame,
        rules: List[str],
        config: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Validate data consistency
        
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
                if rule == 'uniqueness':
                    result = self._check_uniqueness(data, config.get('unique_columns', []))
                elif rule == 'business_rules':
                    result = self._check_business_rules(data, config.get('business_rules', []))
                elif rule == 'referential_integrity':
                    result = self._check_referential_integrity(data, config.get('foreign_keys', []))
                else:
                    logger.warning(f"Unknown consistency rule: {rule}")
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
    
    def _check_uniqueness(
        self,
        data: pd.DataFrame,
        columns: List[str]
    ) -> Dict[str, Any]:
        """Check for unique constraints"""
        errors = []
        statistics = {}
        
        if not columns:
            # Check common unique columns
            if 'id' in data.columns:
                columns = ['id']
            elif 'email' in data.columns:
                columns = ['email']
        
        for col in columns:
            if col not in data.columns:
                continue
            
            duplicates = data[data.duplicated(subset=[col], keep=False)]
            duplicate_count = len(duplicates)
            
            statistics[f'{col}_duplicate_count'] = duplicate_count
            
            if duplicate_count > 0:
                errors.append(
                    f"Column {col} has {duplicate_count} duplicate values"
                )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_business_rules(
        self,
        data: pd.DataFrame,
        business_rules: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Check custom business rules"""
        errors = []
        warnings = []
        
        for rule in business_rules:
            rule_type = rule.get('type')
            rule_name = rule.get('name', 'unnamed_rule')
            
            if rule_type == 'conditional':
                # Example: if status is 'active', then email must not be null
                condition_col = rule.get('condition_column')
                condition_value = rule.get('condition_value')
                then_col = rule.get('then_column')
                then_rule = rule.get('then_rule')
                
                if condition_col and then_col:
                    filtered_data = data[data[condition_col] == condition_value]
                    if then_rule == 'not_null':
                        null_count = filtered_data[then_col].isnull().sum()
                        if null_count > 0:
                            errors.append(
                                f"Business rule '{rule_name}': {null_count} records violate condition"
                            )
            
            elif rule_type == 'calculation':
                # Example: total = price * quantity
                formula = rule.get('formula')
                result_col = rule.get('result_column')
                # Implementation would evaluate formula
                warnings.append(f"Business rule '{rule_name}': Calculation rules require custom implementation")
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'warnings': warnings
        }
    
    def _check_referential_integrity(
        self,
        data: pd.DataFrame,
        foreign_keys: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Check referential integrity (requires parent table)"""
        errors = []
        warnings = []
        
        # This is a placeholder - actual implementation would require
        # access to parent tables
        if foreign_keys:
            warnings.append(
                "Referential integrity check requires parent table data - "
                "implement based on your schema"
            )
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'warnings': warnings
        }

