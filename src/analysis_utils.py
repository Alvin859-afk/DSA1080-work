"""Reusable functions for the DSA 1080A Olist e-commerce investigation."""
from pathlib import Path
import pandas as pd
import numpy as np

REQUIRED_FILES = {
    "orders": "olist_orders_dataset.csv",
    "items": "olist_order_items_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "translations": "product_category_name_translation.csv",
}

def project_root(start=None):
    """Find project root by locating the data/raw folder."""
    here = Path(start or Path.cwd()).resolve()
    for candidate in [here, *here.parents]:
        if (candidate / "data" / "raw").is_dir():
            return candidate
    raise FileNotFoundError("Could not locate project root containing data/raw/. Open the project folder in VS Code.")

def load_csv(filename, raw_dir):
    path = Path(raw_dir) / filename
    if not path.exists():
        raise FileNotFoundError(
            f"Missing file: {path}\nDownload the Olist dataset from "
            "https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce "
            "and extract its CSV files into data/raw/."
        )
    return pd.read_csv(path)

def build_item_level_dataset(raw_dir):
    """Return one row per purchased order item with order/customer/product context."""
    orders = load_csv(REQUIRED_FILES['orders'], raw_dir)
    items = load_csv(REQUIRED_FILES['items'], raw_dir)
    customers = load_csv(REQUIRED_FILES['customers'], raw_dir)
    products = load_csv(REQUIRED_FILES['products'], raw_dir)
    translations = load_csv(REQUIRED_FILES['translations'], raw_dir)

    # Parse date fields before calculating delivery duration.
    date_cols = ['order_purchase_timestamp', 'order_delivered_customer_date',
                 'order_approved_at', 'order_estimated_delivery_date']
    for col in date_cols:
        if col in orders.columns:
            orders[col] = pd.to_datetime(orders[col], errors='coerce')

    products = products.merge(translations, on='product_category_name', how='left', validate='many_to_one')
    # Customer table has one record per customer_id in this source.
    order_customer = orders[['order_id','customer_id']].merge(
        customers[['customer_id','customer_state']], on='customer_id', how='left', validate='many_to_one'
    )
    result = items.merge(
        orders[['order_id','order_status','order_purchase_timestamp',
                'order_delivered_customer_date','order_estimated_delivery_date']],
        on='order_id', how='left', validate='many_to_one'
    )
    result = result.merge(order_customer[['order_id','customer_state']],
                          on='order_id', how='left', validate='many_to_one')
    result = result.merge(
        products[['product_id','product_category_name_english']],
        on='product_id', how='left', validate='many_to_one'
    )
    result['delivery_days'] = (
        result['order_delivered_customer_date'] - result['order_purchase_timestamp']
    ).dt.total_seconds() / 86400
    result['order_value'] = pd.to_numeric(result['price'], errors='coerce') + pd.to_numeric(result['freight_value'], errors='coerce')
    result = result.rename(columns={
        'order_purchase_timestamp':'order_date',
        'customer_state':'region',
        'product_category_name_english':'product_category'
    })
    return result

def profile_dataset(df):
    """Create core scale and data-quality summary."""
    return {
        'rows': int(df.shape[0]),
        'columns': int(df.shape[1]),
        'meets_15000_rows': bool(df.shape[0] >= 15000),
        'meets_10_columns': bool(df.shape[1] >= 10),
        'meets_both_minimums': bool(df.shape[0] >= 15000 and df.shape[1] >= 10),
        'exact_duplicate_rows': int(df.duplicated().sum()),
        'missing_cells': int(df.isna().sum().sum())
    }

def missingness_table(df):
    return pd.DataFrame({
        'missing_count': df.isna().sum(),
        'missing_percent': (df.isna().mean()*100).round(2)
    }).sort_values('missing_percent', ascending=False)

def clean_item_level_dataset(df):
    """Conservatively clean the item-level data and return (cleaned, cleaning_log)."""
    before_rows = len(df)
    before_dupes = int(df.duplicated().sum())
    before_missing = int(df.isna().sum().sum())
    cleaned = df.copy()

    for col in ['order_date','order_delivered_customer_date','order_estimated_delivery_date','shipping_limit_date']:
        if col in cleaned.columns:
            cleaned[col] = pd.to_datetime(cleaned[col], errors='coerce')
    for col in ['price','freight_value','delivery_days','order_value','order_item_id']:
        if col in cleaned.columns:
            cleaned[col] = pd.to_numeric(cleaned[col], errors='coerce')
    for col in ['order_status','region','product_category']:
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].astype('string').str.strip()

    # Make absent categories/regions explicit; do not invent return or sustainability values.
    if 'product_category' in cleaned.columns:
        cleaned['product_category'] = cleaned['product_category'].fillna('Unknown')
    if 'region' in cleaned.columns:
        cleaned['region'] = cleaned['region'].fillna('Unknown')

    # Remove exact duplicates only; flag questionable values rather than silently removing outliers.
    cleaned = cleaned.drop_duplicates()
    cleaned['price_invalid_flag'] = cleaned['price'] < 0
    cleaned['freight_invalid_flag'] = cleaned['freight_value'] < 0
    cleaned['delivery_invalid_flag'] = cleaned['delivery_days'] < 0
    price_q99 = cleaned['price'].quantile(0.99)
    cleaned['price_outlier_flag'] = cleaned['price'] > price_q99

    # Invalid essential numeric/key fields cannot be used in sales calculations.
    cleaned = cleaned.dropna(subset=['order_id','order_item_id','price','freight_value'])
    cleaned = cleaned[(cleaned['price'] >= 0) & (cleaned['freight_value'] >= 0) & (cleaned['order_item_id'] > 0)]
    cleaned.loc[cleaned['delivery_days'] < 0, 'delivery_days'] = np.nan

    log = pd.DataFrame([
        ['Rows', before_rows, len(cleaned), before_rows-len(cleaned), 'Exact duplicates and records with invalid essential values removed'],
        ['Exact duplicate rows', before_dupes, int(cleaned.duplicated().sum()), before_dupes-int(cleaned.duplicated().sum()), 'Exact duplicate rows removed'],
        ['Missing cells', before_missing, int(cleaned.isna().sum().sum()), before_missing-int(cleaned.isna().sum().sum()), 'Missing delivery dates retained when delivery has not occurred']
    ], columns=['measure','before','after','change','reason'])
    return cleaned, log

def category_sales(df):
    return df.groupby('product_category', dropna=False)['order_value'].sum().sort_values(ascending=False)

def monthly_sales(df):
    data = df.dropna(subset=['order_date']).copy()
    data['month'] = data['order_date'].dt.to_period('M').astype(str)
    return data.groupby('month')['order_value'].sum().sort_index()

def delivery_by_region(df, minimum_records=30):
    valid = df.dropna(subset=['delivery_days'])
    result = valid.groupby('region').agg(
        mean_delivery_days=('delivery_days','mean'),
        median_delivery_days=('delivery_days','median'),
        records=('delivery_days','size')
    )
    return result[result['records'] >= minimum_records].sort_values('mean_delivery_days', ascending=False)
