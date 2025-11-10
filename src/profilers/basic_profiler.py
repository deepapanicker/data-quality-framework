"""
Basic Data Profiler
Provides basic data profiling capabilities
"""

import logging
from typing import Dict, Any
import pandas as pd
import numpy as np

logger = logging.getLogger(__name__)


class BasicProfiler:
    """Basic data profiling"""
    
    def profile(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Generate basic profile of the data
        
        Args:
            data: DataFrame to profile
            
        Returns:
            Dictionary with profile statistics
        """
        try:
            profile = {
                'overview': {
                    'total_records': len(data),
                    'total_columns': len(data.columns),
                    'column_names': data.columns.tolist()
                },
                'data_types': {},
                'null_counts': {},
                'statistics': {}
            }
            
            # Data types
            for col in data.columns:
                profile['data_types'][col] = str(data[col].dtype)
            
            # Null counts
            null_counts = data.isnull().sum()
            for col in data.columns:
                profile['null_counts'][col] = {
                    'count': int(null_counts[col]),
                    'percentage': round((null_counts[col] / len(data)) * 100, 2)
                }
            
            # Statistics for numeric columns
            numeric_cols = data.select_dtypes(include=[np.number]).columns
            for col in numeric_cols:
                profile['statistics'][col] = {
                    'mean': float(data[col].mean()) if not data[col].isnull().all() else None,
                    'median': float(data[col].median()) if not data[col].isnull().all() else None,
                    'min': float(data[col].min()) if not data[col].isnull().all() else None,
                    'max': float(data[col].max()) if not data[col].isnull().all() else None,
                    'std': float(data[col].std()) if not data[col].isnull().all() else None
                }
            
            # Unique values for categorical columns
            categorical_cols = data.select_dtypes(include=['object']).columns
            for col in categorical_cols:
                unique_count = data[col].nunique()
                profile['statistics'][col] = {
                    'unique_count': int(unique_count),
                    'unique_percentage': round((unique_count / len(data)) * 100, 2) if len(data) > 0 else 0
                }
            
            logger.info(f"Generated profile for {len(data)} records")
            return profile
            
        except Exception as e:
            logger.error(f"Error generating profile: {str(e)}")
            raise

