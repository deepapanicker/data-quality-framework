"""
Timeliness Validator
Validates data timeliness (freshness, latency)
"""

import logging
from typing import Dict, List, Any, Optional
import pandas as pd
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class TimelinessValidator:
    """Validate data timeliness"""
    
    def validate(
        self,
        data: pd.DataFrame,
        rules: List[str],
        config: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Validate data timeliness
        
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
                if rule == 'freshness':
                    result = self._check_freshness(data, config.get('freshness_rules', {}))
                elif rule == 'latency':
                    result = self._check_latency(data, config.get('latency_rules', {}))
                else:
                    logger.warning(f"Unknown timeliness rule: {rule}")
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
    
    def _check_freshness(
        self,
        data: pd.DataFrame,
        freshness_rules: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Check data freshness"""
        errors = []
        statistics = {}
        
        for col, max_age in freshness_rules.items():
            if col not in data.columns:
                continue
            
            try:
                # Convert to datetime if not already
                data[col] = pd.to_datetime(data[col], errors='coerce')
                
                # Calculate age of each record
                now = pd.Timestamp.now()
                data['_age_hours'] = (now - data[col]).dt.total_seconds() / 3600
                
                # Check for records older than max_age
                stale_records = data[data['_age_hours'] > max_age]
                stale_count = len(stale_records)
                
                statistics[f'{col}_stale_count'] = stale_count
                statistics[f'{col}_max_age_hours'] = max_age
                
                if stale_count > 0:
                    max_age_record = stale_records['_age_hours'].max()
                    errors.append(
                        f"Column {col} has {stale_count} records older than {max_age} hours "
                        f"(oldest: {max_age_record:.1f} hours)"
                    )
                
                # Clean up temporary column
                data.drop('_age_hours', axis=1, inplace=True, errors='ignore')
                
            except Exception as e:
                logger.error(f"Error checking freshness for {col}: {str(e)}")
                errors.append(f"Error checking freshness for {col}: {str(e)}")
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }
    
    def _check_latency(
        self,
        data: pd.DataFrame,
        latency_rules: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Check data latency (time between creation and update)"""
        errors = []
        statistics = {}
        
        # Example: Check latency between created_at and updated_at
        if 'created_at' in data.columns and 'updated_at' in data.columns:
            try:
                data['created_at'] = pd.to_datetime(data['created_at'], errors='coerce')
                data['updated_at'] = pd.to_datetime(data['updated_at'], errors='coerce')
                
                # Calculate latency
                data['_latency_hours'] = (
                    data['updated_at'] - data['created_at']
                ).dt.total_seconds() / 3600
                
                max_latency = latency_rules.get('max_latency_hours', 24)
                high_latency = data[data['_latency_hours'] > max_latency]
                high_latency_count = len(high_latency)
                
                statistics['high_latency_count'] = high_latency_count
                statistics['max_latency_hours'] = max_latency
                
                if high_latency_count > 0:
                    max_latency_value = high_latency['_latency_hours'].max()
                    errors.append(
                        f"Found {high_latency_count} records with latency > {max_latency} hours "
                        f"(max: {max_latency_value:.1f} hours)"
                    )
                
                # Clean up
                data.drop('_latency_hours', axis=1, inplace=True, errors='ignore')
                
            except Exception as e:
                logger.error(f"Error checking latency: {str(e)}")
                errors.append(f"Error checking latency: {str(e)}")
        
        return {
            'passed': len(errors) == 0,
            'errors': errors,
            'statistics': statistics
        }

