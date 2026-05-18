"""
Mini IDS - Main Entry Point
Real-Time Intrusion Detection System with multi-threaded architecture.

Architecture:
- Thread 1: Packet Capture → packet_queue
- Thread 2: Detection Engine → alert_queue  
- Thread 3: Dashboard UI + Alert Logging
"""

import sys
import signal
import threading
import queue
from typing import Optional
from time import sleep

# Import modules
from modules.config import validate_thresholds, MAX_QUEUE_SIZE, DASHBOARD_REFRESH_RATE
from modules.packet_capture import PacketCapture, PacketCaptureError
from modules.detection_engine import DetectionEngine
from modules.statistics import TrafficStatistics
from modules.alert_logger import AlertLogger
from modules.dashboard import Dashboard


class MiniIDS:
    """
    Main IDS coordinator managing all threads and system lifecycle.
    """
    
    def __init__(self):
        """Initialize the IDS system."""
        self.running = False
        self.packet_queue = queue.Queue(maxsize=MAX_QUEUE_SIZE)
        self.alert_queue = queue.Queue(maxsize=MAX_QUEUE_SIZE)
        
        # Initialize modules
        self.packet_capture = PacketCapture()
        self.detection_engine = DetectionEngine()
        self.statistics = TrafficStatistics()
        self.alert_logger = AlertLogger()
        self.dashboard = Dashboard()
        
        # Threads
        self.capture_thread: Optional[threading.Thread] = None
        self.detection_thread: Optional[threading.Thread] = None
        self.dashboard_thread: Optional[threading.Thread] = None
    
    def setup_signal_handlers(self) -> None:
        """Register signal handlers for graceful shutdown."""
        signal.signal(signal.SIGINT, self._handle_shutdown)
        if hasattr(signal, 'SIGTERM'):
            signal.signal(signal.SIGTERM, self._handle_shutdown)
    
    def _handle_shutdown(self, signum, frame):
        """Handle shutdown signal."""
        print("\n\n[*] Shutting down gracefully...")
        self.running = False
    
    def start_packet_capture_thread(self) -> None:
        """Thread 1: Continuous packet capture."""
        def capture_worker():
            """Worker function for packet capture thread."""
            try:
                def packet_callback(packet):
                    """Callback for each captured packet."""
                    if not self.running:
                        return
                    
                    # Parse packet
                    packet_info = PacketCapture.parse_packet(packet)
                    if packet_info:
                        try:
                            self.packet_queue.put(packet_info, block=False)
                        except queue.Full:
                            # Queue overflow - drop oldest packet
                            pass
                
                # Start capturing
                self.packet_capture.start_capture(
                    packet_callback=packet_callback,
                    interface=None  # All interfaces
                )
            
            except PacketCaptureError as e:
                print(f"\n[ERROR] Packet capture failed: {e}")
                self.running = False
            except Exception as e:
                print(f"\n[ERROR] Unexpected error in capture thread: {e}")
                self.running = False
        
        self.capture_thread = threading.Thread(
            target=capture_worker,
            name="PacketCaptureThread",
            daemon=True
        )
        self.capture_thread.start()
    
    def start_detection_thread(self) -> None:
        """Thread 2: Process packets and detect threats."""
        def detection_worker():
            """Worker function for detection thread."""
            try:
                while self.running:
                    try:
                        # Get packet from queue (non-blocking)
                        packet_info = self.packet_queue.get(timeout=0.1)
                        
                        # Process with statistics
                        self.statistics.process_packet(packet_info)
                        
                        # Analyze packet for threats
                        alert = self.detection_engine.analyze_packet(packet_info)
                        
                        # Queue alert if detected
                        if alert:
                            try:
                                self.alert_queue.put(alert, block=False)
                            except queue.Full:
                                pass
                    
                    except queue.Empty:
                        continue
                    except Exception as e:
                        print(f"[ERROR] Detection processing failed: {e}")
            
            except Exception as e:
                print(f"[ERROR] Unexpected error in detection thread: {e}")
        
        self.detection_thread = threading.Thread(
            target=detection_worker,
            name="DetectionThread",
            daemon=True
        )
        self.detection_thread.start()
    
    def start_dashboard_thread(self) -> None:
        """Thread 3: Display dashboard and log alerts."""
        def dashboard_worker():
            """Worker function for dashboard/logging thread."""
            try:
                while self.running:
                    try:
                        # Process any queued alerts
                        while not self.alert_queue.empty():
                            try:
                                alert = self.alert_queue.get_nowait()
                                
                                # Log alert to disk
                                self.alert_logger.log_alert(alert)
                                
                                # Add to alerts list for display
                                alerts = self.detection_engine.get_alerts(limit=50)
                                self.dashboard.update_alerts(alerts)
                            
                            except queue.Empty:
                                break
                        
                        # Update dashboard every refresh interval
                        stats = self.statistics.get_summary()
                        detection_stats = self.detection_engine.get_statistics()
                        top_ips = self.detection_engine.get_top_suspicious_ips(5)
                        
                        self.dashboard.update_stats(stats)
                        
                        # Clear screen and render
                        import os
                        os.system('clear' if os.name == 'posix' else 'cls')
                        
                        self.dashboard.print_banner()
                        
                        # Render full dashboard
                        layout = self.dashboard.render_full_dashboard(top_ips, detection_stats)
                        from rich.console import Console
                        console = Console()
                        console.print(layout)
                        
                        sleep(DASHBOARD_REFRESH_RATE)
                    
                    except Exception as e:
                        print(f"[ERROR] Dashboard rendering failed: {e}")
                        sleep(1)
            
            except Exception as e:
                print(f"[ERROR] Unexpected error in dashboard thread: {e}")
        
        self.dashboard_thread = threading.Thread(
            target=dashboard_worker,
            name="DashboardThread",
            daemon=True
        )
        self.dashboard_thread.start()
    
    def start(self) -> None:
        """Start the IDS system."""
        # Validate configuration
        try:
            validate_thresholds()
        except ValueError as e:
            print(f"[ERROR] Configuration validation failed: {e}")
            sys.exit(1)
        
        # Set up signal handling
        self.setup_signal_handlers()
        
        # Print banner
        self.dashboard.print_banner()
        
        # Check permissions
        if not PacketCapture.check_privileges():
            self.dashboard.print_error(
                "This program requires root/admin privileges.\n"
                "Linux: Run with 'sudo python3 main.py'\n"
                "Windows: Run as Administrator"
            )
            sys.exit(1)
        
        self.dashboard.print_success("Permissions verified")
        
        # Start system
        self.running = True
        
        self.dashboard.print_info("Starting packet capture thread...")
        self.start_packet_capture_thread()
        sleep(0.5)
        
        self.dashboard.print_info("Starting detection engine thread...")
        self.start_detection_thread()
        sleep(0.5)
        
        self.dashboard.print_info("Starting dashboard thread...")
        self.start_dashboard_thread()
        sleep(1)
        
        self.dashboard.print_success("All systems operational")
        self.dashboard.print_separator()
        
        # Keep main thread alive
        try:
            while self.running:
                sleep(1)
        except KeyboardInterrupt:
            pass
    
    def stop(self) -> None:
        """Stop the IDS system gracefully."""
        print("\n[*] Stopping IDS...")
        self.running = False
        self.packet_capture.stop_capture()
        
        # Wait for threads
        if self.capture_thread:
            self.capture_thread.join(timeout=2)
        if self.detection_thread:
            self.detection_thread.join(timeout=2)
        if self.dashboard_thread:
            self.dashboard_thread.join(timeout=2)
        
        # Print shutdown stats
        print("\n[*] System Status:")
        print(f"    Total packets captured: {self.statistics.total_packets}")
        print(f"    Total alerts generated: {self.detection_engine.get_statistics()['total_alerts']}")
        print(f"    Log files: {self.alert_logger.json_log_path}")
        print("[*] Shutdown complete.")


def main():
    """Main entry point."""
    ids = MiniIDS()
    ids.start()
    ids.stop()


if __name__ == '__main__':
    main()
