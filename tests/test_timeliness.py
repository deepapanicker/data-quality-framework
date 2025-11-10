"""
Unit tests for TimelinessValidator
"""

import pytest
import pandas as pd
from datetime import datetime, timedelta
from src.validators.timeliness import TimelinessValidator


class TestTimelinessValidator:
    """Test cases for TimelinessValidator"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.validator = TimelinessValidator()
    
    def test_check_freshness_recent_data(self):
        """Test freshness check with recent data"""
        now = datetime.now()
        data = pd.DataFrame({
            'updated_at': [
                (now - timedelta(hours=1)).isoformat(),
                (now - timedelta(hours=2)).isoformat(),
                (now - timedelta(hours=3)).isoformat()
            ]
        })
        
        result = self.validator.validate(
            data,
            rules=['freshness'],
            config={'freshness_rules': {'updated_at': 24}}  # 24 hours max age
        )
        
        assert result['passed'] is True
    
    def test_check_freshness_stale_data(self):
        """Test freshness check with stale data"""
        now = datetime.now()
        data = pd.DataFrame({
            'updated_at': [
                (now - timedelta(hours=1)).isoformat(),
                (now - timedelta(hours=25)).isoformat(),  # Stale
                (now - timedelta(hours=3)).isoformat()
            ]
        })
        
        result = self.validator.validate(
            data,
            rules=['freshness'],
            config={'freshness_rules': {'updated_at': 24}}  # 24 hours max age
        )
        
        assert result['passed'] is False
        assert len(result['errors']) > 0

