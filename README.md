# **Retail Customer Analytics Pipeline**

## **Overview**

This project provides an automated, modular data science pipeline for RFM (Recency, Frequency, Monetary) customer segmentation. By analyzing transaction data, the pipeline transforms raw retail datasets into actionable business intelligence, categorizing customers into segments to support data-driven decision-making.

## **Features**

* **Automated Data Processing**: Cleans raw datasets and performs feature engineering to convert raw timestamps into numerical Recency values.  
* **RFM Modeling**: Utilizes K-Means clustering to identify distinct customer segments based on purchasing behavior.  
* **Data Visualization**: Automatically generates distribution charts and cluster visualization plots to interpret results.  
* **Business Insights**: Exports a summary of customer segments, providing immediate value for targeted marketing strategies.

## **Project Structure**

* data\_loader.py: Handles data ingestion, cleaning, and RFM feature calculation.  
* models.py: Implements the K-Means clustering algorithm to segment customers.  
* visualization.py: Generates charts for data distribution and cluster analysis.  
* main.py: Orchestrates the end-to-end execution of the pipeline.

## **Technical Stack**

* **Language**: Python 3.12  
* **Libraries**: pandas, scikit-learn, matplotlib, seaborn

## **Usage**

1. Place your retail Excel dataset in the data/ folder.  
2. Run the pipeline:  
   Bash  
   python main.py

3. The results will be available in:  
   * cluster\_summary.csv: Aggregated segment data.  
   * images/: Folder containing generated plots.

