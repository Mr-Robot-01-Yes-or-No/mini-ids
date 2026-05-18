"""
Log Parser Module
Analyzes and reports on historical alert data from JSON/TXT logs.
"""

import json
from typing import List, Dict, Optional
from datetime import datetime
from modules.alert_logger import AlertLogger


class LogParser:
    """
    Parse and analyze security alerts from log files.
    Useful for post-incident analysis and trend reporting.
    """
    
    @staticmethod
    def parse_json_logs() -> List[Dict]:
        """
        Parse JSON log file.
        
        Returns:
            List of alert dictionaries
        """
        return AlertLogger.read_json_logs()
    
    @staticmethod
    def get_alerts_by_type() -> Dict[str, int]:
        """
        Get alert count grouped by type.
        
        Returns:
            Dictionary {alert_type: count}
        """
        alerts = LogParser.parse_json_logs()
        counts = {}
        
        for alert in alerts:
            alert_type = alert.get('alert_type', 'UNKNOWN')
            counts[alert_type] = counts.get(alert_type, 0) + 1
        
        return counts
    
    @staticmethod
    def get_alerts_by_severity() -> Dict[str, int]:
        """
        Get alert count grouped by severity.
        
        Returns:
            Dictionary {severity: count}
        """
        alerts = LogParser.parse_json_logs()
        counts = {}
        
        for alert in alerts:
            severity = alert.get('severity', 'UNKNOWN')
            counts[severity] = counts.get(severity, 0) + 1
        
        return counts
    
    @staticmethod
    def get_top_source_ips(limit: int = 10) -> List[tuple]:
        """
        Get most frequently alerting source IPs.
        
        Args:
            limit: Number of IPs to return
            
        Returns:
            List of (IP, alert_count) tuples
        """
        alerts = LogParser.parse_json_logs()
        ip_counts = {}
        
        for alert in alerts:
            src_ip = alert.get('source_ip', 'UNKNOWN')
            ip_counts[src_ip] = ip_counts.get(src_ip, 0) + 1
        
        sorted_ips = sorted(ip_counts.items(), key=lambda x: x[1], reverse=True)
        return sorted_ips[:limit]
    
    @staticmethod
    def get_alerts_by_date(date_str: str) -> List[Dict]:
        """
        Get all alerts from a specific date.
        
        Args:
            date_str: Date in YYYY-MM-DD format
            
        Returns:
            List of alerts from that date
        """
        alerts = LogParser.parse_json_logs()
        result = []
        
        for alert in alerts:
            alert_time = alert.get('timestamp', '')[:10]
            if alert_time == date_str:
                result.append(alert)
        
        return result
    
    @staticmethod
    def generate_summary_report() -> Dict:
        """
        Generate comprehensive summary report of all logged alerts.
        
        Returns:
            Dictionary with summary statistics
        """
        alerts = LogParser.parse_json_logs()
        
        return {
            'total_alerts': len(alerts),
            'by_type': LogParser.get_alerts_by_type(),
            'by_severity': LogParser.get_alerts_by_severity(),
            'top_ips': LogParser.get_top_source_ips(10),
            'log_stats': AlertLogger.get_log_stats()
        }


if __name__ == '__main__':
    # Demo: Print summary report
    print("\n" + "=" * 60)
    print("Alert Log Summary Report")
    print("=" * 60)
    
    report = LogParser.generate_summary_report()
    print(f"\nTotal Alerts: {report['total_alerts']}")
    
    print("\nBy Type:")
    for alert_type, count in report['by_type'].items():
        print(f"  {alert_type}: {count}")
    
    print("\nBy Severity:")
    for severity, count in report['by_severity'].items():
        print(f"  {severity}: {count}")
    
    print("\nTop 5 Suspicious IPs:")
    for ip, count in report['top_ips'][:5]:
        print(f"  {ip}: {count} alerts")
