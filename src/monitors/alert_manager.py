"""
Alert Manager
Manages alerts for data quality issues
"""

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import requests

logger = logging.getLogger(__name__)


class AlertManager:
    """Manage and send alerts for data quality issues"""
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize alert manager
        
        Args:
            config: Alert configuration dictionary
        """
        self.config = config or {}
        self.alert_history = []
    
    def send_alert(
        self,
        message: str,
        severity: str = 'error',
        channel: Optional[str] = None
    ) -> bool:
        """
        Send alert through configured channels
        
        Args:
            message: Alert message
            severity: Alert severity ('error', 'warning', 'info')
            channel: Specific channel to use (None = all configured)
            
        Returns:
            True if alert sent successfully
        """
        success = True
        
        # Email alerts
        if self.config.get('email', {}).get('enabled', False) and (not channel or channel == 'email'):
            success &= self._send_email_alert(message, severity)
        
        # Slack alerts
        if self.config.get('slack', {}).get('enabled', False) and (not channel or channel == 'slack'):
            success &= self._send_slack_alert(message, severity)
        
        # Log alert
        self.alert_history.append({
            'message': message,
            'severity': severity,
            'timestamp': datetime.now().isoformat(),
            'success': success
        })
        
        return success
    
    def _send_email_alert(self, message: str, severity: str) -> bool:
        """Send email alert"""
        try:
            email_config = self.config.get('email', {})
            # Implementation would use SMTP or email service
            logger.info(f"Email alert ({severity}): {message}")
            return True
        except Exception as e:
            logger.error(f"Error sending email alert: {str(e)}")
            return False
    
    def _send_slack_alert(self, message: str, severity: str) -> bool:
        """Send Slack alert"""
        try:
            slack_config = self.config.get('slack', {})
            webhook_url = slack_config.get('webhook_url')
            
            if not webhook_url:
                logger.warning("Slack webhook URL not configured")
                return False
            
            # Determine color based on severity
            color_map = {
                'error': '#ef4444',
                'warning': '#f59e0b',
                'info': '#3b82f6'
            }
            color = color_map.get(severity, '#6b7280')
            
            payload = {
                'text': f'Data Quality Alert ({severity.upper()})',
                'attachments': [{
                    'color': color,
                    'text': message,
                    'footer': 'Data Quality Framework',
                    'ts': int(datetime.now().timestamp())
                }]
            }
            
            response = requests.post(webhook_url, json=payload, timeout=10)
            response.raise_for_status()
            
            logger.info(f"Slack alert sent: {message}")
            return True
            
        except Exception as e:
            logger.error(f"Error sending Slack alert: {str(e)}")
            return False

