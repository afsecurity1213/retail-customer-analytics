import pandas as pd
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier

def perform_kmeans_clustering(rfm_df, n_clusters=4):
    """
    Performs K-Means clustering on RFM data.
    """
    # Select features for clustering
    features = rfm_df[['Recency', 'Frequency', 'Monetary']]
    
    # Initialize and fit KMeans
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    rfm_df['Cluster'] = kmeans.fit_predict(features)
    
    return rfm_df

def export_cluster_summary(rfm_df):
    """
    Calculates the average RFM values for each cluster and saves to CSV.
    """
    # Calculate the average RFM values for each cluster
    summary = rfm_df.groupby('Cluster').agg({
        'Recency': 'mean',
        'Frequency': 'mean',
        'Monetary': 'mean',
        'Cluster': 'count' # Added to show how many customers are in each cluster
    }).rename(columns={'Cluster': 'Customer_Count'})
    
    # Save to CSV in the root directory
    summary.to_csv('cluster_summary.csv', index=True)
    print("Cluster summary exported to cluster_summary.csv")

def train_rf_classifier(rfm_df):
    """
    Trains a simple Random Forest classifier on the clustered data.
    """
    X = rfm_df[['Recency', 'Frequency', 'Monetary']]
    y = rfm_df['Cluster']
    
    model = RandomForestClassifier(random_state=42)
    model.fit(X, y)
    
    return model