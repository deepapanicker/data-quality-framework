"""
HTML Reporter
Generates HTML reports for data quality validation results
"""

import logging
from typing import Dict, Any
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class HTMLReporter:
    """Generate HTML reports for data quality results"""
    
    def generate_report(
        self,
        validation_results: Dict[str, Any],
        output_path: str = 'reports/quality_report.html',
        title: str = 'Data Quality Report'
    ) -> str:
        """
        Generate HTML report from validation results
        
        Args:
            validation_results: Dictionary containing validation results
            output_path: Path to save the HTML report
            title: Report title
            
        Returns:
            Path to generated report
        """
        try:
            # Ensure reports directory exists
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)
            
            html_content = self._generate_html(validation_results, title)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            logger.info(f"HTML report generated: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating HTML report: {str(e)}")
            raise
    
    def _generate_html(self, results: Dict[str, Any], title: str) -> str:
        """Generate HTML content"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Determine overall status
        overall_status = 'PASSED' if results.get('passed', False) else 'FAILED'
        status_color = '#10b981' if overall_status == 'PASSED' else '#ef4444'
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: #f9fafb;
            padding: 2rem;
            color: #1f2937;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 8px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
        }}
        .header h1 {{
            font-size: 2rem;
            margin-bottom: 0.5rem;
        }}
        .header .timestamp {{
            opacity: 0.9;
            font-size: 0.9rem;
        }}
        .status-badge {{
            display: inline-block;
            padding: 0.5rem 1rem;
            border-radius: 0.375rem;
            font-weight: 600;
            margin-top: 1rem;
            background: {status_color};
            color: white;
        }}
        .content {{
            padding: 2rem;
        }}
        .section {{
            margin-bottom: 2rem;
        }}
        .section h2 {{
            font-size: 1.5rem;
            margin-bottom: 1rem;
            color: #374151;
            border-bottom: 2px solid #e5e7eb;
            padding-bottom: 0.5rem;
        }}
        .error-list, .warning-list {{
            list-style: none;
            margin: 1rem 0;
        }}
        .error-list li {{
            background: #fef2f2;
            border-left: 4px solid #ef4444;
            padding: 0.75rem 1rem;
            margin-bottom: 0.5rem;
            border-radius: 0.25rem;
        }}
        .warning-list li {{
            background: #fffbeb;
            border-left: 4px solid #f59e0b;
            padding: 0.75rem 1rem;
            margin-bottom: 0.5rem;
            border-radius: 0.25rem;
        }}
        .statistics {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin-top: 1rem;
        }}
        .stat-card {{
            background: #f9fafb;
            padding: 1rem;
            border-radius: 0.5rem;
            border: 1px solid #e5e7eb;
        }}
        .stat-card .label {{
            font-size: 0.875rem;
            color: #6b7280;
            margin-bottom: 0.25rem;
        }}
        .stat-card .value {{
            font-size: 1.5rem;
            font-weight: 600;
            color: #1f2937;
        }}
        .summary {{
            background: #f9fafb;
            padding: 1.5rem;
            border-radius: 0.5rem;
            margin-bottom: 2rem;
        }}
        .summary-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 1rem;
            margin-top: 1rem;
        }}
        .summary-item {{
            text-align: center;
        }}
        .summary-item .label {{
            font-size: 0.875rem;
            color: #6b7280;
            margin-bottom: 0.25rem;
        }}
        .summary-item .value {{
            font-size: 1.25rem;
            font-weight: 600;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title}</h1>
            <div class="timestamp">Generated: {timestamp}</div>
            <div class="status-badge">Status: {overall_status}</div>
        </div>
        <div class="content">
            {self._generate_summary(results)}
            {self._generate_errors_section(results)}
            {self._generate_warnings_section(results)}
            {self._generate_statistics_section(results)}
        </div>
    </div>
</body>
</html>
"""
        return html
    
    def _generate_summary(self, results: Dict[str, Any]) -> str:
        """Generate summary section"""
        passed = results.get('passed', False)
        errors_count = len(results.get('errors', []))
        warnings_count = len(results.get('warnings', []))
        records_validated = results.get('statistics', {}).get('records_validated', 0)
        records_passed = results.get('statistics', {}).get('records_passed', records_validated)
        
        return f"""
            <div class="summary">
                <h2>Summary</h2>
                <div class="summary-grid">
                    <div class="summary-item">
                        <div class="label">Overall Status</div>
                        <div class="value" style="color: {'#10b981' if passed else '#ef4444'}">
                            {'✅ PASSED' if passed else '❌ FAILED'}
                        </div>
                    </div>
                    <div class="summary-item">
                        <div class="label">Records Validated</div>
                        <div class="value">{records_validated}</div>
                    </div>
                    <div class="summary-item">
                        <div class="label">Records Passed</div>
                        <div class="value">{records_passed}</div>
                    </div>
                    <div class="summary-item">
                        <div class="label">Errors</div>
                        <div class="value" style="color: #ef4444">{errors_count}</div>
                    </div>
                    <div class="summary-item">
                        <div class="label">Warnings</div>
                        <div class="value" style="color: #f59e0b">{warnings_count}</div>
                    </div>
                </div>
            </div>
        """
    
    def _generate_errors_section(self, results: Dict[str, Any]) -> str:
        """Generate errors section"""
        errors = results.get('errors', [])
        if not errors:
            return ""
        
        error_items = ''.join([f'<li>{error}</li>' for error in errors])
        return f"""
            <div class="section">
                <h2>Errors ({len(errors)})</h2>
                <ul class="error-list">
                    {error_items}
                </ul>
            </div>
        """
    
    def _generate_warnings_section(self, results: Dict[str, Any]) -> str:
        """Generate warnings section"""
        warnings = results.get('warnings', [])
        if not warnings:
            return ""
        
        warning_items = ''.join([f'<li>{warning}</li>' for warning in warnings])
        return f"""
            <div class="section">
                <h2>Warnings ({len(warnings)})</h2>
                <ul class="warning-list">
                    {warning_items}
                </ul>
            </div>
        """
    
    def _generate_statistics_section(self, results: Dict[str, Any]) -> str:
        """Generate statistics section"""
        statistics = results.get('statistics', {})
        if not statistics:
            return ""
        
        stat_cards = ''
        for key, value in statistics.items():
            stat_cards += f"""
                <div class="stat-card">
                    <div class="label">{key.replace('_', ' ').title()}</div>
                    <div class="value">{value}</div>
                </div>
            """
        
        return f"""
            <div class="section">
                <h2>Statistics</h2>
                <div class="statistics">
                    {stat_cards}
                </div>
            </div>
        """

