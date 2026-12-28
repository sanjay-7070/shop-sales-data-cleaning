# Shop Sales Data Cleaning

A Python script that cleans a messy shop sales CSV using pandas. It turns 125 rows of raw data into 112 clean rows with no missing values.

## Features

- Trims spaces and standardises text (payment method in UPPERCASE, product in lowercase)
- Converts two date formats (`DD/MM/YYYY` and `YYYY-MM-DD`) into one
- Removes `Rs. ` from prices and converts them to numbers
- Fills missing prices with the median price of that product
- Removes rows with a duplicate `sale_id`
- Drops rows with a missing quantity and converts quantity to integers
- Prints the final row count and number of missing values

## Built with

- Python
- pandas

## How to run

```bash
pip install pandas
python clean.py
```

The script saves the result to `shop_sales_cleaned.csv`.

## Project structure

```
├── clean.py                 # Cleaning script
├── shop_sales_messy.csv     # Raw data
├── shop_sales_cleaned.csv   # Cleaned output
└── README.md
```

## What I learned

- Reading and writing CSV files with pandas
- Cleaning text with string methods
- Handling mixed date formats
- Filling missing values using `groupby` and `median`
- Removing duplicate and incomplete rows

## Ideas for improvement

- Print how many rows were removed and why
- Standardise the text in the `category` column too, if needed
- Accept input and output file names as arguments
- Add charts of sales by product or category

## Author

**Sanjay G**, B.Tech AI and Data Science, Panimalar Engineering College
