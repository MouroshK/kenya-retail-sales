# Kenya Retail Sales Data Analysis

An exploratory data analysis project built using **standard Python** (`csv` module, loops, sets, dictionaries, and custom functions) without external data libraries to analyze 300 retail transactions across Kenya.

---

## Project Structure

```text
kenya_retail_sales/
├── data/
│   └── kenya_retail_sales.csv
├── analysis.py
└── README.md
```

---

## Dataset Overview

* **Total Records:** 300 orders (`2024-01` to `2024-06`)
* **Columns:** `order_id`, `order_date`, `customer_name`, `county`, `product`, `category`, `quantity`, `unit_price`, `payment_method`
* **Geographic Coverage:** 12 counties (`Kiambu`, `Nyeri`, `Kajiado`, `Mombasa`, `Machakos`, `Nakuru`, `Kakamega`, `Nairobi`, `Kilifi`, `Uasin Gishu`, `Kisumu`, `Meru`)
* **Product Categories:** 6 categories (`Household`, `Electronics`, `Stationery`, `Clothing`, `Groceries`, `Telecom`)

---

## How to Run

1. Ensure Python 3 is installed on your machine.
2. Navigate to the project root directory (`kenya_retail_sales/`).
3. Run the analysis script:

```bash
python analysis.py
```

---

## Key Findings & Analysis Results

### 1. Executive Summary (Q1–Q9)
| Metric | Result |
| :--- | :--- |
| **Total Orders** | 300 |
| **Unique Counties** | 12 |
| **Distinct Categories** | 6 |
| **Total Revenue** | KES 744,320.00 |
| **Average Order Value (AOV)** | KES 2,481.07 |
| **Orders Paid via M-Pesa** | 210 (70.0%) |
| **Bulk Orders (Quantity ≥ 5)** | 43 |
| **Highest Single Order** | `ORD0082` — Chebet Kariuki (10 × Sufuria Set, **KES 35,300.00**) |
| **Most Ordered Product** | Phone Charger (23 orders) |
| **Peak Sales Month** | `2024-06` (56 orders) |

---

### 2. Orders by County (Q10)
| County | Orders |
| :--- | :---: |
| Kiambu | 38 |
| Nyeri | 30 |
| Kajiado | 29 |
| Mombasa | 29 |
| Machakos | 28 |
| Nakuru | 27 |
| Kakamega | 25 |
| Nairobi | 25 |
| Kilifi | 19 |
| Uasin Gishu | 19 |
| Kisumu | 16 |
| Meru | 15 |

---

### 3. Orders by Payment Method (Q11)
| Payment Method | Orders | Share |
| :--- | :---: | :---: |
| M-Pesa | 210 | 70.0% |
| Cash | 62 | 20.7% |
| Airtel Money | 15 | 5.0% |
| Card | 13 | 4.3% |

---

### 4. Revenue by Category (Q12 & Q14)
Using the custom helper function `revenue_for_category(rows, category)` (verified against `Groceries` at **KES 51,810.00**), total revenue breaks down as follows:

| Category | Total Revenue (KES) |
| :--- | :---: |
| Household | 298,170.00 |
| Electronics | 213,560.00 |
| Stationery | 90,620.00 |
| Clothing | 86,620.00 |
| Groceries | 51,810.00 |
| Telecom | 3,540.00 |
| **Total** | **744,320.00** |

---

### 5. Monthly Order Trend (Q15)
| Month (`YYYY-MM`) | Orders |
| :--- | :---: |
| 2024-01 | 47 |
| 2024-02 | 48 |
| 2024-03 | 55 |
| 2024-04 | 47 |
| 2024-05 | 47 |
| 2024-06 | 56 |

---

## Python Concepts Practiced
* **File I/O & CSV Parsing:** Reading structured records with `csv.DictReader` and context managers (`with open(...)`).
* **Type Casting:** Converting string fields from CSV rows into `int` (`quantity`) and `float` (`unit_price`) for arithmetic and numeric comparisons.
* **Data Structures:** Deduplicating values with `set`, grouping and aggregating counts/totals with `dict.get()`, and sorting keys chronologically.
* **Modular Functions:** Encapsulating reusable filtering and revenue aggregation logic inside `revenue_for_category(rows, category)`.
