import seaborn as sns
import matplotlib.pyplot as plt
import os

def plot_rfm_distributions(rfm_df):
    """
    Plots distributions for Recency, Frequency, and Monetary columns.
    """
    # Ensure the images directory exists
    if not os.path.exists('images'):
        os.makedirs('images')
    
    # Use exact column names consistent with data_loader.py
    cols = ['Recency', 'Frequency', 'Monetary']
    
    for col in cols:
        plt.figure(figsize=(8, 5))
        sns.histplot(rfm_df[col], bins=20, kde=True)
        plt.title(f'Distribution of {col}')
        plt.savefig(f'images/{col.lower()}_distribution.png')
        plt.close()
    
    print("Charts saved to 'images' folder.")

def plot_clustering_results(rfm_df):
    """
    Visualizes the resulting clusters.
    """
    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        data=rfm_df, 
        x='Recency', 
        y='Monetary', 
        hue='Cluster', 
        palette='viridis'
    )
    plt.title('Customer Segments: Recency vs Monetary')
    plt.savefig('images/cluster_plot.png')
    plt.close()
    print("Cluster plot saved to 'images' folder.")