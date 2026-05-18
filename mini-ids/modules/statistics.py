"""
Statistics Aggregation Module
Tracks and aggregates traffic statistics for dashboard display.
"""

from collections import defaultdict, deque
from typing import Dict, List
from datetime import datetime, timedelta


class TrafficStatistics:
    """Aggregates traffic statistics for display and analysis."""
    
    def __init__(self):
        """Initialize statistics tracker."""
        self.protocol_count = defaultdict(int)
        self.source_ips = defaultdict(int)
        self.destination_ips = defaultdict(int)
        self.top_ports = defaultdict(int)
        self.traffic_timeline = deque(maxlen=300)  # Last 5 minutes at 1-second intervals
        self.total_packets = 0
        self.start_time = datetime.now()
    
    def process_packet(self, packet_info: Dict) -> None:
        """
        Process packet statistics.
        
        Args:
            packet_info: Dictionary from packet_capture.parse_packet()
        """
        if not packet_info:
            return
        
        self.total_packets += 1
        
        # Count by protocol
        protocol = packet_info.get('protocol', 'UNKNOWN')
        self.protocol_count[protocol] += 1
        
        # Count by source IP
        src_ip = packet_info.get('src_ip')
        if src_ip:
            self.source_ips[src_ip] += 1
        
        # Count by destination IP
        dst_ip = packet_info.get('dst_ip')
        if dst_ip:
            self.destination_ips[dst_ip] += 1
        
        # Count by port
        dst_port = packet_info.get('dst_port')
        if dst_port:
            self.top_ports[dst_port] += 1
        
        # Add to timeline
        current_minute = datetime.now()
        if not self.traffic_timeline or self.traffic_timeline[-1][0] != current_minute.replace(second=0, microsecond=0):
            self.traffic_timeline.append([current_minute.replace(second=0, microsecond=0), 0])
        
        if self.traffic_timeline:
            self.traffic_timeline[-1][1] += 1
    
    def get_protocol_stats(self) -> Dict[str, int]:
        """Get packet count by protocol."""
        return dict(self.protocol_count)
    
    def get_top_source_ips(self, limit: int = 5) -> List[tuple]:
        """
        Get top source IPs by packet count.
        
        Args:
            limit: Number of IPs to return
            
        Returns:
            List of (IP, count) tuples
        """
        sorted_ips = sorted(self.source_ips.items(), 
                          key=lambda x: x[1], 
                          reverse=True)
        return sorted_ips[:limit]
    
    def get_top_destination_ips(self, limit: int = 5) -> List[tuple]:
        """
        Get top destination IPs by packet count.
        
        Args:
            limit: Number of IPs to return
            
        Returns:
            List of (IP, count) tuples
        """
        sorted_ips = sorted(self.destination_ips.items(), 
                          key=lambda x: x[1], 
                          reverse=True)
        return sorted_ips[:limit]
    
    def get_top_ports(self, limit: int = 5) -> List[tuple]:
        """
        Get most accessed ports.
        
        Args:
            limit: Number of ports to return
            
        Returns:
            List of (port, count) tuples
        """
        sorted_ports = sorted(self.top_ports.items(), 
                            key=lambda x: x[1], 
                            reverse=True)
        return sorted_ports[:limit]
    
    def get_packets_per_second(self) -> float:
        """
        Calculate packets per second since start.
        
        Returns:
            Float representing packets/second
        """
        elapsed = (datetime.now() - self.start_time).total_seconds()
        if elapsed < 1:
            return 0
        return self.total_packets / elapsed
    
    def get_summary(self) -> Dict:
        """
        Get comprehensive statistics summary.
        
        Returns:
            Dictionary with all statistics
        """
        return {
            'total_packets': self.total_packets,
            'protocols': self.get_protocol_stats(),
            'tcp_count': self.protocol_count.get('TCP', 0),
            'udp_count': self.protocol_count.get('UDP', 0),
            'icmp_count': self.protocol_count.get('ICMP', 0),
            'other_count': self.protocol_count.get('OTHER', 0),
            'unique_source_ips': len(self.source_ips),
            'unique_dest_ips': len(self.destination_ips),
            'top_source_ips': self.get_top_source_ips(5),
            'top_dest_ips': self.get_top_destination_ips(5),
            'top_ports': self.get_top_ports(5),
            'packets_per_second': self.get_packets_per_second(),
            'uptime_seconds': (datetime.now() - self.start_time).total_seconds()
        }
