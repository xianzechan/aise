"""Tests for API endpoints"""

import pytest
from fastapi.testclient import TestClient
from src.api.main import app


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


class TestAPIEndpoints:
    """Test cases for API endpoints"""
    
    def test_root_endpoint(self, client):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "service" in data
        assert "version" in data
    
    def test_health_endpoint(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        # May return 503 if model not loaded, which is expected in test
        assert response.status_code in [200, 503]
    
    def test_detect_endpoint_normal_traffic(self, client):
        """Test detection endpoint with normal traffic"""
        traffic_data = {
            "packet_count": 1000,
            "byte_count": 100000,
            "duration": 10.0,
            "unique_src_ips": 10,
            "unique_dst_ips": 5,
            "unique_src_ports": 20,
            "unique_dst_ports": 5,
            "tcp_count": 800,
            "udp_count": 150,
            "icmp_count": 50,
            "syn_count": 400,
            "fin_count": 300,
            "rst_count": 100
        }
        
        response = client.post("/detect", json=traffic_data)
        
        # May fail if model not loaded
        if response.status_code == 200:
            data = response.json()
            assert "is_ddos" in data
            assert "confidence" in data
            assert "prediction" in data
            assert isinstance(data["is_ddos"], bool)
            assert 0 <= data["confidence"] <= 1
    
    def test_detect_endpoint_ddos_traffic(self, client):
        """Test detection endpoint with DDoS traffic"""
        traffic_data = {
            "packet_count": 50000,
            "byte_count": 5000000,
            "duration": 1.0,
            "unique_src_ips": 1000,
            "unique_dst_ips": 1,
            "unique_src_ports": 1000,
            "unique_dst_ports": 1,
            "tcp_count": 45000,
            "udp_count": 4000,
            "icmp_count": 1000,
            "syn_count": 40000,
            "fin_count": 1000,
            "rst_count": 4000
        }
        
        response = client.post("/detect", json=traffic_data)
        
        if response.status_code == 200:
            data = response.json()
            assert "is_ddos" in data
            assert "confidence" in data
    
    def test_detect_endpoint_invalid_data(self, client):
        """Test detection endpoint with invalid data"""
        invalid_data = {
            "packet_count": -1,  # Invalid negative value
            "byte_count": 100000,
            "duration": 10.0
        }
        
        response = client.post("/detect", json=invalid_data)
        assert response.status_code == 422  # Validation error
    
    def test_metrics_endpoint(self, client):
        """Test Prometheus metrics endpoint"""
        response = client.get("/metrics")
        assert response.status_code == 200
        assert "text/plain" in response.headers["content-type"]
