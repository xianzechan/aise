"""Feature extraction for network traffic analysis"""

import numpy as np
from typing import Dict, Any


class FeatureExtractor:
    """Extract features from network traffic for DDoS detection"""
    
    @staticmethod
    def extract_features(traffic_data: Dict[str, Any]) -> np.ndarray:
        """
        Extract features from network traffic data
        
        Features:
        - Packet count per second
        - Byte count per second
        - Unique source IPs
        - Unique destination IPs
        - Average packet size
        - Protocol distribution
        - Connection duration
        - TCP flags distribution
        """
        # Extract basic features
        packet_count = traffic_data.get('packet_count', 0)
        byte_count = traffic_data.get('byte_count', 0)
        duration = max(traffic_data.get('duration', 1), 1)  # Avoid division by zero
        
        # Calculate rates
        packets_per_second = packet_count / duration
        bytes_per_second = byte_count / duration
        avg_packet_size = byte_count / max(packet_count, 1)
        
        # IP diversity
        unique_src_ips = traffic_data.get('unique_src_ips', 0)
        unique_dst_ips = traffic_data.get('unique_dst_ips', 0)
        
        # Protocol features
        tcp_count = traffic_data.get('tcp_count', 0)
        udp_count = traffic_data.get('udp_count', 0)
        icmp_count = traffic_data.get('icmp_count', 0)
        total_protocol = max(tcp_count + udp_count + icmp_count, 1)
        
        tcp_ratio = tcp_count / total_protocol
        udp_ratio = udp_count / total_protocol
        icmp_ratio = icmp_count / total_protocol
        
        # TCP flags
        syn_count = traffic_data.get('syn_count', 0)
        fin_count = traffic_data.get('fin_count', 0)
        rst_count = traffic_data.get('rst_count', 0)
        total_flags = max(syn_count + fin_count + rst_count, 1)
        
        syn_ratio = syn_count / total_flags
        fin_ratio = fin_count / total_flags
        rst_ratio = rst_count / total_flags
        
        # Port features
        unique_src_ports = traffic_data.get('unique_src_ports', 0)
        unique_dst_ports = traffic_data.get('unique_dst_ports', 0)
        
        # Additional features for better detection
        packet_size_variance = traffic_data.get('packet_size_variance', avg_packet_size * 0.1)
        connection_rate = traffic_data.get('connection_rate', unique_src_ips / max(duration, 1))
        
        # Feature vector (must match training features)
        features = np.array([
            packets_per_second,
            bytes_per_second,
            avg_packet_size,
            unique_src_ips,
            unique_dst_ips,
            unique_src_ports,
            unique_dst_ports,
            tcp_ratio,
            udp_ratio,
            icmp_ratio,
            syn_ratio,
            fin_ratio,
            rst_ratio,
            duration,
            packet_size_variance,
            connection_rate
        ])
        
        return features.reshape(1, -1)
