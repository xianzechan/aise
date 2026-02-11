"""Realistic DDoS attack pattern data generator"""

import numpy as np
import pandas as pd
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)


class DDoSDataGenerator:
    """Generate realistic network traffic data with various DDoS attack patterns"""
    
    @staticmethod
    def generate_normal_traffic(n_samples: int = 5000) -> pd.DataFrame:
        """
        Generate normal network traffic patterns
        
        Characteristics:
        - Moderate packet rates
        - Diverse source/destination IPs
        - Balanced protocol distribution
        - Normal connection patterns
        """
        np.random.seed(42)
        
        data = {
            # Normal traffic: 50-200 packets/sec, 5-20KB/sec
            'packets_per_second': np.clip(np.random.normal(100, 30, n_samples), 10, 500),
            'bytes_per_second': np.clip(np.random.normal(15000, 5000, n_samples), 1000, 100000),
            'avg_packet_size': np.clip(np.random.normal(150, 50, n_samples), 64, 1500),
            
            # Diverse IPs and ports (normal browsing patterns)
            'unique_src_ips': np.random.poisson(15, n_samples),
            'unique_dst_ips': np.random.poisson(8, n_samples),
            'unique_src_ports': np.random.poisson(25, n_samples),
            'unique_dst_ports': np.random.poisson(10, n_samples),
            
            # Protocol distribution (normal: mostly TCP, some UDP, little ICMP)
            'tcp_count': np.random.binomial(1000, 0.75, n_samples),
            'udp_count': np.random.binomial(1000, 0.20, n_samples),
            'icmp_count': np.random.binomial(1000, 0.05, n_samples),
            
            # TCP flags (normal: balanced SYN/FIN, few RST)
            'syn_count': np.random.binomial(1000, 0.35, n_samples),
            'fin_count': np.random.binomial(1000, 0.30, n_samples),
            'rst_count': np.random.binomial(1000, 0.05, n_samples),
            
            # Connection duration (normal: longer sessions)
            'duration': np.clip(np.random.exponential(15, n_samples), 1, 300),
            
            # Additional features for better detection
            'packet_size_variance': np.random.gamma(2, 50, n_samples),
            'connection_rate': np.random.exponential(5, n_samples),
            
            'label': 0  # Normal traffic
        }
        
        return pd.DataFrame(data)
    
    @staticmethod
    def generate_syn_flood_attack(n_samples: int = 2000) -> pd.DataFrame:
        """
        Generate SYN flood attack patterns
        
        Characteristics:
        - High packet rate
        - Many source IPs, single target
        - Mostly SYN flags, no FIN/ACK
        - Short duration bursts
        """
        np.random.seed(43)
        
        data = {
            # SYN flood: Very high packet rate
            'packets_per_second': np.clip(np.random.normal(8000, 2000, n_samples), 2000, 50000),
            'bytes_per_second': np.clip(np.random.normal(800000, 200000, n_samples), 200000, 5000000),
            'avg_packet_size': np.clip(np.random.normal(100, 20, n_samples), 64, 200),  # Small packets
            
            # Many sources attacking single target
            'unique_src_ips': np.random.poisson(2000, n_samples),
            'unique_dst_ips': np.random.poisson(1, n_samples),  # Single target
            'unique_src_ports': np.random.poisson(2000, n_samples),  # Random source ports
            'unique_dst_ports': np.random.poisson(1, n_samples),  # Single target port
            
            # Mostly TCP SYN packets
            'tcp_count': np.random.binomial(1000, 0.95, n_samples),
            'udp_count': np.random.binomial(1000, 0.03, n_samples),
            'icmp_count': np.random.binomial(1000, 0.02, n_samples),
            
            # Overwhelming SYN flags, no FIN/RST
            'syn_count': np.random.binomial(1000, 0.90, n_samples),
            'fin_count': np.random.binomial(1000, 0.01, n_samples),
            'rst_count': np.random.binomial(1000, 0.05, n_samples),
            
            # Short burst duration
            'duration': np.clip(np.random.exponential(2, n_samples), 0.5, 10),
            
            # High variance in packet sizes (attack pattern)
            'packet_size_variance': np.random.gamma(5, 100, n_samples),
            'connection_rate': np.random.exponential(50, n_samples),  # High connection rate
            
            'label': 1  # DDoS attack
        }
        
        return pd.DataFrame(data)
    
    @staticmethod
    def generate_udp_flood_attack(n_samples: int = 1500) -> pd.DataFrame:
        """
        Generate UDP flood attack patterns
        
        Characteristics:
        - High UDP packet rate
        - Random source IPs and ports
        - Target DNS/other UDP services
        """
        np.random.seed(44)
        
        data = {
            'packets_per_second': np.clip(np.random.normal(10000, 3000, n_samples), 3000, 100000),
            'bytes_per_second': np.clip(np.random.normal(1000000, 300000, n_samples), 300000, 10000000),
            'avg_packet_size': np.clip(np.random.normal(100, 30, n_samples), 64, 512),
            
            # Many random sources
            'unique_src_ips': np.random.poisson(1500, n_samples),
            'unique_dst_ips': np.random.poisson(1, n_samples),
            'unique_src_ports': np.random.poisson(1500, n_samples),
            'unique_dst_ports': np.random.poisson(3, n_samples),  # DNS, NTP, etc.
            
            # Mostly UDP
            'tcp_count': np.random.binomial(1000, 0.05, n_samples),
            'udp_count': np.random.binomial(1000, 0.90, n_samples),
            'icmp_count': np.random.binomial(1000, 0.05, n_samples),
            
            # UDP doesn't have SYN/FIN/RST flags, but we track them for consistency
            'syn_count': np.random.binomial(1000, 0.02, n_samples),
            'fin_count': np.random.binomial(1000, 0.01, n_samples),
            'rst_count': np.random.binomial(1000, 0.02, n_samples),
            
            'duration': np.clip(np.random.exponential(3, n_samples), 1, 15),
            'packet_size_variance': np.random.gamma(3, 80, n_samples),
            'connection_rate': np.random.exponential(40, n_samples),
            
            'label': 1
        }
        
        return pd.DataFrame(data)
    
    @staticmethod
    def generate_icmp_flood_attack(n_samples: int = 1000) -> pd.DataFrame:
        """
        Generate ICMP flood (Ping flood) attack patterns
        """
        np.random.seed(45)
        
        data = {
            'packets_per_second': np.clip(np.random.normal(15000, 4000, n_samples), 5000, 200000),
            'bytes_per_second': np.clip(np.random.normal(1500000, 400000, n_samples), 500000, 20000000),
            'avg_packet_size': np.clip(np.random.normal(64, 10, n_samples), 32, 128),  # Small ICMP packets
            
            'unique_src_ips': np.random.poisson(1000, n_samples),
            'unique_dst_ips': np.random.poisson(1, n_samples),
            'unique_src_ports': np.random.poisson(500, n_samples),
            'unique_dst_ports': np.random.poisson(1, n_samples),
            
            # Mostly ICMP
            'tcp_count': np.random.binomial(1000, 0.02, n_samples),
            'udp_count': np.random.binomial(1000, 0.03, n_samples),
            'icmp_count': np.random.binomial(1000, 0.95, n_samples),
            
            'syn_count': np.random.binomial(1000, 0.01, n_samples),
            'fin_count': np.random.binomial(1000, 0.01, n_samples),
            'rst_count': np.random.binomial(1000, 0.01, n_samples),
            
            'duration': np.clip(np.random.exponential(2, n_samples), 0.5, 10),
            'packet_size_variance': np.random.gamma(2, 30, n_samples),
            'connection_rate': np.random.exponential(60, n_samples),
            
            'label': 1
        }
        
        return pd.DataFrame(data)
    
    @staticmethod
    def generate_http_flood_attack(n_samples: int = 1500) -> pd.DataFrame:
        """
        Generate HTTP flood (Layer 7) attack patterns
        
        Characteristics:
        - High request rate
        - Legitimate-looking traffic
        - Multiple source IPs
        - Target HTTP/HTTPS ports
        """
        np.random.seed(46)
        
        data = {
            'packets_per_second': np.clip(np.random.normal(5000, 1500, n_samples), 1000, 30000),
            'bytes_per_second': np.clip(np.random.normal(2000000, 500000, n_samples), 500000, 10000000),
            'avg_packet_size': np.clip(np.random.normal(800, 200, n_samples), 200, 1500),  # Larger HTTP packets
            
            # Distributed sources (botnet-like)
            'unique_src_ips': np.random.poisson(500, n_samples),
            'unique_dst_ips': np.random.poisson(1, n_samples),
            'unique_src_ports': np.random.poisson(500, n_samples),
            'unique_dst_ports': np.random.poisson(2, n_samples),  # Port 80, 443
            
            # All TCP (HTTP/HTTPS)
            'tcp_count': np.random.binomial(1000, 0.98, n_samples),
            'udp_count': np.random.binomial(1000, 0.01, n_samples),
            'icmp_count': np.random.binomial(1000, 0.01, n_samples),
            
            # More balanced flags (looks legitimate)
            'syn_count': np.random.binomial(1000, 0.40, n_samples),
            'fin_count': np.random.binomial(1000, 0.35, n_samples),
            'rst_count': np.random.binomial(1000, 0.10, n_samples),
            
            'duration': np.clip(np.random.exponential(5, n_samples), 1, 30),
            'packet_size_variance': np.random.gamma(4, 150, n_samples),
            'connection_rate': np.random.exponential(30, n_samples),
            
            'label': 1
        }
        
        return pd.DataFrame(data)
    
    @staticmethod
    def generate_dataset(n_normal: int = 5000, 
                        n_syn_flood: int = 2000,
                        n_udp_flood: int = 1500,
                        n_icmp_flood: int = 1000,
                        n_http_flood: int = 1500) -> pd.DataFrame:
        """
        Generate complete dataset with all attack types
        
        Returns:
            DataFrame with features and labels
        """
        logger.info("Generating realistic DDoS detection dataset...")
        
        # Generate different attack types
        normal = DDoSDataGenerator.generate_normal_traffic(n_normal)
        syn_flood = DDoSDataGenerator.generate_syn_flood_attack(n_syn_flood)
        udp_flood = DDoSDataGenerator.generate_udp_flood_attack(n_udp_flood)
        icmp_flood = DDoSDataGenerator.generate_icmp_flood_attack(n_icmp_flood)
        http_flood = DDoSDataGenerator.generate_http_flood_attack(n_http_flood)
        
        # Combine and shuffle
        df = pd.concat([normal, syn_flood, udp_flood, icmp_flood, http_flood], 
                       ignore_index=True)
        df = df.sample(frac=1, random_state=42).reset_index(drop=True)
        
        logger.info(f"Generated dataset: {len(df)} samples")
        logger.info(f"  - Normal traffic: {len(normal)}")
        logger.info(f"  - SYN Flood: {len(syn_flood)}")
        logger.info(f"  - UDP Flood: {len(udp_flood)}")
        logger.info(f"  - ICMP Flood: {len(icmp_flood)}")
        logger.info(f"  - HTTP Flood: {len(http_flood)}")
        
        return df
