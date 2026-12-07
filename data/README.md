# Data

Raw CSVs, gzip-compressed (`.csv.gz`), from the **Brazilian E-Commerce Public Dataset by Olist**:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

About 100k orders placed on the Olist marketplace between 2016 and 2018. The data was
anonymised by Olist; company and partner names in review text were replaced
with names of Game of Thrones houses.

| File | Contents |
|---|---|
| `olist_orders_dataset.csv.gz` | one row per order: status, purchase and delivery timestamps |
| `olist_customers_dataset.csv.gz` | customer IDs and location (`customer_unique_id` = person) |
| `olist_order_items_dataset.csv.gz` | items in each order: product, seller, price, freight |
| `olist_order_payments_dataset.csv.gz` | payment type, instalments, value |
| `olist_order_reviews_dataset.csv.gz` | review scores and comments |
| `olist_products_dataset.csv.gz` | product category and dimensions |
| `olist_sellers_dataset.csv.gz` | seller location |
| `olist_geolocation_dataset.csv.gz` | zip-code prefix → lat/lng |
| `product_category_name_translation.csv.gz` | Portuguese → English category names |

`load_data.py` reads the compressed files directly; to open one yourself,
run `gunzip -k <file>.csv.gz` or `pd.read_csv("<file>.csv.gz")`.

## License

The data is released by Olist under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) and is
included here unmodified apart from compression, with attribution, for non-commercial use.
