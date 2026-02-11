"""FastAPI application for DDoS detection service"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
import logging
from prometheus_client import Counter, Histogram, generate_latest
from fastapi.responses import Response

from src.ml.model import DDoSDetectionModel
from src.utils.feature_extractor import FeatureExtractor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="DDoS Detection API",
    description="ML-based DDoS detection service",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize model and feature extractor
try:
    model = DDoSDetectionModel()
    feature_extractor = FeatureExtractor()
    logger.info("Model and feature extractor initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize model: {e}")
    model = None
    feature_extractor = None

# Prometheus metrics
request_counter = Counter(
    'ddos_detection_requests_total',
    'Total number of detection requests',
    ['status']
)

detection_histogram = Histogram(
    'ddos_detection_duration_seconds',
    'Time spent processing detection requests'
)

ddos_detected_counter = Counter(
    'ddos_attacks_detected_total',
    'Total number of DDoS attacks detected'
)


class TrafficData(BaseModel):
    """Network traffic data model"""
    packet_count: int = Field(..., ge=0, description="Total packet count")
    byte_count: int = Field(..., ge=0, description="Total byte count")
    duration: float = Field(..., gt=0, description="Time duration in seconds")
    unique_src_ips: int = Field(default=0, ge=0, description="Unique source IPs")
    unique_dst_ips: int = Field(default=0, ge=0, description="Unique destination IPs")
    unique_src_ports: int = Field(default=0, ge=0, description="Unique source ports")
    unique_dst_ports: int = Field(default=0, ge=0, description="Unique destination ports")
    tcp_count: int = Field(default=0, ge=0, description="TCP packet count")
    udp_count: int = Field(default=0, ge=0, description="UDP packet count")
    icmp_count: int = Field(default=0, ge=0, description="ICMP packet count")
    syn_count: int = Field(default=0, ge=0, description="SYN flag count")
    fin_count: int = Field(default=0, ge=0, description="FIN flag count")
    rst_count: int = Field(default=0, ge=0, description="RST flag count")
    packet_size_variance: float = Field(default=0.0, ge=0, description="Packet size variance")
    connection_rate: float = Field(default=0.0, ge=0, description="Connection rate per second")


class DetectionResponse(BaseModel):
    """Detection response model"""
    is_ddos: bool = Field(..., description="Whether traffic is DDoS attack")
    confidence: float = Field(..., ge=0, le=1, description="Confidence score")
    prediction: int = Field(..., description="Prediction: 0=normal, 1=DDoS")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "DDoS Detection API",
        "version": "1.0.0",
        "status": "healthy" if model is not None else "model_not_loaded"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    return {"status": "healthy", "model_loaded": True}


@app.post("/detect", response_model=DetectionResponse)
async def detect_ddos(traffic_data: TrafficData):
    """
    Detect DDoS attack from network traffic data
    
    Args:
        traffic_data: Network traffic statistics
        
    Returns:
        Detection result with confidence score
    """
    import time
    start_time = time.time()
    
    if model is None or feature_extractor is None:
        request_counter.labels(status="error").inc()
        raise HTTPException(status_code=503, detail="Model not available")
    
    try:
        # Convert to dict for feature extraction
        traffic_dict = traffic_data.dict()
        
        # Extract features
        features = feature_extractor.extract_features(traffic_dict)
        
        # Predict
        prediction, confidence = model.predict(features)
        is_ddos = prediction == 1
        
        # Update metrics
        if is_ddos:
            ddos_detected_counter.inc()
            request_counter.labels(status="ddos_detected").inc()
        else:
            request_counter.labels(status="normal").inc()
        
        # Record duration
        duration = time.time() - start_time
        detection_histogram.observe(duration)
        
        logger.info(
            f"Detection result: is_ddos={is_ddos}, "
            f"confidence={confidence:.4f}, prediction={prediction}"
        )
        
        return DetectionResponse(
            is_ddos=is_ddos,
            confidence=confidence,
            prediction=prediction
        )
    
    except Exception as e:
        logger.error(f"Error during detection: {e}")
        request_counter.labels(status="error").inc()
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint"""
    return Response(content=generate_latest(), media_type="text/plain")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
