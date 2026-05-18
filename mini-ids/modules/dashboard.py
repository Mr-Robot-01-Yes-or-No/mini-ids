"""
Dashboard UI Module
Rich-based terminal interface for real-time monitoring and display.
"""

from typing import List, Dict, Optional
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.live import Live
from rich.text import Text
from rich import box
from modules.config import MAX_DISPLAYED_ALERTS, get_severity_color
from modules.detection_engine import Alert


class Dashboard:
    """
    Professional SOC-style terminal dashboard using Rich library.
    Displays live alerts, statistics, and system status.
    """
    
    def __init__(self):
        """Initialize dashboard components."""
        self.console = Console()
        self.alerts = []
        self.stats = {}
        self.start_time = datetime.now()
    
    @staticmethod
    def print_banner():
        """Print project title banner."""
        banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║        🛡️  MINI INTRUSION DETECTION SYSTEM (IDS)  🛡️     ║
║                                                           ║
║            Real-Time Network Threat Monitoring           ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
        """
        console = Console()
        console.print(banner, style="cyan bold")
    
    def update_alerts(self, new_alerts: List[Alert]) -> None:
        """
        Update the alerts list.
        
        Args:
            new_alerts: List of Alert objects to display
        """
        self.alerts = new_alerts[-MAX_DISPLAYED_ALERTS:] if new_alerts else []
    
    def update_stats(self, stats: Dict) -> None:
        """
        Update statistics dictionary.
        
        Args:
            stats: Dictionary of statistics
        """
        self.stats = stats
    
    def render_alerts_table(self) -> Panel:
        """
        Render recent alerts as a Rich table.
        
        Returns:
            Panel containing alerts table
        """
        table = Table(
            title="[bold]Live Alert Stream[/bold]",
            box=box.ROUNDED,
            header_style="bold cyan",
            show_lines=False
        )
        
        table.add_column("Time", style="dim", width=12)
        table.add_column("Type", width=15)
        table.add_column("Severity", width=10)
        table.add_column("Source IP", width=15)
        table.add_column("Details", width=30)
        
        if not self.alerts:
            table.add_row(
                "-", "-", "-", "-", 
                "[dim]No alerts yet[/dim]"
            )
        else:
            # Display most recent alerts first
            for alert in reversed(self.alerts):
                time_str = alert.timestamp.strftime("%H:%M:%S")
                
                # Format details based on alert type
                if alert.alert_type == 'PORT_SCAN':
                    details = f"Ports: {alert.data.get('unique_ports', 0)}"
                elif alert.alert_type == 'PING_SWEEP':
                    details = f"ICMP: {alert.data.get('icmp_requests', 0)}"
                elif alert.alert_type == 'TRAFFIC_SPIKE':
                    details = f"PPM: {alert.data.get('packets_per_minute', 0)}"
                else:
                    details = alert.alert_type
                
                severity_color = get_severity_color(alert.severity)
                
                table.add_row(
                    time_str,
                    alert.alert_type,
                    Text(alert.severity, style=severity_color),
                    alert.source_ip,
                    details
                )
        
        return Panel(table, expand=True)
    
    def render_statistics_panel(self) -> Panel:
        """
        Render traffic statistics panel.
        
        Returns:
            Panel containing statistics
        """
        tcp = self.stats.get('tcp_count', 0)
        udp = self.stats.get('udp_count', 0)
        icmp = self.stats.get('icmp_count', 0)
        total = self.stats.get('total_packets', 0)
        pps = self.stats.get('packets_per_second', 0)
        
        stats_text = (
            f"[bold cyan]Total Packets:[/bold cyan] {total}\n"
            f"[bold green]TCP:[/bold green] {tcp:,}   "
            f"[bold yellow]UDP:[/bold yellow] {udp:,}   "
            f"[bold magenta]ICMP:[/bold magenta] {icmp:,}\n"
            f"[bold]Packets/Second:[/bold] {pps:.2f}\n"
            f"[bold]Uptime:[/bold] {self._format_uptime()}"
        )
        
        return Panel(
            stats_text,
            title="[bold]Traffic Statistics[/bold]",
            expand=True,
            border_style="green"
        )
    
    def render_threats_panel(self, top_ips: List[tuple], detection_stats: Dict) -> Panel:
        """
        Render active threats and detection summary.
        
        Args:
            top_ips: List of (IP, count) tuples
            detection_stats: Detection statistics
            
        Returns:
            Panel containing threat information
        """
        table = Table(
            title="[bold]Active Suspicious IPs[/bold]",
            box=box.ROUNDED,
            header_style="bold red"
        )
        
        table.add_column("IP Address", width=15)
        table.add_column("Alerts", width=8, justify="right")
        
        if not top_ips:
            table.add_row("[dim]None[/dim]", "-")
        else:
            for ip, count in top_ips[:5]:
                table.add_row(ip, str(count))
        
        # Add detection stats summary
        total_alerts = detection_stats.get('total_alerts', 0)
        unique_ips = detection_stats.get('unique_suspicious_ips', 0)
        
        summary = (
            f"\n[bold]Detection Summary[/bold]\n"
            f"Total Alerts: {total_alerts}\n"
            f"Unique Suspicious IPs: {unique_ips}"
        )
        
        return Panel(
            table,
            title="[bold]Threat Status[/bold]",
            expand=True,
            border_style="red"
        )
    
    def render_system_status(self) -> Panel:
        """
        Render system status panel.
        
        Returns:
            Panel containing system status
        """
        status_text = (
            f"[bold]Capture Thread:[/bold] [green]Running[/green]\n"
            f"[bold]Detection Thread:[/bold] [green]Running[/green]\n"
            f"[bold]Alert Logs:[/bold] [cyan]./logs/alerts.json[/cyan]\n"
            f"[bold]Event Logs:[/bold] [cyan]./logs/alerts.txt[/cyan]"
        )
        
        return Panel(
            status_text,
            title="[bold]System Status[/bold]",
            expand=True,
            border_style="blue"
        )
    
    def _format_uptime(self) -> str:
        """Format uptime in human-readable format."""
        elapsed = (datetime.now() - self.start_time).total_seconds()
        hours = int(elapsed // 3600)
        minutes = int((elapsed % 3600) // 60)
        seconds = int(elapsed % 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    
    def render_full_dashboard(self, 
                             top_ips: List[tuple],
                             detection_stats: Dict) -> Layout:
        """
        Render complete dashboard layout.
        
        Args:
            top_ips: List of (IP, count) tuples
            detection_stats: Detection statistics
            
        Returns:
            Rich Layout object for display
        """
        layout = Layout()
        
        # Create sections
        layout.split(
            Layout(name="header", size=5),
            Layout(name="main", ratio=2),
            Layout(name="bottom", size=8)
        )
        
        # Header
        header_text = Text()
        header_text.append("🛡️  MINI IDS - REAL-TIME MONITORING  ", style="bold cyan")
        header_text.append("● " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"), style="dim")
        layout["header"].update(Panel(header_text, expand=True))
        
        # Main section with alerts
        layout["main"].update(self.render_alerts_table())
        
        # Bottom section split into 3 columns
        layout["bottom"].split_row(
            Layout(self.render_statistics_panel()),
            Layout(self.render_threats_panel(top_ips, detection_stats)),
            Layout(self.render_system_status())
        )
        
        return layout
    
    @staticmethod
    def print_separator():
        """Print a visual separator."""
        console = Console()
        console.print("─" * 70, style="dim")
    
    @staticmethod
    def print_error(message: str):
        """Print error message."""
        console = Console()
        console.print(f"[bold red]❌ ERROR:[/bold red] {message}")
    
    @staticmethod
    def print_success(message: str):
        """Print success message."""
        console = Console()
        console.print(f"[bold green]✓[/bold green] {message}")
    
    @staticmethod
    def print_info(message: str):
        """Print informational message."""
        console = Console()
        console.print(f"[bold blue]ℹ[/bold blue] {message}")
