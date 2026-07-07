import pandas as pd

def load_and_preprocess_data(file_path):
    """
    Loads the Excel file and performs basic cleaning.
    """
    df = pd.read_excel(file_path, engine='openpyxl')
    
    # Drop rows without a Customer ID, as they aren't useful for customer analysis
    df = df.dropna(subset=['Customer ID'])
    
    return df

def calculate_rfm(df):
    """
    Aggregates the dataframe, converts InvoiceDate into a numerical 'Recency' 
    (days since last purchase), and calculates Frequency and Monetary values.
    """
    # 1. Ensure InvoiceDate is datetime for accurate math
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    
    # 2. Calculate Monetary value: Quantity * Price
    df['TotalSum'] = df['Quantity'] * df['Price']
    
    # 3. Aggregate using the exact column names from your Excel file
    rfm = df.groupby('Customer ID').agg({
        'InvoiceDate': 'max',      # Get the most recent purchase date per customer
        'Invoice': 'count',        # Count the number of invoices per customer
        'TotalSum': 'sum'          # Sum the total spending per customer
    })
    
    # 4. Transform Recency: Days since last purchase
    # Subtract each customer's last date from the latest date in the entire dataset
    latest_date = df['InvoiceDate'].max()
    rfm['Recency'] = (latest_date - rfm['InvoiceDate']).dt.days
    
    # 5. Rename columns to meet the expectations of your model
    rfm.rename(columns={
        'Invoice': 'Frequency',
        'TotalSum': 'Monetary'
    }, inplace=True)
    
    # Drop the original InvoiceDate since it's now converted
    rfm = rfm.drop(columns=['InvoiceDate'])
    
    return rfm