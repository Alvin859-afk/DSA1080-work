# Dataset source and provenance

- Dataset: Brazilian E-Commerce Public Dataset by Olist
- Provider: Olist; hosted on Kaggle
- Source URL: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- Licence shown by Kaggle: CC BY-NC-SA 4.0 (verify on the Kaggle download page at time of use)
- Data period: 2016–2018
- Actual download date: **Group must enter the date downloaded**
- Download method: Download the Kaggle ZIP and extract CSV files into `data/raw/`
- Files used by the notebooks: orders, order_items, customers, products, product_category_name_translation
- Analytical grain: one row per order item
- Currency: Brazilian reais (BRL)
- Limitations: no verified sustainability-label field and no explicit product-return field; cancelled orders are not returns; data is historical and Brazil-specific.

The Kaggle description characterizes the dataset as approximately 100,000 anonymized orders from 2016–2018 and lists the relevant relational tables. The source's listed licence is CC BY-NC-SA 4.0. Record the actual row counts from your downloaded CSVs and do not rely on reference counts as proof of the merged dataset size.
