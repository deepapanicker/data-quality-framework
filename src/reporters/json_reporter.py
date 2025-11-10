"""
JSON Reporter
Generates JSON reports for data quality validation results
"""

import json
import logging
from typing import Dict, Any
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class JSONReporter:
    """Generate JSON reports for data quality results"""
    
    def generate_report(
        self,
        validation_results: Dict[str, Any],
        output_path: str = 'reports/quality_report.json'
    ) -> str:
        """
        Generate JSON report from validation results
        
        Args:
            validation_results: Dictionary containing validation results
            output_path: Path to save the JSON report
            
        Returns:
            Path to generated report
        """
        try:
            # Ensure reports directory exists
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            # Add metadata
            report = {
                'metadata': {
                    'generated_at': datetime.now().isoformat(),
                    'version': '1.0.0'
                },
                'results': validation_results
            }
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            
            logger.info(f"JSON report generated: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating JSON report: {str(e)}")
            raise

