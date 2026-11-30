# Project Proposal – E-commerce of the Future: Sustainable Shopping

## Background and problem
Online marketplaces create large datasets that can reveal patterns in category sales, order outcomes and delivery performance. Understanding these patterns can support operational decisions. The original project topic also refers to product sustainability tags and returns; the selected Olist dataset does not include verified sustainability labels or an explicit product-return field. This limitation must be disclosed, and the lecturer should approve the adapted scope before the group finalizes the investigation.

## Overall objective
To investigate online order patterns, category sales and delivery performance using a reproducible public e-commerce dataset, while evaluating whether the source can support sustainability and returns questions.

## Target users
E-commerce marketplace managers, online sellers, logistics planners and consumers.

## Specific objectives
1. Compare sales value across product categories.
2. Describe order statuses and distinguish cancellations from returns.
3. Compare delivery durations across customer regions.
4. Examine monthly sales patterns.
5. Assess whether the dataset includes verified sustainability information.

## Research questions
1. Which product categories generate the highest sales value?
2. What order statuses occur most frequently?
3. Do delivery durations differ across customer regions?
4. How does sales value change by month?
5. Which regions generate the highest sales value?

## Dataset and provenance
Olist, *Brazilian E-Commerce Public Dataset by Olist*, Kaggle: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce. Kaggle lists CC BY-NC-SA 4.0. Dataset covers orders from 2016–2018. The team must record the actual download date and verify licence terms at download. Data is anonymized and relates to Brazilian marketplace orders. Currency is Brazilian reais (BRL).

## Methodology
Python, Pandas and Matplotlib in VS Code/Jupyter. Combine orders, order-items, customers, products and category translation tables at item-level grain. Inspect shape, schema, nulls, duplicates, invalid ranges and dates. Apply documented cleaning rules, answer five descriptive questions and create five Matplotlib charts.

## Ethics and limitations
Do not attempt to re-identify customers. Do not duplicate rows to meet the 15,000-row minimum. Do not fabricate returns or sustainability labels. A cancelled order is not a product return. The dataset is historical and Brazil-specific, so findings should not be generalized to current Kenyan e-commerce.

## Deliverables
Five numbered notebooks, source documentation, proposal, README, data dictionary, quality audit, cleaning log, processed data, five PNG charts, findings summary, 5–7 page report, 6–8 presentation slides and GitHub repository.
