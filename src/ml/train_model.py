"""Train DDoS detection model"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import joblib
from pathlib import Path
import logging

from src.ml.data_generator import DDoSDataGenerator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)




def prepare_features(df: pd.DataFrame) -> tuple:
    """
    Prepare features from dataset
    
    Calculates ratios and derived features for better model performance
    """
    # Calculate protocol ratios
    total_protocol = df['tcp_count'] + df['udp_count'] + df['icmp_count']
    df['tcp_ratio'] = df['tcp_count'] / total_protocol.replace(0, 1)
    df['udp_ratio'] = df['udp_count'] / total_protocol.replace(0, 1)
    df['icmp_ratio'] = df['icmp_count'] / total_protocol.replace(0, 1)
    
    # Calculate TCP flag ratios
    total_flags = df['syn_count'] + df['fin_count'] + df['rst_count']
    df['syn_ratio'] = df['syn_count'] / total_flags.replace(0, 1)
    df['fin_ratio'] = df['fin_count'] / total_flags.replace(0, 1)
    df['rst_ratio'] = df['rst_count'] / total_flags.replace(0, 1)
    
    # Feature columns for training
    feature_columns = [
        'packets_per_second', 'bytes_per_second', 'avg_packet_size',
        'unique_src_ips', 'unique_dst_ips', 'unique_src_ports', 'unique_dst_ports',
        'tcp_ratio', 'udp_ratio', 'icmp_ratio',
        'syn_ratio', 'fin_ratio', 'rst_ratio', 'duration',
        'packet_size_variance', 'connection_rate'
    ]
    
    X = df[feature_columns].values
    y = df['label'].values
    
    return X, y, feature_columns


def train_model(use_realistic_data: bool = True):
    """
    Train the DDoS detection model
    
    Args:
        use_realistic_data: If True, use realistic attack patterns, 
                           else use simple synthetic data
    """
    logger.info("=" * 60)
    logger.info("Training DDoS Detection ML Model")
    logger.info("=" * 60)
    
    # Generate training data
    if use_realistic_data:
        logger.info("Using realistic DDoS attack patterns...")
        df = DDoSDataGenerator.generate_dataset(
            n_normal=5000,
            n_syn_flood=2000,
            n_udp_flood=1500,
            n_icmp_flood=1000,
            n_http_flood=1500
        )
    else:
        logger.info("Using simple synthetic data...")
        # Fallback to simple data if needed
        df = DDoSDataGenerator.generate_dataset(n_normal=5000, 
                                                n_syn_flood=5000,
                                                n_udp_flood=0,
                                                n_icmp_flood=0,
                                                n_http_flood=0)
    
    # Prepare features
    X, y, feature_columns = prepare_features(df)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    logger.info(f"\nDataset Statistics:")
    logger.info(f"  Total samples: {len(df)}")
    logger.info(f"  Normal traffic: {sum(y == 0)} ({sum(y == 0)/len(y)*100:.1f}%)")
    logger.info(f"  DDoS attacks: {sum(y == 1)} ({sum(y == 1)/len(y)*100:.1f}%)")
    logger.info(f"  Training samples: {len(X_train)}")
    logger.info(f"  Test samples: {len(X_test)}")
    logger.info(f"  Features: {len(feature_columns)}")
    
    # Train model
    logger.info("\nTraining Random Forest classifier...")
    model = RandomForestClassifier(
        n_estimators=200,  # Increased for better performance
        max_depth=25,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
        class_weight='balanced'  # Handle imbalanced data
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate
    logger.info("\nEvaluating model...")
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    
    logger.info(f"\nModel Performance:")
    logger.info(f"  Accuracy: {accuracy:.4f}")
    logger.info(f"\nClassification Report:")
    logger.info(classification_report(y_test, y_pred, 
                                     target_names=['Normal', 'DDoS']))
    logger.info(f"\nConfusion Matrix:")
    cm = confusion_matrix(y_test, y_pred)
    logger.info(f"  True Negatives (Normal):  {cm[0][0]}")
    logger.info(f"  False Positives:          {cm[0][1]}")
    logger.info(f"  False Negatives:         {cm[1][0]}")
    logger.info(f"  True Positives (DDoS):   {cm[1][1]}")
    
    # Feature importance
    logger.info(f"\nTop 10 Most Important Features:")
    feature_importance = list(zip(feature_columns, model.feature_importances_))
    feature_importance.sort(key=lambda x: x[1], reverse=True)
    for i, (feature, importance) in enumerate(feature_importance[:10], 1):
        logger.info(f"  {i:2d}. {feature:25s}: {importance:.4f}")
    
    # Save model
    model_dir = Path("models")
    model_dir.mkdir(exist_ok=True)
    model_path = model_dir / "ddos_model.joblib"
    
    joblib.dump(model, model_path)
    logger.info(f"\n✅ Model saved to {model_path}")
    
    # Save feature columns for reference
    import json
    feature_info = {
        'feature_columns': feature_columns,
        'feature_importance': {f: float(imp) for f, imp in feature_importance}
    }
    with open(model_dir / "feature_info.json", 'w') as f:
        json.dump(feature_info, f, indent=2)
    
    logger.info("=" * 60)
    
    return model


if __name__ == "__main__":
    train_model(use_realistic_data=True)
