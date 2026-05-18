# 🛡️ Mini Intrusion Detection System (Mini IDS)

**Real-Time Network Threat Monitoring for Blue Team Engineers**

A professional Python-based intrusion detection system that monitors live network traffic, detects suspicious behaviors, generates security alerts, and provides SOC-style monitoring experience.

---

## 🎯 Project Overview

Mini IDS is an educational cybersecurity project designed to bridge beginner-to-intermediate knowledge and demonstrate real-world detection engineering concepts. It captures live packets, analyzes traffic patterns in real-time, identifies network reconnaissance attempts, and generates professional security alerts.

**Target Audience:** Cybersecurity students, aspiring SOC analysts, blue team learners, internship candidates

**Purpose:** Demonstrate practical understanding of:
- Network packet analysis
- Threat detection algorithms
- Real-time data processing
- Professional security monitoring workflows

---

## ✨ Core Features

### 1. **Live Packet Capture**
- Real-time network traffic monitoring using Scapy
- Supports TCP, UDP, and ICMP protocols
- Displays source/destination IPs, ports, and packet metadata
- Graceful handling of permission errors

### 2. **Port Scan Detection** 🔴 HIGH SEVERITY
Detects rapid connections to multiple unique ports from a single source IP.
- **Detection Logic:** Tracks unique destination ports per source IP
- **Threshold:** 10+ unique ports in 30 seconds
- **Real-World Relevance:** Port scans are reconnaissance before actual attacks
- **Use Case:** Identify network mapping attempts

### 3. **Ping Sweep Detection** 🟡 MEDIUM SEVERITY
Identifies ICMP probe activity used for network discovery.
- **Detection Logic:** Counts ICMP echo requests per source IP
- **Threshold:** 15+ echo requests in 30 seconds
- **Real-World Relevance:** Ping sweeps discover live hosts on network
- **Use Case:** Detect network surveying attempts

### 4. **Traffic Anomaly Detection** 🟡 MEDIUM SEVERITY
Identifies unusual traffic volume spikes from specific IPs.
- **Detection Logic:** Calculates packets-per-minute per source
- **Threshold:** 100+ packets/minute
- **Real-World Relevance:** May indicate data exfiltration or DDoS activity
- **Use Case:** Find anomalous traffic patterns

### 5. **Professional Dashboard**
SOC-style terminal UI using Rich library:
- **Live Alert Stream:** Real-time alert display with color-coded severity
- **Traffic Statistics:** Protocol breakdown (TCP/UDP/ICMP), packets per second
- **Threat Status:** Top suspicious IPs and alert counts
- **System Status:** Thread health, log file locations, uptime

### 6. **Dual-Format Alert Logging**
Save all detected threats in two formats:

**JSON Format** (analytics-ready):
```json
{
  "timestamp": "2024-05-18T12:30:45",
  "alert_type": "PORT_SCAN",
  "severity": "HIGH",
  "source_ip": "192.168.1.100",
  "data": {
    "unique_ports": 15,
    "ports_scanned": [22, 80, 443, 8080, ...],
    "time_window_seconds": 30,
    "threshold": 10
  }
}
```

**TXT Format** (human-readable):
```
[2024-05-18 12:30:45] [HIGH] PORT_SCAN - Source: 192.168.1.100 - Unique Ports: 15
[2024-05-18 12:31:02] [MEDIUM] PING_SWEEP - Source: 192.168.1.101 - ICMP Requests: 20
```

### 7. **Configurable Thresholds**
Tune detection sensitivity without code changes:
```python
# config.py
PORT_SCAN_THRESHOLD = 10           # Unique ports
PING_SWEEP_THRESHOLD = 15          # ICMP requests
SUSPICIOUS_TRAFFIC_THRESHOLD = 100 # Packets per minute
```

### 8. **Mock Traffic Generator**
Simulate attacks for testing and demonstrations:
```bash
# Port scan simulation
python -c "from modules.mock_traffic_generator import MockTrafficGenerator; \
           gen = MockTrafficGenerator('192.168.1.50'); \
           gen.simulate_port_scan(num_ports=20)"

# ICMP ping sweep simulation
python -c "from modules.mock_traffic_generator import MockTrafficGenerator; \
           gen = MockTrafficGenerator('192.168.1.50'); \
           gen.simulate_ping_sweep(num_hosts=25)"
```

---

## 🏗️ Architecture

### Multi-Threaded Design

```
┌─────────────────────────────────────────────────────────────┐
│                     Main Coordinator Thread                 │
│                  (Lifecycle Management)                     │
└──────────────────────────┬──────────────────────────────────┘
                           │
                ┌──────────┼──────────┐
                │          │          │
                ▼          ▼          ▼
          ┌────────┐  ┌────────┐  ┌──────────┐
          │Thread1 │  │Thread2 │  │ Thread3  │
          │Capture │  │Detect  │  │Dashboard │
          └────────┘  └────────┘  └──────────┘
                │          │          │
                └──Queue───┴──Queue───┘

THREAD 1: Packet Capture
├─ Continuous packet sniffing using Scapy
├─ Permission verification (sudo/admin)
├─ IP packet parsing (TCP/UDP/ICMP)
└─ Output: Raw packet info → packet_queue

THREAD 2: Detection Engine
├─ Consume packets from packet_queue
├─ Update traffic statistics
├─ Analyze threat patterns
├─ Generate alerts when thresholds exceeded
└─ Output: Alerts → alert_queue + statistics

THREAD 3: Dashboard & Logging
├─ Consume alerts from alert_queue
├─ Log to disk (JSON + TXT)
├─ Update live dashboard display
├─ Display statistics and threat info
└─ Refresh UI every 0.5 seconds
```

### Module Responsibilities

```
config.py
├─ Thresholds and configuration constants
├─ Severity levels and color mapping
├─ Logging paths
└─ Utility functions

packet_capture.py
├─ Scapy-based packet sniffing
├─ Permission checking
├─ Packet parsing and extraction
└─ Network interface handling

detection_engine.py
├─ Alert class definition
├─ Port scan detection algorithm
├─ ICMP ping sweep detection
├─ Traffic anomaly checking
└─ Statistics aggregation

statistics.py
├─ Protocol statistics tracking
├─ Top IPs calculation
├─ Traffic timeline
└─ Packets-per-second calculation

alert_logger.py
├─ JSON log file management
├─ TXT log file management
├─ Dual-format logging
└─ Log parsing utilities

dashboard.py
├─ Rich terminal UI components
├─ Alert stream rendering
├─ Statistics panel
├─ Threat status display
└─ System status panel

main.py
├─ Thread coordination
├─ System lifecycle (start/stop)
├─ Signal handling
└─ Main loop management
```

---

## 🚀 Installation & Setup

### Prerequisites

**Linux/Kali:**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

**macOS:**
```bash
brew install python3
```

**Windows:**
- Download Python 3.8+ from python.org
- Enable "Add Python to PATH" during installation

### Installation Steps

```bash
# 1. Clone or download the project
git clone https://github.com/Mr-Robot-01-Yes-or-No/mini-ids.git
cd mini-ids

# 2. Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate          # Linux/macOS
venv\Scripts\activate              # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Verify Scapy installation (requires admin for packet capture)
python3 -c "from scapy.all import sniff; print('[✓] Scapy ready')"
```

---

## 📖 Usage

### Running the IDS

**Linux/macOS:**
```bash
sudo python3 main.py
```

**Windows (Run PowerShell as Administrator):**
```bash
python main.py
```

### What Happens

1. **Permission Check:** Verifies admin/sudo privileges
2. **Thread Start:** Launches capture, detection, and dashboard threads
3. **Live Monitoring:** Dashboard updates every 0.5 seconds with:
   - Live alerts with color-coded severity
   - Traffic statistics (TCP/UDP/ICMP counts)
   - Top suspicious source IPs
   - System status and uptime

### Stopping the IDS

Press `Ctrl+C` to gracefully shutdown:
- Threads stop cleanly
- Alerts are flushed to disk
- Summary statistics printed

---

## 🔍 Understanding Detection Logic

### Port Scan Detection Algorithm

**What triggers it:**
```
Source IP rapidly connects to multiple unique destination ports
Example: 192.168.1.100 tries ports 22, 80, 443, 8080, 3306, 5432...
```

**How it works:**
1. Track all destination ports accessed by each source IP
2. Keep timestamps for all port accesses in current 30-second window
3. Count unique ports accessed in time window
4. If count ≥ 10: Generate HIGH severity alert

**Why it matters:**
- Attackers perform port scans before exploiting vulnerabilities
- Identifying scans gives early warning of potential attacks
- Port scan = reconnaissance phase

**False Positive Risk:** Low
- Legitimate traffic rarely touches 10+ unique ports in 30 seconds
- Network services typically use specific ports consistently

### Ping Sweep Detection Algorithm

**What triggers it:**
```
Source IP sends rapid ICMP echo requests (pings)
Example: 192.168.1.100 pings multiple hosts to find live targets
```

**How it works:**
1. Track ICMP echo request packets per source IP
2. Keep timestamps in current 30-second window
3. Count ICMP requests in time window
4. If count ≥ 15: Generate MEDIUM severity alert

**Why it matters:**
- Ping sweeps discover which hosts are online on network
- Precursor to targeted attacks
- Network mapping activity

**False Positive Risk:** Medium
- Some legitimate monitoring tools use ICMP
- Network admin tools may trigger alerts

### Traffic Spike Detection Algorithm

**What triggers it:**
```
Source IP suddenly sends unusual volume of packets
Example: Packets per minute suddenly jumps to 150+
```

**How it works:**
1. Track all packets from each source IP
2. Calculate packets-per-minute in 60-second window
3. If PPM ≥ 100: Generate MEDIUM severity alert

**Why it matters:**
- May indicate data exfiltration
- Could signal DDoS participation
- Unusual volume suggests malicious activity

**False Positive Risk:** High
- Legitimate applications may burst traffic
- Requires baseline tuning for your network

---

## 📊 Log Analysis

### Reading JSON Logs

```python
from utils.log_parser import LogParser

# Get alerts by type
type_stats = LogParser.get_alerts_by_type()
print(type_stats)
# Output: {'PORT_SCAN': 5, 'PING_SWEEP': 3, 'TRAFFIC_SPIKE': 2}

# Get alerts by severity
severity_stats = LogParser.get_alerts_by_severity()
print(severity_stats)
# Output: {'HIGH': 5, 'MEDIUM': 5}

# Get top suspicious IPs
top_ips = LogParser.get_top_source_ips(limit=5)
print(top_ips)
# Output: [('192.168.1.100', 8), ('192.168.1.101', 5), ...]

# Generate summary report
report = LogParser.generate_summary_report()
print(f"Total alerts: {report['total_alerts']}")
```

### Reading TXT Logs

```bash
# View recent alerts
tail -20 logs/alerts.txt

# Search for specific IP
grep "192.168.1.100" logs/alerts.txt

# Count alerts by type
grep "PORT_SCAN" logs/alerts.txt | wc -l
```

---

## ⚙️ Configuration Tuning

Modify `modules/config.py` to adjust detection sensitivity:

```python
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STRICTER DETECTION (More alerts)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PORT_SCAN_THRESHOLD = 5              # Lower = more sensitive
PORT_SCAN_TIME_WINDOW = 20           # Shorter window = more alerts

PING_SWEEP_THRESHOLD = 10            # Lower threshold
PING_SWEEP_TIME_WINDOW = 20          # Shorter window

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# RELAXED DETECTION (Fewer false positives)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PORT_SCAN_THRESHOLD = 20             # Higher = less sensitive
PORT_SCAN_TIME_WINDOW = 60           # Longer window = fewer alerts

PING_SWEEP_THRESHOLD = 30            # Higher threshold
PING_SWEEP_TIME_WINDOW = 60          # Longer window
```

**Tuning Strategy:**
1. Run IDS for 24 hours with default settings
2. Analyze false positives in logs
3. Adjust thresholds to match your baseline
4. Re-test with adjusted settings

---

## 🧪 Testing & Demonstrations

### Test 1: Verify Installation

```bash
# Check if all imports work
python3 -c "
from modules.config import *
from modules.packet_capture import *
from modules.detection_engine import *
from modules.statistics import *
from modules.alert_logger import *
from modules.dashboard import *
print('[✓] All modules import successfully')
"
```

### Test 2: Generate Mock Alerts

```bash
# Run with mock traffic (Linux only, requires sudo)
python3 << 'EOF'
from modules.mock_traffic_generator import MockTrafficGenerator
target = "192.168.1.1"  # Change to network gateway
gen = MockTrafficGenerator(target)

print("[*] Starting port scan simulation...")
gen.simulate_port_scan(num_ports=15)

print("[*] Starting ping sweep simulation...")
gen.simulate_ping_sweep(num_hosts=20)
EOF
```

### Test 3: Review Generated Logs

```bash
# Check JSON log structure
python3 -c "
from utils.log_parser import LogParser
report = LogParser.generate_summary_report()
print(f'Total alerts: {report[\"total_alerts\"]}')
print(f'Types: {report[\"by_type\"]}')
"

# View TXT logs
cat logs/alerts.txt
```

---

## 🎓 Learning Outcomes

By studying and using this project, you will understand:

### Networking
- ✅ TCP/IP packet structure
- ✅ Protocol differences (TCP, UDP, ICMP)
- ✅ Port numbers and services
- ✅ Network reconnaissance patterns

### Detection Engineering
- ✅ Threshold-based detection
- ✅ Time-window analysis
- ✅ Pattern recognition
- ✅ False positive management
- ✅ Severity classification

### Software Engineering
- ✅ Multi-threaded design patterns
- ✅ Queue-based message passing
- ✅ Modular architecture
- ✅ Error handling and graceful degradation
- ✅ Professional code organization

### Cybersecurity
- ✅ SOC analyst workflows
- ✅ Alert generation and logging
- ✅ Blue team fundamentals
- ✅ Network monitoring concepts
- ✅ Intrusion detection principles

### Python Proficiency
- ✅ Threading and queues
- ✅ Collections (deque, defaultdict)
- ✅ JSON handling
- ✅ Exception handling
- ✅ OOP design patterns

---

## 🔮 Future Improvements (Phase 2+)

### Near-term Enhancements
- [ ] Web dashboard (Flask)
- [ ] Persistent SQLite database for alerts
- [ ] Email/Telegram notifications
- [ ] Blacklist engine (known malicious IPs)
- [ ] GeoIP mapping of attackers
- [ ] Real-time graphs (matplotlib)

### Advanced Features
- [ ] Machine learning anomaly detection
- [ ] Protocol-specific analysis (DNS, HTTP, SSH)
- [ ] CVE mapping and threat intelligence
- [ ] Firewall/WAF integration
- [ ] Attack signature database
- [ ] Tcpdump pcap file analysis
- [ ] SIEM integration

### Windows Support
- [ ] WinPcap/Npcap driver support
- [ ] Windows event log integration
- [ ] Active Directory threat detection

---

## 📝 Important Disclaimers

### ⚠️ Legal & Ethical

**This project is developed strictly for:**
- ✅ Educational purposes
- ✅ Authorized network monitoring
- ✅ Learning cybersecurity concepts
- ✅ Portfolio/career development

**Do NOT use for:**
- ❌ Unauthorized network monitoring
- ❌ Monitoring networks you don't own
- ❌ Illegal surveillance
- ❌ Malicious purposes

### ⚠️ Technical Limitations

- This is a **learning tool**, not production-grade IDS
- Not suitable for critical infrastructure protection
- Cannot compete with enterprise SIEM solutions
- Missing advanced detection capabilities
- May have false positives/negatives

### ⚠️ Root Privileges

- Requires `sudo` (Linux) or Administrator (Windows)
- Only run on trusted systems
- Potential security implications
- Use virtual machine for testing

---

## 🛠️ Troubleshooting

### Problem: "Permission Denied" Error

**Solution:**
```bash
# Linux/macOS
sudo python3 main.py

# Windows
# Right-click PowerShell → Run as Administrator
# Then run: python main.py
```

### Problem: No Alerts Detected

**Check:**
1. Is network traffic flowing? (Run `ping google.com` in another terminal)
2. Are thresholds too high? Lower values in config.py
3. Check log files: `cat logs/alerts.txt`

### Problem: High CPU Usage

**Solution:**
1. Reduce dashboard refresh rate in config.py
2. Increase packet queue timeout
3. Run on VM with more resources

### Problem: Scapy Import Fails

**Solution:**
```bash
# Reinstall Scapy
pip uninstall scapy
pip install scapy==2.5.0

# Verify installation
python3 -c "from scapy.all import sniff; print('OK')"
```

---

## 📁 Project Structure

```
mini-ids/
├── main.py                          # Entry point & orchestrator
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── .gitignore                       # Git ignore rules
│
├── modules/                         # Core functionality
│   ├── __init__.py
│   ├── config.py                    # Configuration & thresholds
│   ├── packet_capture.py            # Packet sniffing
│   ├── detection_engine.py          # Threat detection logic
│   ├── statistics.py                # Traffic aggregation
│   ├── alert_logger.py              # Dual-format logging
│   ├── dashboard.py                 # Terminal UI
│   └── mock_traffic_generator.py    # Test traffic simulation
│
├── utils/                           # Utilities
│   ├── __init__.py
│   └── log_parser.py                # Alert analysis & reporting
│
├── logs/                            # Runtime outputs
│   ├── alerts.json                  # Machine-readable alerts
│   └── alerts.txt                   # Human-readable alerts
│
├── screenshots/                     # Portfolio screenshots
│   └── (demo screenshots here)
│
└── tests/                           # Test scripts
    └── (test files here)
```

---

## 🤝 Contributing

This is an educational project. Contributions, improvements, and feedback are welcome:

- Report bugs via GitHub issues
- Suggest improvements
- Submit pull requests
- Share your learning experiences

---

## 📚 References & Learning Resources

### Packet Analysis & Networking
- [Scapy Documentation](https://scapy.readthedocs.io/)
- [TCP/IP Protocol Suite](https://en.wikipedia.org/wiki/Internet_protocol_suite)
- [ICMP Explained](https://www.networkdefense.io/library/icmp/)

### Detection Engineering
- [The Art of Intrusion Detection](https://www.sans.org/)
- [NIDS vs HIDS](https://www.cybersecurity.com/)
- [Threshold-based Detection](https://www.splunk.com/)

### Python & Architecture
- [Python Threading](https://docs.python.org/3/library/threading.html)
- [Rich Library](https://rich.readthedocs.io/)
- [Design Patterns](https://refactoring.guru/)

### Security & Blue Team
- [MITRE ATT&CK](https://attack.mitre.org/)
- [Blue Team Fundamentals](https://www.blueteamlevel1.com/)
- [SOC Analyst Basics](https://www.ccna.io/)

---

## 📞 Support

**Questions or Issues?**
- Check the Troubleshooting section above
- Review module docstrings
- Check logs/ directory for error messages
- Open GitHub issues

---

## 📄 License

This project is provided for educational purposes. Use responsibly and ethically.

---

## 🏆 About This Project

**Built for:**
- Cybersecurity learners and students
- Internship preparation
- Portfolio development
- Blue team skill building

**This demonstrates:**
- Real-world IDS concepts at beginner-intermediate level
- Professional code architecture
- Detection engineering fundamentals
- SOC analyst workflows

**Key Achievement:**
A functional intrusion detection system built from scratch, demonstrating networking, security, and software engineering knowledge simultaneously.

---

**Created: May 2024 | Status: Active Development**

🛡️ **Happy Threat Hunting!** 🛡️
