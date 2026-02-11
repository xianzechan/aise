#!/usr/bin/env python3
"""Simulate network traffic for DDoS detection testing"""

import requests
import time
import random
import json
from typing import Dict, Any
from datetime import datetime
import argparse
import sys


class TrafficSimulator:
    """Simulate network traffic patterns"""
    
    def __init__(self, api_url: str = "http://localhost:8000"):
        self.api_url = api_url
        self.session = requests.Session()
        self.stats = {
            'total_requests': 0,
            'normal_traffic': 0,
            'ddos_detected': 0,
            'errors': 0
        }
    
    def generate_normal_traffic(self) -> Dict[str, Any]:
        """Generate normal network traffic pattern"""
        return {
            "packet_count": random.randint(100, 1000),
            "byte_count": random.randint(10000, 100000),
            "duration": random.uniform(5.0, 15.0),
            "unique_src_ips": random.randint(5, 20),
            "unique_dst_ips": random.randint(2, 10),
            "unique_src_ports": random.randint(10, 50),
            "unique_dst_ports": random.randint(2, 10),
            "tcp_count": random.randint(50, 800),
            "udp_count": random.randint(10, 200),
            "icmp_count": random.randint(5, 50),
            "syn_count": random.randint(20, 400),
            "fin_count": random.randint(10, 300),
            "rst_count": random.randint(5, 100),
            "packet_size_variance": random.uniform(10, 50),
            "connection_rate": random.uniform(1, 10)
        }
    
    def generate_syn_flood(self) -> Dict[str, Any]:
        """Generate SYN flood attack pattern"""
        return {
            "packet_count": random.randint(20000, 100000),
            "byte_count": random.randint(2000000, 10000000),
            "duration": random.uniform(0.5, 2.0),
            "unique_src_ips": random.randint(500, 2000),
            "unique_dst_ips": 1,  # Single target
            "unique_src_ports": random.randint(500, 2000),
            "unique_dst_ports": 1,  # Single target port
            "tcp_count": random.randint(18000, 95000),
            "udp_count": random.randint(1000, 3000),
            "icmp_count": random.randint(100, 2000),
            "syn_count": random.randint(16000, 85000),  # Overwhelming SYN
            "fin_count": random.randint(100, 5000),
            "rst_count": random.randint(100, 5000),
            "packet_size_variance": random.uniform(50, 200),
            "connection_rate": random.uniform(40, 100)
        }
    
    def generate_udp_flood(self) -> Dict[str, Any]:
        """Generate UDP flood attack pattern"""
        return {
            "packet_count": random.randint(30000, 150000),
            "byte_count": random.randint(3000000, 15000000),
            "duration": random.uniform(1.0, 3.0),
            "unique_src_ips": random.randint(1000, 3000),
            "unique_dst_ips": 1,
            "unique_src_ports": random.randint(1000, 3000),
            "unique_dst_ports": random.randint(1, 5),  # DNS, NTP, etc.
            "tcp_count": random.randint(500, 5000),
            "udp_count": random.randint(25000, 140000),  # Mostly UDP
            "icmp_count": random.randint(500, 5000),
            "syn_count": random.randint(200, 2000),
            "fin_count": random.randint(100, 1000),
            "rst_count": random.randint(200, 2000),
            "packet_size_variance": random.uniform(30, 150),
            "connection_rate": random.uniform(30, 80)
        }
    
    def generate_icmp_flood(self) -> Dict[str, Any]:
        """Generate ICMP flood (ping flood) attack pattern"""
        return {
            "packet_count": random.randint(50000, 200000),
            "byte_count": random.randint(3000000, 12000000),
            "duration": random.uniform(0.5, 2.0),
            "unique_src_ips": random.randint(500, 1500),
            "unique_dst_ips": 1,
            "unique_src_ports": random.randint(200, 800),
            "unique_dst_ports": 1,
            "tcp_count": random.randint(100, 2000),
            "udp_count": random.randint(100, 2000),
            "icmp_count": random.randint(48000, 196000),  # Mostly ICMP
            "syn_count": random.randint(50, 1000),
            "fin_count": random.randint(50, 1000),
            "rst_count": random.randint(50, 1000),
            "packet_size_variance": random.uniform(10, 50),
            "connection_rate": random.uniform(50, 120)
        }
    
    def generate_http_flood(self) -> Dict[str, Any]:
        """Generate HTTP flood (Layer 7) attack pattern"""
        return {
            "packet_count": random.randint(10000, 50000),
            "byte_count": random.randint(8000000, 40000000),  # Large HTTP packets
            "duration": random.uniform(2.0, 8.0),
            "unique_src_ips": random.randint(200, 800),  # Distributed botnet
            "unique_dst_ips": 1,
            "unique_src_ports": random.randint(200, 800),
            "unique_dst_ports": random.randint(1, 3),  # Port 80, 443
            "tcp_count": random.randint(9500, 49000),  # All TCP
            "udp_count": random.randint(100, 500),
            "icmp_count": random.randint(100, 500),
            "syn_count": random.randint(4000, 20000),
            "fin_count": random.randint(3500, 18000),
            "rst_count": random.randint(1000, 5000),
            "packet_size_variance": random.uniform(100, 300),
            "connection_rate": random.uniform(20, 60)
        }
    
    def send_traffic(self, traffic_data: Dict[str, Any], label: str = "Unknown") -> bool:
        """Send traffic data to API and return detection result"""
        try:
            response = self.session.post(
                f"{self.api_url}/detect",
                json=traffic_data,
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                is_ddos = result.get('is_ddos', False)
                confidence = result.get('confidence', 0.0)
                
                self.stats['total_requests'] += 1
                if is_ddos:
                    self.stats['ddos_detected'] += 1
                    status = "🚨 DDoS DETECTED"
                else:
                    self.stats['normal_traffic'] += 1
                    status = "✅ Normal"
                
                print(f"[{datetime.now().strftime('%H:%M:%S')}] {status:20s} | "
                      f"Label: {label:15s} | "
                      f"Confidence: {confidence:.2%} | "
                      f"Packets/sec: {traffic_data['packet_count']/traffic_data['duration']:.0f}")
                
                return is_ddos
            else:
                print(f"❌ API Error: {response.status_code} - {response.text}")
                self.stats['errors'] += 1
                return False
                
        except Exception as e:
            print(f"❌ Request failed: {e}")
            self.stats['errors'] += 1
            return False
    
    def check_api_health(self) -> bool:
        """Check if API is available"""
        try:
            response = self.session.get(f"{self.api_url}/health", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def run_demo(self, duration: int = 60, interval: float = 2.0):
        """Run a demo simulation"""
        print("=" * 80)
        print("🚀 DDoS Detection Traffic Simulator")
        print("=" * 80)
        print(f"API URL: {self.api_url}")
        print(f"Duration: {duration} seconds")
        print(f"Interval: {interval} seconds")
        print("=" * 80)
        
        # Check API health
        if not self.check_api_health():
            print(f"❌ API is not available at {self.api_url}")
            print("   Please start the API first: uvicorn src.api.main:app --reload")
            return
        
        print("✅ API is healthy, starting simulation...\n")
        
        start_time = time.time()
        attack_types = [
            ("Normal", self.generate_normal_traffic, 0.6),  # 60% normal
            ("SYN Flood", self.generate_syn_flood, 0.15),   # 15% SYN flood
            ("UDP Flood", self.generate_udp_flood, 0.1),   # 10% UDP flood
            ("ICMP Flood", self.generate_icmp_flood, 0.1),  # 10% ICMP flood
            ("HTTP Flood", self.generate_http_flood, 0.05), # 5% HTTP flood
        ]
        
        while time.time() - start_time < duration:
            # Select attack type based on probability
            rand = random.random()
            cumulative = 0
            for label, generator, prob in attack_types:
                cumulative += prob
                if rand <= cumulative:
                    traffic = generator()
                    self.send_traffic(traffic, label)
                    break
            
            time.sleep(interval)
        
        # Print statistics
        print("\n" + "=" * 80)
        print("📊 Simulation Statistics")
        print("=" * 80)
        print(f"Total Requests:     {self.stats['total_requests']}")
        print(f"Normal Traffic:    {self.stats['normal_traffic']} ({self.stats['normal_traffic']/max(self.stats['total_requests'],1)*100:.1f}%)")
        print(f"DDoS Detected:      {self.stats['ddos_detected']} ({self.stats['ddos_detected']/max(self.stats['total_requests'],1)*100:.1f}%)")
        print(f"Errors:            {self.stats['errors']}")
        print("=" * 80)
    
    def run_continuous(self, interval: float = 2.0):
        """Run continuous simulation"""
        print("=" * 80)
        print("🔄 Continuous Traffic Simulation (Press Ctrl+C to stop)")
        print("=" * 80)
        print(f"API URL: {self.api_url}")
        print(f"Interval: {interval} seconds")
        print("=" * 80)
        
        if not self.check_api_health():
            print(f"❌ API is not available at {self.api_url}")
            return
        
        print("✅ API is healthy, starting continuous simulation...\n")
        
        attack_types = [
            ("Normal", self.generate_normal_traffic, 0.6),
            ("SYN Flood", self.generate_syn_flood, 0.15),
            ("UDP Flood", self.generate_udp_flood, 0.1),
            ("ICMP Flood", self.generate_icmp_flood, 0.1),
            ("HTTP Flood", self.generate_http_flood, 0.05),
        ]
        
        try:
            while True:
                rand = random.random()
                cumulative = 0
                for label, generator, prob in attack_types:
                    cumulative += prob
                    if rand <= cumulative:
                        traffic = generator()
                        self.send_traffic(traffic, label)
                        break
                
                time.sleep(interval)
                
                # Print stats every 20 requests
                if self.stats['total_requests'] % 20 == 0:
                    print(f"\n📊 Stats: Normal={self.stats['normal_traffic']} | "
                          f"DDoS={self.stats['ddos_detected']} | "
                          f"Errors={self.stats['errors']}\n")
        
        except KeyboardInterrupt:
            print("\n\n" + "=" * 80)
            print("📊 Final Statistics")
            print("=" * 80)
            print(f"Total Requests:     {self.stats['total_requests']}")
            print(f"Normal Traffic:    {self.stats['normal_traffic']}")
            print(f"DDoS Detected:      {self.stats['ddos_detected']}")
            print(f"Errors:            {self.stats['errors']}")
            print("=" * 80)


def main():
    parser = argparse.ArgumentParser(description='Simulate network traffic for DDoS detection')
    parser.add_argument('--url', default='http://localhost:8000', 
                       help='API URL (default: http://localhost:8000)')
    parser.add_argument('--mode', choices=['demo', 'continuous'], default='demo',
                       help='Simulation mode: demo (runs for duration) or continuous')
    parser.add_argument('--duration', type=int, default=60,
                       help='Duration in seconds for demo mode (default: 60)')
    parser.add_argument('--interval', type=float, default=2.0,
                       help='Interval between requests in seconds (default: 2.0)')
    
    args = parser.parse_args()
    
    simulator = TrafficSimulator(api_url=args.url)
    
    if args.mode == 'demo':
        simulator.run_demo(duration=args.duration, interval=args.interval)
    else:
        simulator.run_continuous(interval=args.interval)


if __name__ == "__main__":
    main()
