"""
Mock Traffic Generator Module
Simulates network attacks for testing and demonstration purposes.

WARNING: This is for authorized testing only.
Only use on networks you own or have explicit permission to test.
"""

from scapy.all import IP, TCP, UDP, ICMP, Raw, send
from typing import Optional
import random
from datetime import datetime


class MockTrafficGenerator:
    """
    Generates simulated attack traffic for testing detection logic.
    """
    
    def __init__(self, target_ip: str, source_ip: Optional[str] = None):
        """
        Initialize mock traffic generator.
        
        Args:
            target_ip: IP address to target with simulated attacks
            source_ip: Source IP to spoof (if available)
        """
        self.target_ip = target_ip
        self.source_ip = source_ip or "192.168.1.100"
    
    def simulate_port_scan(self, 
                          num_ports: int = 20, 
                          ports: Optional[list] = None,
                          packet_delay: float = 0.01) -> int:
        """
        Simulate a port scan attack.
        Sends SYN packets to multiple ports rapidly.
        
        Args:
            num_ports: Number of ports to scan
            ports: Specific ports to scan (random if None)
            packet_delay: Delay between packets in seconds
            
        Returns:
            Number of packets sent
        """
        if ports is None:
            ports = random.sample(range(1, 65535), num_ports)
        else:
            ports = ports[:num_ports]
        
        print(f"[*] Simulating port scan to {self.target_ip}")
        print(f"    Target ports: {len(ports)}")
        
        packet_count = 0
        try:
            for port in ports:
                # Create SYN packet
                packet = IP(dst=self.target_ip)/TCP(dport=port, flags="S")
                send(packet, verbose=False)
                packet_count += 1
                
                # Optional delay to make it realistic
                if packet_delay > 0:
                    import time
                    time.sleep(packet_delay)
            
            print(f"[✓] Sent {packet_count} packets")
        except Exception as e:
            print(f"[ERROR] Port scan simulation failed: {e}")
        
        return packet_count
    
    def simulate_ping_sweep(self, 
                           num_hosts: int = 20,
                           packet_delay: float = 0.01) -> int:
        """
        Simulate an ICMP ping sweep attack.
        Sends ICMP echo requests to probe the network.
        
        Args:
            num_hosts: Number of hosts to probe
            packet_delay: Delay between packets in seconds
            
        Returns:
            Number of packets sent
        """
        print(f"[*] Simulating ICMP ping sweep")
        print(f"    Number of probes: {num_hosts}")
        
        packet_count = 0
        try:
            # Generate target IPs in same subnet as target
            base_ip = '.'.join(self.target_ip.split('.')[:3])
            
            for i in range(num_hosts):
                target_host = f"{base_ip}.{random.randint(1, 254)}"
                
                # Create ICMP echo request
                packet = IP(dst=target_host)/ICMP()
                send(packet, verbose=False)
                packet_count += 1
                
                if packet_delay > 0:
                    import time
                    time.sleep(packet_delay)
            
            print(f"[✓] Sent {packet_count} ICMP packets")
        except Exception as e:
            print(f"[ERROR] Ping sweep simulation failed: {e}")
        
        return packet_count
    
    def simulate_udp_flood(self,
                          port: int = 53,
                          num_packets: int = 100,
                          packet_delay: float = 0.001) -> int:
        """
        Simulate a UDP flood attack.
        
        Args:
            port: Target UDP port
            num_packets: Number of packets to send
            packet_delay: Delay between packets
            
        Returns:
            Number of packets sent
        """
        print(f"[*] Simulating UDP flood to {self.target_ip}:{port}")
        print(f"    Number of packets: {num_packets}")
        
        packet_count = 0
        try:
            for _ in range(num_packets):
                # Create UDP packet with random payload
                payload = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=256))
                packet = IP(dst=self.target_ip)/UDP(dport=port)/Raw(load=payload)
                send(packet, verbose=False)
                packet_count += 1
                
                if packet_delay > 0:
                    import time
                    time.sleep(packet_delay)
            
            print(f"[✓] Sent {packet_count} UDP packets")
        except Exception as e:
            print(f"[ERROR] UDP flood simulation failed: {e}")
        
        return packet_count


def demo_mock_traffic():
    """Demo function to show mock traffic generation."""
    print("=" * 60)
    print("Mock Traffic Generator - Demo")
    print("=" * 60)
    
    # Example usage (commented for safety)
    # target = "192.168.1.50"
    # generator = MockTrafficGenerator(target)
    
    # Uncomment to run simulations:
    # generator.simulate_port_scan(num_ports=15)
    # generator.simulate_ping_sweep(num_hosts=20)
    # generator.simulate_udp_flood(num_packets=50)


if __name__ == '__main__':
    demo_mock_traffic()
