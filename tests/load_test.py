"""Load testing with Locust"""

from locust import HttpUser, task, between
import random


class DDoSDetectionUser(HttpUser):
    """Locust user for load testing DDoS detection API"""
    
    wait_time = between(1, 3)  # Wait 1-3 seconds between requests
    
    @task(3)
    def check_health(self):
        """Check health endpoint (most common)"""
        self.client.get("/health")
    
    @task(5)
    def detect_normal_traffic(self):
        """Test detection with normal traffic"""
        traffic_data = {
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
            "rst_count": random.randint(5, 100)
        }
        self.client.post("/detect", json=traffic_data)
    
    @task(2)
    def detect_ddos_traffic(self):
        """Test detection with DDoS-like traffic"""
        traffic_data = {
            "packet_count": random.randint(10000, 100000),
            "byte_count": random.randint(1000000, 10000000),
            "duration": random.uniform(0.5, 2.0),
            "unique_src_ips": random.randint(500, 2000),
            "unique_dst_ips": 1,
            "unique_src_ports": random.randint(500, 2000),
            "unique_dst_ports": 1,
            "tcp_count": random.randint(8000, 90000),
            "udp_count": random.randint(1000, 8000),
            "icmp_count": random.randint(100, 2000),
            "syn_count": random.randint(7000, 80000),
            "fin_count": random.randint(100, 5000),
            "rst_count": random.randint(100, 5000)
        }
        self.client.post("/detect", json=traffic_data)
    
    @task(1)
    def get_metrics(self):
        """Get Prometheus metrics"""
        self.client.get("/metrics")
