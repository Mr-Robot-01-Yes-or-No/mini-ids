"""
Alert Logging Module
Persists security alerts to JSON and TXT log files simultaneously.
"""

import json
import os
from typing import List
from datetime import datetime
from modules.config import JSON_LOG_FILE, TXT_LOG_FILE, LOG_DIR
from modules.detection_engine import Alert


class AlertLogger:
    """
    Logs security alerts to both JSON and TXT formats.
    
    JSON format: Machine-readable, suitable for analysis and parsing
    TXT format: Human-readable, suitable for quick review
    """
    
    def __init__(self):
        """Initialize logger and ensure log directory exists."""
        os.makedirs(LOG_DIR, exist_ok=True)
        self.json_log_path = JSON_LOG_FILE
        self.txt_log_path = TXT_LOG_FILE
        self._initialize_json_log()
    
    def _initialize_json_log(self) -> None:
        """Initialize JSON log file if it doesn't exist."""
        if not os.path.exists(self.json_log_path):
            with open(self.json_log_path, 'w') as f:
                json.dump([], f, indent=2)
    
    def log_alert(self, alert: Alert) -> bool:
        """
        Log a single alert to both JSON and TXT files.
        
        Args:
            alert: Alert object to log
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            self._log_to_json(alert)
            self._log_to_txt(alert)
            return True
        except Exception as e:
            print(f"[ERROR] Failed to log alert: {e}")
            return False
    
    def _log_to_json(self, alert: Alert) -> None:
        """
        Append alert to JSON log file.
        
        Args:
            alert: Alert object to log
        """
        try:
            # Read existing alerts
            if os.path.exists(self.json_log_path):
                with open(self.json_log_path, 'r') as f:
                    alerts = json.load(f)
            else:
                alerts = []
            
            # Append new alert
            alerts.append(alert.to_dict())
            
            # Write back
            with open(self.json_log_path, 'w') as f:
                json.dump(alerts, f, indent=2)
        
        except Exception as e:
            print(f"[ERROR] JSON logging failed: {e}")
    
    def _log_to_txt(self, alert: Alert) -> None:
        """
        Append alert to TXT log file in human-readable format.
        
        Args:
            alert: Alert object to log
        """
        try:
            timestamp = alert.timestamp.strftime('%Y-%m-%d %H:%M:%S')
            
            # Format based on alert type
            if alert.alert_type == 'PORT_SCAN':
                ports = alert.data.get('unique_ports', 0)
                line = f"[{timestamp}] [{alert.severity}] {alert.alert_type} - " \
                       f"Source: {alert.source_ip} - Unique Ports: {ports}"
            
            elif alert.alert_type == 'PING_SWEEP':
                icmp_count = alert.data.get('icmp_requests', 0)
                line = f"[{timestamp}] [{alert.severity}] {alert.alert_type} - " \
                       f"Source: {alert.source_ip} - ICMP Requests: {icmp_count}"
            
            elif alert.alert_type == 'TRAFFIC_SPIKE':
                ppm = alert.data.get('packets_per_minute', 0)
                line = f"[{timestamp}] [{alert.severity}] {alert.alert_type} - " \
                       f"Source: {alert.source_ip} - Packets/Min: {ppm}"
            
            else:
                line = f"[{timestamp}] [{alert.severity}] {alert.alert_type} - " \
                       f"Source: {alert.source_ip}"
            
            # Append to file
            with open(self.txt_log_path, 'a') as f:
                f.write(line + '\n')
        
        except Exception as e:
            print(f"[ERROR] TXT logging failed: {e}")
    
    @staticmethod
    def read_json_logs() -> List[dict]:
        """
        Read all alerts from JSON log file.
        
        Returns:
            List of alert dictionaries
        """
        try:
            if os.path.exists(JSON_LOG_FILE):
                with open(JSON_LOG_FILE, 'r') as f:
                    return json.load(f)
            return []
        except Exception as e:
            print(f"[ERROR] Failed to read JSON logs: {e}")
            return []
    
    @staticmethod
    def read_txt_logs() -> List[str]:
        """
        Read all alerts from TXT log file.
        
        Returns:
            List of alert strings (one per line)
        """
        try:
            if os.path.exists(TXT_LOG_FILE):
                with open(TXT_LOG_FILE, 'r') as f:
                    return [line.strip() for line in f if line.strip()]
            return []
        except Exception as e:
            print(f"[ERROR] Failed to read TXT logs: {e}")
            return []
    
    @staticmethod
    def get_log_stats() -> dict:
        """
        Get statistics about logged alerts.
        
        Returns:
            Dictionary with alert statistics
        """
        alerts = AlertLogger.read_json_logs()
        
        alert_types = {}
        severities = {}
        
        for alert in alerts:
            alert_type = alert.get('alert_type', 'UNKNOWN')
            severity = alert.get('severity', 'UNKNOWN')
            
            alert_types[alert_type] = alert_types.get(alert_type, 0) + 1
            severities[severity] = severities.get(severity, 0) + 1
        
        return {
            'total_alerts': len(alerts),
            'by_type': alert_types,
            'by_severity': severities,
            'log_file_size_json': os.path.getsize(JSON_LOG_FILE) if os.path.exists(JSON_LOG_FILE) else 0,
            'log_file_size_txt': os.path.getsize(TXT_LOG_FILE) if os.path.exists(TXT_LOG_FILE) else 0
        }
