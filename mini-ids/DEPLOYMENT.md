#!/usr/bin/env bash

# 🛡️  Mini IDS - Deployment Guide
# Quick reference for running and testing the system

echo "╔════════════════════════════════════════════════════════════╗"
echo "║  🛡️  MINI IDS - DEPLOYMENT & TESTING GUIDE  🛡️           ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STEP 1: INSTALLATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo "📦 STEP 1: INSTALLATION"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "# Navigate to project directory"
echo "cd mini-ids"
echo ""
echo "# Install dependencies"
echo "pip install -r requirements.txt"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STEP 2: VERIFICATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo "✅ STEP 2: VERIFICATION"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "# Run quick start verification"
echo "python3 quickstart.py"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STEP 3: RUN THE IDS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo "🚀 STEP 3: RUN THE IDS"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🐧 Linux/macOS:"
echo "  sudo python3 main.py"
echo ""
echo "🪟 Windows (run from Admin PowerShell):"
echo "  python main.py"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STEP 4: MONITOR ALERTS (NEW TERMINAL)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo "📊 STEP 4: MONITOR ALERTS (Open new terminal)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "# Watch real-time alerts (Linux/macOS)"
echo "tail -f logs/alerts.txt"
echo ""
echo "# Or parse all alerts"
echo "python3 utils/log_parser.py"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STEP 5: TESTING WITH MOCK TRAFFIC
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo "🧪 STEP 5: TESTING WITH MOCK TRAFFIC (NEW TERMINAL, with sudo)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "# Test port scan detection"
echo "sudo python3 << 'EOF'"
echo "from modules.mock_traffic_generator import MockTrafficGenerator"
echo "gen = MockTrafficGenerator('192.168.1.1')"
echo "gen.simulate_port_scan(num_ports=15)"
echo "EOF"
echo ""
echo "# Test ping sweep detection"
echo "sudo python3 << 'EOF'"
echo "from modules.mock_traffic_generator import MockTrafficGenerator"
echo "gen = MockTrafficGenerator('192.168.1.1')"
echo "gen.simulate_ping_sweep(num_hosts=20)"
echo "EOF"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# STEP 6: CONFIGURATION TUNING
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo "⚙️  STEP 6: CONFIGURATION TUNING"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "# Edit thresholds"
echo "nano modules/config.py"
echo ""
echo "Key settings to tune:"
echo "  - PORT_SCAN_THRESHOLD = 10"
echo "  - PING_SWEEP_THRESHOLD = 15"
echo "  - SUSPICIOUS_TRAFFIC_THRESHOLD = 100"
echo "  - DASHBOARD_REFRESH_RATE = 0.5"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TROUBLESHOOTING
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo ""
echo "❓ TROUBLESHOOTING"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Problem: 'Permission Denied' error"
echo "Solution: Use 'sudo python3 main.py' on Linux/macOS"
echo "          Run as Administrator on Windows"
echo ""
echo "Problem: Scapy import fails"
echo "Solution: pip uninstall scapy && pip install scapy==2.5.0"
echo ""
echo "Problem: No alerts generated"
echo "Solution: 1. Check network traffic (ping in another terminal)"
echo "          2. Lower thresholds in config.py"
echo "          3. Review logs/ directory"
echo ""
echo "Problem: Dashboard freezes"
echo "Solution: Increase DASHBOARD_REFRESH_RATE in config.py"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DOCUMENTATION
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo ""
echo "📚 DOCUMENTATION"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Read comprehensive documentation:"
echo "  cat README.md"
echo ""
echo "Phase 1 summary:"
echo "  cat PHASE1_SUMMARY.md"
echo ""

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PROJECT STATS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

echo ""
echo "📊 PROJECT STATISTICS"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Code Stats:"
echo "  • 9 core modules"
echo "  • 1,750+ lines of production code"
echo "  • 100+ KB total project size"
echo "  • 20+ KB comprehensive README"
echo ""
echo "Features:"
echo "  ✓ Real-time packet capture (Scapy)"
echo "  ✓ Multi-threaded architecture (3 workers)"
echo "  ✓ Port scan detection (HIGH severity)"
echo "  ✓ ICMP sweep detection (MEDIUM severity)"
echo "  ✓ Traffic anomaly detection"
echo "  ✓ SOC-style terminal dashboard (Rich)"
echo "  ✓ Dual-format logging (JSON + TXT)"
echo "  ✓ Configurable thresholds"
echo "  ✓ Mock traffic generator"
echo "  ✓ Alert analytics & reporting"
echo ""

echo "╔════════════════════════════════════════════════════════════╗"
echo "║  ✅ Mini IDS is ready for deployment!                     ║"
echo "║  🎯 Start with: sudo python3 main.py                      ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
