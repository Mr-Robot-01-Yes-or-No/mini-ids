"""
Mini IDS Configuration Module
Centralized configuration for all detection thresholds and system settings.
"""

import os
from datetime import datetime

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DETECTION THRESHOLDS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# Port Scan Detection
PORT_SCAN_THRESHOLD = 10              # Unique destination ports
PORT_SCAN_TIME_WINDOW = 30            # Seconds

# Ping Sweep Detection
PING_SWEEP_THRESHOLD = 15             # ICMP echo requests
PING_SWEEP_TIME_WINDOW = 30           # Seconds

# Traffic Spike Detection
SUSPICIOUS_TRAFFIC_THRESHOLD = 100    # Packets per minute
TRAFFIC_ANALYSIS_WINDOW = 60          # Seconds

# Repeated Connection Failures
REPEATED_FAILURES_THRESHOLD = 5       # Failed connection attempts
FAILURES_TIME_WINDOW = 30             # Seconds

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ALERT SEVERITY LEVELS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SEVERITY_LEVELS = {
    'LOW': 'Non-critical activity detected',
    'MEDIUM': 'Unusual behavior observed',
    'HIGH': 'Probable attack detected',
    'CRITICAL': 'Active threat confirmed'
}

SEVERITY_COLORS = {
    'LOW': 'blue',
    'MEDIUM': 'yellow',
    'HIGH': 'red',
    'CRITICAL': 'bold red'
}

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# LOGGING CONFIGURATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

LOG_DIR = './logs'
JSON_LOG_FILE = os.path.join(LOG_DIR, 'alerts.json')
TXT_LOG_FILE = os.path.join(LOG_DIR, 'alerts.txt')

# Ensure log directory exists
os.makedirs(LOG_DIR, exist_ok=True)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DASHBOARD CONFIGURATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DASHBOARD_REFRESH_RATE = 0.5          # Seconds between UI updates
MAX_DISPLAYED_ALERTS = 10             # Max alerts shown in live stream
MAX_QUEUE_SIZE = 1000                 # Max items in processing queues

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PACKET CAPTURE CONFIGURATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PACKET_BUFFER_SIZE = 2048             # Bytes
FILTER_EXPRESSION = "ip"              # Scapy BPF filter (IP packets only)
CAPTURE_TIMEOUT = 1                   # Seconds per sniff iteration

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# NETWORK RECONNAISSANCE SIGNATURES
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# Common ports targeted in reconnaissance
COMMON_SCAN_PORTS = [
    22, 23, 25, 53, 80, 110, 135, 139, 143, 389, 445, 
    464, 514, 587, 636, 993, 995, 1433, 1521, 3306, 3389,
    5432, 5900, 8080, 8443, 9200, 27017, 50070
]

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# UTILITY FUNCTIONS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

def get_timestamp():
    """Return current timestamp in ISO format."""
    return datetime.now().isoformat(timespec='seconds')

def get_severity_color(severity: str) -> str:
    """Return Rich color for severity level."""
    return SEVERITY_COLORS.get(severity, 'white')

def validate_thresholds():
    """Validate all thresholds are positive integers."""
    thresholds = {
        'PORT_SCAN_THRESHOLD': PORT_SCAN_THRESHOLD,
        'PORT_SCAN_TIME_WINDOW': PORT_SCAN_TIME_WINDOW,
        'PING_SWEEP_THRESHOLD': PING_SWEEP_THRESHOLD,
        'PING_SWEEP_TIME_WINDOW': PING_SWEEP_TIME_WINDOW,
        'SUSPICIOUS_TRAFFIC_THRESHOLD': SUSPICIOUS_TRAFFIC_THRESHOLD,
    }
    
    for name, value in thresholds.items():
        if not isinstance(value, int) or value <= 0:
            raise ValueError(f"{name} must be a positive integer, got {value}")
    
    return True
