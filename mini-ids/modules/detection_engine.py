"""
Detection Engine Module
Analyzes packets and identifies suspicious behaviors based on configurable thresholds.
"""

from collections import defaultdict, deque
from typing import Dict, Optional, List
from datetime import datetime, timedelta
from modules.config import (
    PORT_SCAN_THRESHOLD,
    PORT_SCAN_TIME_WINDOW,
    PING_SWEEP_THRESHOLD,
    PING_SWEEP_TIME_WINDOW,
    SUSPICIOUS_TRAFFIC_THRESHOLD,
    TRAFFIC_ANALYSIS_WINDOW,
)


class Alert:
    """Represents a security alert."""
    
    def __init__(self, 
                 alert_type: str, 
                 severity: str, 
                 source_ip: str,
                 data: Dict,
                 timestamp: Optional[datetime] = None):
        """
        Initialize an alert.
        
        Args:
            alert_type: Type of threat (PORT_SCAN, PING_SWEEP, etc.)
            severity: Severity level (LOW, MEDIUM, HIGH, CRITICAL)
            source_ip: Source IP of suspicious traffic
            data: Additional alert data
            timestamp: Alert timestamp
        """
        self.alert_type = alert_type
        self.severity = severity
        self.source_ip = source_ip
        self.data = data
        self.timestamp = timestamp or datetime.now()
    
    def to_dict(self) -> Dict:
        """Convert alert to dictionary."""
        return {
            'timestamp': self.timestamp.isoformat(),
            'alert_type': self.alert_type,
            'severity': self.severity,
            'source_ip': self.source_ip,
            'data': self.data
        }


class DetectionEngine:
    """
    Analyzes packet data and detects suspicious behaviors:
    - Port scanning activity
    - ICMP ping sweeps
    - Traffic anomalies
    """
    
    def __init__(self):
        """Initialize detection engine with tracking structures."""
        # Port scan tracking: {src_ip: {dst_port: [timestamps]}}
        self.port_access_history = defaultdict(lambda: defaultdict(deque))
        
        # ICMP tracking: {src_ip: [timestamps]}
        self.icmp_history = defaultdict(deque)
        
        # Traffic volume: {src_ip: [timestamps]}
        self.traffic_volume = defaultdict(deque)
        
        # Suspicious IPs and their alert counts
        self.suspicious_ips = defaultdict(int)
        
        # Alert history
        self.alerts = deque(maxlen=1000)
    
    def analyze_packet(self, packet_info: Dict) -> Optional[Alert]:
        """
        Analyze a packet and check for suspicious patterns.
        
        Args:
            packet_info: Dictionary from packet_capture.parse_packet()
            
        Returns:
            Alert object if threat detected, None otherwise
        """
        if not packet_info:
            return None
        
        current_time = datetime.now()
        src_ip = packet_info['src_ip']
        protocol = packet_info['protocol']
        
        # Track traffic volume for this source
        self.traffic_volume[src_ip].append(current_time)
        
        # Detect based on protocol
        if protocol == 'TCP':
            return self._check_port_scan(src_ip, packet_info, current_time)
        elif protocol == 'ICMP':
            return self._check_ping_sweep(src_ip, packet_info, current_time)
        elif protocol == 'UDP':
            return self._check_udp_anomaly(src_ip, packet_info, current_time)
        
        return None
    
    def _check_port_scan(self, src_ip: str, packet_info: Dict, current_time: datetime) -> Optional[Alert]:
        """
        Detect port scanning activity.
        Port scan = rapid connections to multiple unique ports.
        """
        dst_port = packet_info.get('dst_port')
        if not dst_port:
            return None
        
        # Add port to access history
        self.port_access_history[src_ip][dst_port].append(current_time)
        
        # Clean old entries outside time window
        time_threshold = current_time - timedelta(seconds=PORT_SCAN_TIME_WINDOW)
        for port in list(self.port_access_history[src_ip].keys()):
            while self.port_access_history[src_ip][port] and \
                  self.port_access_history[src_ip][port][0] < time_threshold:
                self.port_access_history[src_ip][port].popleft()
        
        # Count unique ports accessed in time window
        unique_ports = len(self.port_access_history[src_ip])
        
        # Check threshold
        if unique_ports >= PORT_SCAN_THRESHOLD:
            ports_list = list(self.port_access_history[src_ip].keys())
            alert = Alert(
                alert_type='PORT_SCAN',
                severity='HIGH',
                source_ip=src_ip,
                data={
                    'unique_ports': unique_ports,
                    'ports_scanned': ports_list[:20],  # Limit to first 20
                    'time_window_seconds': PORT_SCAN_TIME_WINDOW,
                    'threshold': PORT_SCAN_THRESHOLD
                },
                timestamp=current_time
            )
            self.alerts.append(alert)
            self.suspicious_ips[src_ip] += 1
            return alert
        
        return None
    
    def _check_ping_sweep(self, src_ip: str, packet_info: Dict, current_time: datetime) -> Optional[Alert]:
        """
        Detect ICMP echo sweep activity.
        Ping sweep = rapid ICMP echo requests to probe network.
        """
        flags = packet_info.get('flags', '')
        
        # Only count ICMP Echo Requests (Type=8)
        if 'Type=8' not in str(flags):
            return None
        
        self.icmp_history[src_ip].append(current_time)
        
        # Clean old entries outside time window
        time_threshold = current_time - timedelta(seconds=PING_SWEEP_TIME_WINDOW)
        while self.icmp_history[src_ip] and self.icmp_history[src_ip][0] < time_threshold:
            self.icmp_history[src_ip].popleft()
        
        # Count ICMP requests in time window
        icmp_count = len(self.icmp_history[src_ip])
        
        # Check threshold
        if icmp_count >= PING_SWEEP_THRESHOLD:
            alert = Alert(
                alert_type='PING_SWEEP',
                severity='MEDIUM',
                source_ip=src_ip,
                data={
                    'icmp_requests': icmp_count,
                    'time_window_seconds': PING_SWEEP_TIME_WINDOW,
                    'threshold': PING_SWEEP_THRESHOLD
                },
                timestamp=current_time
            )
            self.alerts.append(alert)
            self.suspicious_ips[src_ip] += 1
            return alert
        
        return None
    
    def _check_udp_anomaly(self, src_ip: str, packet_info: Dict, current_time: datetime) -> Optional[Alert]:
        """
        Detect unusual UDP traffic patterns.
        Currently monitors for unusual volume spikes.
        """
        # This is a placeholder for future UDP-specific detection
        # (e.g., DNS amplification, NTP reflection, etc.)
        return None
    
    def check_traffic_anomaly(self, src_ip: str, current_time: datetime) -> Optional[Alert]:
        """
        Detect traffic volume anomalies.
        Useful for detecting data exfiltration or DDoS patterns.
        """
        # Clean old traffic entries
        time_threshold = current_time - timedelta(seconds=TRAFFIC_ANALYSIS_WINDOW)
        while self.traffic_volume[src_ip] and self.traffic_volume[src_ip][0] < time_threshold:
            self.traffic_volume[src_ip].popleft()
        
        # Calculate packets per minute
        packet_count = len(self.traffic_volume[src_ip])
        packets_per_minute = (packet_count / TRAFFIC_ANALYSIS_WINDOW) * 60
        
        # Check threshold
        if packets_per_minute >= SUSPICIOUS_TRAFFIC_THRESHOLD:
            alert = Alert(
                alert_type='TRAFFIC_SPIKE',
                severity='MEDIUM',
                source_ip=src_ip,
                data={
                    'packets_per_minute': int(packets_per_minute),
                    'total_packets': packet_count,
                    'time_window_seconds': TRAFFIC_ANALYSIS_WINDOW,
                    'threshold': SUSPICIOUS_TRAFFIC_THRESHOLD
                },
                timestamp=current_time
            )
            self.alerts.append(alert)
            self.suspicious_ips[src_ip] += 1
            return alert
        
        return None
    
    def get_statistics(self) -> Dict:
        """
        Get current detection statistics.
        
        Returns:
            Dictionary with alert counts and suspicious IPs
        """
        alert_types = defaultdict(int)
        severity_counts = defaultdict(int)
        
        for alert in self.alerts:
            alert_types[alert.alert_type] += 1
            severity_counts[alert.severity] += 1
        
        return {
            'total_alerts': len(self.alerts),
            'by_type': dict(alert_types),
            'by_severity': dict(severity_counts),
            'suspicious_ips': dict(self.suspicious_ips),
            'unique_suspicious_ips': len(self.suspicious_ips)
        }
    
    def get_alerts(self, limit: Optional[int] = None) -> List[Alert]:
        """
        Get recent alerts.
        
        Args:
            limit: Maximum number of alerts to return
            
        Returns:
            List of Alert objects (most recent first)
        """
        alerts_list = list(self.alerts)
        alerts_list.reverse()  # Most recent first
        return alerts_list[:limit] if limit else alerts_list
    
    def get_top_suspicious_ips(self, limit: int = 5) -> List[tuple]:
        """
        Get most suspicious source IPs.
        
        Args:
            limit: Number of top IPs to return
            
        Returns:
            List of (IP, alert_count) tuples sorted by alert count
        """
        sorted_ips = sorted(self.suspicious_ips.items(), 
                          key=lambda x: x[1], 
                          reverse=True)
        return sorted_ips[:limit]
