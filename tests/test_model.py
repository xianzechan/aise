"""Tests for ML model"""

import pytest
import numpy as np
from pathlib import Path
from src.ml.model import DDoSDetectionModel


class TestDDoSDetectionModel:
    """Test cases for DDoSDetectionModel"""
    
    @pytest.fixture
    def model(self):
        """Create model instance"""
        # Ensure model exists
        model_path = Path("models/ddos_model.joblib")
        if not model_path.exists():
            pytest.skip("Model not trained. Run train_model.py first.")
        return DDoSDetectionModel()
    
    def test_model_loads(self, model):
        """Test that model loads successfully"""
        assert model.model is not None
    
    def test_predict_normal_traffic(self, model):
        """Test prediction for normal traffic"""
        # Normal traffic features
        features = np.array([[
            100,      # packets_per_second
            10000,    # bytes_per_second
            100,      # avg_packet_size
            10,       # unique_src_ips
            5,        # unique_dst_ips
            20,       # unique_src_ports
            5,        # unique_dst_ports
            0.8,      # tcp_ratio
            0.15,     # udp_ratio
            0.05,     # icmp_ratio
            0.4,      # syn_ratio
            0.3,      # fin_ratio
            0.1,      # rst_ratio
            10.0      # duration
        ]])
        
        prediction, confidence = model.predict(features)
        
        assert prediction in [0, 1]
        assert 0 <= confidence <= 1
    
    def test_predict_ddos_traffic(self, model):
        """Test prediction for DDoS traffic"""
        # DDoS traffic features
        features = np.array([[
            5000,     # packets_per_second
            500000,   # bytes_per_second
            100,      # avg_packet_size
            1000,     # unique_src_ips
            1,        # unique_dst_ips
            1000,     # unique_src_ports
            1,        # unique_dst_ports
            0.9,      # tcp_ratio
            0.08,     # udp_ratio
            0.02,     # icmp_ratio
            0.8,      # syn_ratio
            0.1,      # fin_ratio
            0.1,      # rst_ratio
            1.0       # duration
        ]])
        
        prediction, confidence = model.predict(features)
        
        assert prediction in [0, 1]
        assert 0 <= confidence <= 1
    
    def test_is_ddos_method(self, model):
        """Test is_ddos helper method"""
        features = np.array([[
            100, 10000, 100, 10, 5, 20, 5,
            0.8, 0.15, 0.05, 0.4, 0.3, 0.1, 10.0
        ]])
        
        result = model.is_ddos(features)
        
        assert isinstance(result, bool)
