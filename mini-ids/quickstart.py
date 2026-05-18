#!/usr/bin/env python3
"""
🛡️  Mini IDS - Quick Start Guide
Real-Time Network Intrusion Detection System

This guide helps you get started with the Mini IDS in 5 minutes.
"""

import sys
import os


def print_banner():
    """Print formatted banner."""
    print("\n" + "=" * 70)
    print("🛡️  MINI IDS - QUICK START GUIDE".center(70))
    print("=" * 70 + "\n")


def check_python_version():
    """Verify Python 3.8+"""
    print("✓ Checking Python version...")
    if sys.version_info < (3, 8):
        print("  ❌ Python 3.8+ required")
        print(f"  Your version: {sys.version}")
        return False
    print(f"  ✓ Python {sys.version.split()[0]} detected")
    return True


def check_dependencies():
    """Check if required packages are installed."""
    print("\n✓ Checking dependencies...")
    
    required = {
        'scapy': 'Packet capture',
        'rich': 'Terminal UI',
        'colorama': 'Cross-platform colors'
    }
    
    missing = []
    for package, description in required.items():
        try:
            __import__(package)
            print(f"  ✓ {package:15} ({description})")
        except ImportError:
            print(f"  ❌ {package:15} ({description}) - NOT INSTALLED")
            missing.append(package)
    
    if missing:
        print(f"\n❌ Missing packages: {', '.join(missing)}")
        print("Install with: pip install -r requirements.txt")
        return False
    
    return True


def check_permissions():
    """Check if running with sufficient privileges."""
    print("\n✓ Checking permissions...")
    
    if os.name == 'nt':  # Windows
        try:
            import ctypes
            is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
            if is_admin:
                print("  ✓ Running as Administrator")
                return True
            else:
                print("  ❌ Not running as Administrator")
                print("  ℹ Right-click PowerShell → Run as Administrator")
                return False
        except Exception as e:
            print(f"  ⚠ Could not verify admin status: {e}")
            return False
    else:  # Linux/macOS
        if os.geteuid() == 0:
            print("  ✓ Running with sudo")
            return True
        else:
            print("  ❌ Not running as sudo")
            print("  ℹ Run with: sudo python3 main.py")
            return False


def check_scapy():
    """Verify Scapy is working properly."""
    print("\n✓ Verifying Scapy setup...")
    try:
        from scapy.all import sniff, IP, TCP, UDP, ICMP
        print("  ✓ Scapy imports successful")
        return True
    except Exception as e:
        print(f"  ❌ Scapy error: {e}")
        return False


def show_startup_steps():
    """Display startup instructions."""
    print("\n" + "=" * 70)
    print("🚀 STARTUP INSTRUCTIONS".center(70))
    print("=" * 70)
    
    print("\n1️⃣  INSTALLATION (First time only):")
    print("   $ cd mini-ids")
    print("   $ pip install -r requirements.txt")
    
    print("\n2️⃣  VERIFY SETUP:")
    print("   $ python3 quickstart.py")
    
    print("\n3️⃣  RUN THE IDS:")
    print("   Linux/macOS:")
    print("   $ sudo python3 main.py")
    print()
    print("   Windows:")
    print("   > python main.py  (from Admin PowerShell)")
    
    print("\n4️⃣  MONITOR ALERTS:")
    print("   In another terminal:")
    print("   $ tail -f logs/alerts.txt")
    print("   OR")
    print("   $ python3 utils/log_parser.py")


def show_next_steps():
    """Display next steps after setup."""
    print("\n" + "=" * 70)
    print("📚 NEXT STEPS".center(70))
    print("=" * 70)
    
    print("\n✓ Read the full README:")
    print("  $ cat README.md")
    
    print("\n✓ Test with mock traffic generator:")
    print("  $ python3 << 'EOF'")
    print("  from modules.mock_traffic_generator import MockTrafficGenerator")
    print("  gen = MockTrafficGenerator('192.168.1.1')")
    print("  gen.simulate_port_scan(num_ports=10)")
    print("  EOF")
    
    print("\n✓ Analyze alerts from logs:")
    print("  $ python3 utils/log_parser.py")
    
    print("\n✓ Customize thresholds:")
    print("  $ nano modules/config.py")
    print("  Adjust thresholds based on your network")
    
    print("\n✓ Review the architecture:")
    print("  See 'Architecture' section in README.md")


def main():
    """Run quick start checks."""
    print_banner()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Permissions", check_permissions),
        ("Scapy Setup", check_scapy),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ Error during {name} check: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 70)
    print("📋 VERIFICATION SUMMARY".center(70))
    print("=" * 70)
    
    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "❌ FAIL"
        print(f"{name:25} {status}")
        if not result:
            all_passed = False
    
    if all_passed:
        print("\n✓ All checks passed! System is ready.")
        show_startup_steps()
        show_next_steps()
        print("\n" + "=" * 70)
        print("🎉 Ready to launch Mini IDS!".center(70))
        print("=" * 70 + "\n")
        return 0
    else:
        print("\n❌ Some checks failed. Please fix issues above.")
        print("\n💡 Tips:")
        print("  - Install dependencies: pip install -r requirements.txt")
        print("  - Run as sudo (Linux): sudo python3 main.py")
        print("  - Run as Admin (Windows): Right-click PowerShell → Admin")
        print()
        return 1


if __name__ == '__main__':
    sys.exit(main())
