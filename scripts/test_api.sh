#!/bin/bash

# Simple script to test the API endpoints

API_URL=${1:-http://localhost:8000}

echo "Testing DDoS Detection API at $API_URL"
echo ""

# Health check
echo "1. Health Check:"
curl -s "$API_URL/health" | jq '.' || echo "Failed"
echo ""

# Root endpoint
echo "2. Root Endpoint:"
curl -s "$API_URL/" | jq '.' || echo "Failed"
echo ""

# Normal traffic detection
echo "3. Normal Traffic Detection:"
curl -s -X POST "$API_URL/detect" \
  -H "Content-Type: application/json" \
  -d '{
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
  }' | jq '.' || echo "Failed"
echo ""

# DDoS traffic detection
echo "4. DDoS Traffic Detection:"
curl -s -X POST "$API_URL/detect" \
  -H "Content-Type: application/json" \
  -d '{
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
  }' | jq '.' || echo "Failed"
echo ""

# Metrics endpoint
echo "5. Metrics Endpoint (first 20 lines):"
curl -s "$API_URL/metrics" | head -20
echo ""

echo "Testing complete!"
