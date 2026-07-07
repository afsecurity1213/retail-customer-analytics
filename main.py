from data_loader import load_and_preprocess_data, calculate_rfm
from models import perform_kmeans_clustering, train_rf_classifier, export_cluster_summary
from visualization import plot_rfm_distributions, plot_clustering_results

def run_pipeline():
    # 1. Load & Clean
    df = load_and_preprocess_data('data/online_retail_II.xlsx')
    
    # 2. Transform & Cluster
    rfm = calculate_rfm(df)
    rfm = perform_kmeans_clustering(rfm)
    
    # 3. Export Business Insights
    export_cluster_summary(rfm)
    
    # 4. Visualize
    plot_rfm_distributions(rfm)
    plot_clustering_results(rfm)
    
    # 5. Model
    model = train_rf_classifier(rfm)
    print("Pipeline Complete. Check the 'images' folder for charts and 'cluster_summary.csv' for insights.")

if __name__ == "__main__":
    run_pipeline()