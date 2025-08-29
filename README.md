# 🕸️ Product Price Tracker – Python Web Scraping Project

## 📌 Description
This script scrapes product prices from e-commerce websites (like Amazon) and sends an email alert when the price drops below a predefined threshold.

## 📁 Files

- `price_tracker.py` – Main script to scrape and send alerts
- `config.json` – Configurable URL, price threshold, and target email
- `.env` – Stores sender email and app password
- `README.md` – This file

## 🛠️ Requirements

```bash
pip install requests beautifulsoup4 schedule python-dotenv