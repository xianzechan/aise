# ML Model Documentation

## Overview

This DDoS detection system uses **Machine Learning (Random Forest)** to classify network traffic as either normal or a DDoS attack. Random Forest is an ensemble learning method that combines multiple decision trees to make predictions, making it highly effective for classification tasks.

## Why Random Forest?

Random Forest is considered an **AI/ML algorithm** because it:
- Learns patterns from data without explicit programming
- Makes predictions based on learned patterns
- Improves performance with more training data
- Handles non-linear relationships in features

### Advantages for DDoS Detection:
- ✅ High accuracy on classification tasks
- ✅ Handles feature interactions well
- ✅ Resistant to overfitting
- ✅ Provides feature importance scores
- ✅ Fast prediction (critical for real-time detection)
- ✅ Works well with mixed data types

## Model Architecture

### Input Features (16 features)

1. **Traffic Volume Features:**
   - `packets_per_second`: Packet rate
   - `bytes_per_second`: Data transfer rate
   - `avg_packet_size`: Average packet size
   - `packet_size_variance`: Variability in packet sizes

2. **Network Diversity Features:**
   - `unique_src_ips`: Number of unique source IPs
   - `unique_dst_ips`: Number of unique destination IPs
   - `unique_src_ports`: Number of unique source ports
   - `unique_dst_ports`: Number of unique destination ports

3. **Protocol Distribution:**
   - `tcp_ratio`: Proportion of TCP packets
   - `udp_ratio`: Proportion of UDP packets
   - `icmp_ratio`: Proportion of ICMP packets

4. **TCP Flag Analysis:**
   - `syn_ratio`: Proportion of SYN flags
   - `fin_ratio`: Proportion of FIN flags
   - `rst_ratio`: Proportion of RST flags

5. **Temporal Features:**
   - `duration`: Time window duration
   - `connection_rate`: Rate of new connections

### Model Configuration

```python
RandomForestClassifier(
    n_estimators=200,      # 200 decision trees
    max_depth=25,          # Maximum tree depth
    min_samples_split=5,   # Minimum samples to split
    min_samples_leaf=2,    # Minimum samples in leaf
    class_weight='balanced' # Handle imbalanced data
)
```

## Training Data

### Realistic Attack Patterns

The model is trained on **realistic synthetic data** that mimics real-world DDoS attacks:

1. **Normal Traffic** (50% of dataset)
   - Moderate packet rates (50-200 pps)
   - Diverse IPs and ports
   - Balanced protocol distribution
   - Normal connection patterns

2. **SYN Flood Attacks** (20% of dataset)
   - High packet rate (2000-50000 pps)
   - Many source IPs, single target
   - Overwhelming SYN flags
   - Short burst duration

3. **UDP Flood Attacks** (15% of dataset)
   - Very high UDP packet rate
   - Random source IPs/ports
   - Targets DNS/UDP services

4. **ICMP Flood (Ping Flood)** (10% of dataset)
   - Extremely high ICMP packet rate
   - Small packet sizes
   - Single target

5. **HTTP Flood (Layer 7)** (15% of dataset)
   - High request rate
   - Legitimate-looking traffic
   - Distributed sources (botnet-like)
   - Targets web servers

### Dataset Statistics

- **Total Samples**: ~11,000
- **Normal Traffic**: 5,000 (45%)
- **DDoS Attacks**: 6,000 (55%)
- **Training/Test Split**: 80/20
- **Features**: 16

## Model Performance

Expected performance metrics:
- **Accuracy**: >95%
- **Precision**: >94% (for DDoS detection)
- **Recall**: >93% (for DDoS detection)
- **F1-Score**: >93%

## Using Real Data

To use real network traffic data:

1. **Collect Network Traffic:**
   ```python
   # Use tools like tcpdump, Wireshark, or network monitoring tools
   # Export to CSV/JSON format
   ```

2. **Format Data:**
   ```python
   # Ensure your data has the same features as training data
   # Use FeatureExtractor to extract features
   ```

3. **Retrain Model:**
   ```python
   # Replace data_generator with your real data loader
   df = load_real_traffic_data()
   X, y = prepare_features(df)
   model.fit(X, y)
   ```

## Feature Importance

The model provides feature importance scores showing which features are most predictive:

**Top Features (typically):**
1. `packets_per_second` - High packet rate indicates attack
2. `unique_src_ips` - Many sources = distributed attack
3. `bytes_per_second` - High bandwidth usage
4. `syn_ratio` - SYN flood indicator
5. `unique_dst_ips` - Single target = attack pattern

## Model Inference

### Real-time Detection

```python
from src.ml.model import DDoSDetectionModel
from src.utils.feature_extractor import FeatureExtractor

# Load model
model = DDoSDetectionModel()

# Extract features from traffic data
traffic_data = {
    'packet_count': 50000,
    'byte_count': 5000000,
    'duration': 1.0,
    # ... other features
}
features = FeatureExtractor.extract_features(traffic_data)

# Predict
prediction, confidence = model.predict(features)
is_ddos = prediction == 1
```

### API Usage

```bash
curl -X POST http://localhost:8000/detect \
  -H "Content-Type: application/json" \
  -d '{
    "packet_count": 50000,
    "byte_count": 5000000,
    "duration": 1.0,
    ...
  }'
```

## Model Updates

### Retraining

Models should be retrained periodically with new data:

```bash
python src/ml/train_model.py
```

### Versioning

- Models are saved as `models/ddos_model.joblib`
- Feature information saved as `models/feature_info.json`
- Version models using Git tags or model versioning system

## Limitations

1. **Synthetic Data**: Current model uses realistic synthetic data. Real-world performance may vary.
2. **Feature Engineering**: Model depends on extracted features. Missing features reduce accuracy.
3. **Attack Evolution**: New attack patterns may require retraining.
4. **False Positives**: Legitimate traffic spikes may trigger false alarms.

## Future Improvements

- [ ] Deep Learning models (LSTM, CNN) for sequence analysis
- [ ] Real-time learning/adaptation
- [ ] Anomaly detection for unknown attacks
- [ ] Integration with real network monitoring tools
- [ ] Model ensemble for better accuracy
