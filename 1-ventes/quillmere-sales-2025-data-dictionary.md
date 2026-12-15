# Quillmere Home & Garden Ltd — Sales extract 2025: data dictionary

Quillmere Home & Garden Ltd is a fictional UK company (about 150 employees) selling home and garden products through three channels: its own website (Online), ten stores (Retail) and trade customers (Wholesale). This file was exported from the order system by the IT team on 6 January 2026.

File: `quillmere-sales-2025.csv` — one row per order line, 1 January to 31 December 2025. UTF-8, comma-separated, header on the first row.

| Column | Meaning |
|---|---|
| line_id | Identifier of the order line |
| order_id | Order number. `SO-` = sale, `RT-` = return |
| order_date | Date of the sale or of the return (YYYY-MM-DD) |
| order_type | `Sale` or `Return` |
| original_order_id | For returns: the sale order the goods came from. Empty for sales |
| channel | `Online`, `Retail` or `Wholesale` |
| region | Region of the customer (Online, Wholesale) or of the store (Retail) |
| store_id | `S01` to `S10` for stores, `WEB` for the website, `WHS` for wholesale |
| customer_id | `C-` online customer, `R-` store loyalty card, `WALKIN` = store customer without a loyalty card (many different people), `W-` trade customer |
| sku, product_name, category | Product |
| quantity | Units. Negative on return lines |
| unit_price | Price per unit before discount, in the currency of the `currency` column |
| discount_pct | Discount on the line, in percent (20 = 20 %) |
| currency | `GBP` or `EUR` (Ireland is invoiced in euros) |
| unit_cost_gbp | Cost of one unit, always in GBP |

## Finance rules
- Line revenue = quantity × unit_price × (1 − discount_pct / 100).
- Report everything in GBP. Finance uses a fixed budget rate for 2025: **1 EUR = 0.85 GBP**.
- Net revenue = sales minus returns (return lines are negative, so a plain sum gives net revenue).
- Returned goods go back to stock: on a return line, the cost is reversed too (quantity × unit_cost_gbp, negative).
- Gross margin = net revenue − cost.
- Orders from customer IDs starting with `TEST` are system tests created by IT. They are not real sales and must be excluded.

## Notes
- Store S07 (North region) closed permanently on 15 July 2025 after its lease ended.
- The Ripple self-watering planters (PLT-101, PLT-102) had a price increase on 1 April 2025.
