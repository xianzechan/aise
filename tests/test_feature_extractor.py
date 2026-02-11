"""Tests for feature extractor"""

import pytest
import numpy as np
from src.utils.feature_extractor import FeatureExtractor


class TestFeatureExtractor:
    """Test cases for FeatureExtractor"""
    
    def test_extract_features_normal_traffic(self):
        """Test feature extraction for normal traffic"""
        traffic_data = {
            'packet_count': 1000,
            'byte_count': 100000,
            'duration': 10.0,
            'unique_src_ips': 10,
            'unique_dst_ips': 5,
            'unique_src_ports': 20,
            'unique_dst_ports': 5,
            'tcp_count': 800,
            'udp_count': 150,
            'icmp_count': 50,
            'syn_count': 400,
            'fin_count': 300,
            'rst_count': 100
        }
        
        features = FeatureExtractor.extract_features(traffic_data)
        
        assert features.shape == (1, 14)
        assert features[0][0] > 0  # packets_per_second
        assert features[0][1] > 0  # bytes_per_second
    
    def test_extract_features_ddos_traffic(self):
        """Test feature extraction for DDoS traffic"""
        traffic_data = {
            'packet_count': 50000,
            'byte_count': 5000000,
            'duration': 1.0,
            'unique_src_ips': 1000,
            'unique_dst_ips': 1,
            'unique_src_ports': 1000,
            'unique_dst_ports': 1,
            'tcp_count': 45000,
            'udp_count': 4000,
            'icmp_count': 1000,
            'syn_count': 40000,
            'fin_count': 1000,
            'rst_count': 4000
        }
        
        features = FeatureExtractor.extract_features(traffic_data)
        
        assert features.shape == (1, 14)
        assert features[0][0] > 1000  # High packets_per_second
        assert features[0][3] == 1000  # Many unique source IPs
    
    def test_extract_features_zero_duration(self):
        """Test feature extraction handles zero duration"""
        traffic_data = {
            'packet_count': 100,
            'byte_count': 10000,
            'duration': 0,
            'unique_src_ips': 5,
            'unique_dst_ips': 2,
            'unique_src_ports': 10,
            'unique_dst_ports': 2,
            'tcp_count': 80,
            'udp_count': 15,
            'icmp_count': 5,
            'syn_count': 40,
            'fin_count': 30,
            'rst_count': 10
        }
        
        features = FeatureExtractor.extract_features(traffic_data)
        
        assert features.shape == (1, 14)
        assert not np.isnan(features).any()
        assert not np.isinf(features).any()
