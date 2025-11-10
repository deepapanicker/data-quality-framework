"""
Great Expectations Profiler
Integration with Great Expectations for advanced profiling
"""

import logging
from typing import Dict, Any, Optional
import pandas as pd

logger = logging.getLogger(__name__)


class GXProfiler:
    """Great Expectations profiler integration"""
    
    def __init__(self):
        """Initialize GX profiler"""
        try:
            import great_expectations as gx
            self.gx_available = True
        except ImportError:
            self.gx_available = False
            logger.warning("Great Expectations not installed. Install with: pip install great-expectations")
    
    def create_expectation_suite(
        self,
        dataframe: pd.DataFrame,
        suite_name: str = 'default_suite'
    ) -> Optional[Dict[str, Any]]:
        """
        Create Great Expectations expectation suite
        
        Args:
            dataframe: DataFrame to create expectations for
            suite_name: Name for the expectation suite
            
        Returns:
            Expectation suite configuration or None if GX not available
        """
        if not self.gx_available:
            logger.warning("Great Expectations not available")
            return None
        
        try:
            import great_expectations as gx
            from great_expectations.dataset import PandasDataset
            
            # Convert to GX dataset
            gx_dataset = PandasDataset(dataframe)
            
            # Create basic expectations
            expectations = []
            
            # Expect columns to exist
            for col in dataframe.columns:
                expectations.append({
                    'expectation_type': 'expect_column_to_exist',
                    'kwargs': {'column': col}
                })
            
            # Expect no nulls in key columns
            key_columns = ['id'] if 'id' in dataframe.columns else []
            for col in key_columns:
                expectations.append({
                    'expectation_type': 'expect_column_values_to_not_be_null',
                    'kwargs': {'column': col}
                })
            
            logger.info(f"Created expectation suite '{suite_name}' with {len(expectations)} expectations")
            
            return {
                'suite_name': suite_name,
                'expectations': expectations,
                'dataset_info': {
                    'rows': len(dataframe),
                    'columns': len(dataframe.columns)
                }
            }
            
        except Exception as e:
            logger.error(f"Error creating expectation suite: {str(e)}")
            return None
    
    def validate_with_expectations(
        self,
        dataframe: pd.DataFrame,
        expectations: Dict[str, Any]
    ) -> Optional[Dict[str, Any]]:
        """
        Validate data against Great Expectations suite
        
        Args:
            dataframe: DataFrame to validate
            expectations: Expectation suite configuration
            
        Returns:
            Validation results or None if GX not available
        """
        if not self.gx_available:
            logger.warning("Great Expectations not available")
            return None
        
        try:
            from great_expectations.dataset import PandasDataset
            
            gx_dataset = PandasDataset(dataframe)
            results = []
            
            for expectation in expectations.get('expectations', []):
                expectation_type = expectation['expectation_type']
                kwargs = expectation.get('kwargs', {})
                
                try:
                    result = getattr(gx_dataset, expectation_type)(**kwargs)
                    results.append({
                        'expectation': expectation_type,
                        'success': result.success,
                        'result': result.result if hasattr(result, 'result') else None
                    })
                except Exception as e:
                    logger.warning(f"Error executing expectation {expectation_type}: {str(e)}")
            
            return {
                'passed': all(r['success'] for r in results),
                'results': results,
                'total_expectations': len(results),
                'passed_expectations': sum(1 for r in results if r['success'])
            }
            
        except Exception as e:
            logger.error(f"Error validating with expectations: {str(e)}")
            return None

