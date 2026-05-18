"""
Packet Capture Module
Handles live network packet sniffing with Scapy, permission checking, and packet parsing.
"""

import os
import sys
from typing import Dict, Optional, Callable
from scapy.all import sniff, IP, TCP, UDP, ICMP
from modules.config import PACKET_BUFFER_SIZE, FILTER_EXPRESSION, CAPTURE_TIMEOUT


class PacketCaptureError(Exception):
    """Custom exception for packet capture errors."""
    pass


class PacketCapture:
    """
    Responsible for:
    - Checking system privileges (sudo/admin)
    - Capturing live packets using Scapy
    - Parsing packet information
    - Passing packets to detection engine via queue
    """
    
    def __init__(self):
        """Initialize packet capture module."""
        self.is_capturing = False
        self.packet_count = 0
        
    @staticmethod
    def check_privileges() -> bool:
        """
        Verify user has sufficient privileges for packet capture.
        
        Returns:
            bool: True if running with admin/sudo, False otherwise
        """
        if os.name == 'nt':  # Windows
            try:
                import ctypes
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            except Exception:
                return False
        else:  # Linux/Unix
            return os.geteuid() == 0
    
    @staticmethod
    def parse_packet(packet) -> Optional[Dict]:
        """
        Extract relevant information from a packet.
        
        Args:
            packet: Scapy packet object
            
        Returns:
            Dict with packet info or None if not IP packet
        """
        try:
            if not packet.haslayer(IP):
                return None
            
            ip_layer = packet[IP]
            src_ip = ip_layer.src
            dst_ip = ip_layer.dst
            protocol = None
            src_port = None
            dst_port = None
            flags = None
            
            # TCP packet
            if packet.haslayer(TCP):
                protocol = 'TCP'
                tcp_layer = packet[TCP]
                src_port = tcp_layer.sport
                dst_port = tcp_layer.dport
                flags = tcp_layer.flags
            
            # UDP packet
            elif packet.haslayer(UDP):
                protocol = 'UDP'
                udp_layer = packet[UDP]
                src_port = udp_layer.sport
                dst_port = udp_layer.dport
            
            # ICMP packet
            elif packet.haslayer(ICMP):
                protocol = 'ICMP'
                icmp_layer = packet[ICMP]
                # ICMP type: 8 = Echo Request, 0 = Echo Reply
                flags = f"Type={icmp_layer.type}"
            
            else:
                protocol = 'OTHER'
            
            return {
                'src_ip': src_ip,
                'dst_ip': dst_ip,
                'protocol': protocol,
                'src_port': src_port,
                'dst_port': dst_port,
                'flags': flags,
                'size': len(packet),
                'raw_packet': packet
            }
        
        except Exception as e:
            print(f"[ERROR] Failed to parse packet: {e}")
            return None
    
    def start_capture(self, 
                     packet_callback: Callable, 
                     interface: Optional[str] = None,
                     packet_count: int = 0) -> None:
        """
        Begin capturing packets from network interface.
        
        Args:
            packet_callback: Function to call for each captured packet
            interface: Network interface to sniff on (None = all interfaces)
            packet_count: Number of packets to capture (0 = infinite)
            
        Raises:
            PacketCaptureError: If packet capture fails
        """
        if not self.check_privileges():
            raise PacketCaptureError(
                "Error: This program requires root/admin privileges.\n"
                "Linux: Run with 'sudo python3 main.py'\n"
                "Windows: Run as Administrator"
            )
        
        try:
            self.is_capturing = True
            print(f"[*] Starting packet capture on {interface or 'all interfaces'}...")
            
            sniff(
                prn=packet_callback,
                filter=FILTER_EXPRESSION,
                iface=interface,
                store=False,
                timeout=CAPTURE_TIMEOUT,
                stop_filter=lambda x: not self.is_capturing
            )
        
        except PermissionError as e:
            raise PacketCaptureError(f"Permission denied: {e}")
        except Exception as e:
            raise PacketCaptureError(f"Packet capture failed: {e}")
    
    def stop_capture(self) -> None:
        """Signal packet capture to stop."""
        self.is_capturing = False
    
    @staticmethod
    def get_system_interfaces() -> list:
        """
        Get list of available network interfaces.
        
        Returns:
            List of interface names
        """
        try:
            from scapy.arch import get_if_list
            return get_if_list()
        except Exception as e:
            print(f"[ERROR] Could not get interfaces: {e}")
            return []
