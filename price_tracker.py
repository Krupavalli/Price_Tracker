import requests
from bs4 import BeautifulSoup
import smtplib
import schedule
import time
import os
import csv
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# Load .env variables
PRODUCT_URL = os.getenv("PRODUCT_URL")
TARGET_PRICE = float(os.getenv("TARGET_PRICE"))
EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")
APP_PASSWORD = os.getenv("APP_PASSWORD")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:127.0) Gecko/20100101 Firefox/127.0",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.google.com/"
}

def check_price():
    print("➡️ check_price() function is running...")

    response = requests.get(PRODUCT_URL, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    title_tag = soup.find("span", attrs={"id": "productTitle"})
    price_tag = soup.find("span", class_="a-price-whole")

    if not title_tag or not price_tag:
        print("❌ Could not find product title or price.")
        return

    title = title_tag.get_text().strip()
    price = float(price_tag.get_text().strip().replace(",", ""))

    print(f"✅ Product: {title}")
    print(f"💰 Current Price: ₹{price}")

    save_to_csv(title, price)

    if price <= TARGET_PRICE:
        send_email(title, price)

def save_to_csv(title, price):
    with open("prices.csv", mode="a", newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), title, price])

def send_email(product_title, price):
    print("📨 Preparing to send email...")

    subject = f"Price Alert: {product_title} now at ₹{price}"
    body = f"Check the product here: {PRODUCT_URL}"
    message = f"Subject: {subject}\n\n{body}"

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_SENDER, APP_PASSWORD)

        # 🛠 Fix the encoding issue here:
        server.sendmail(EMAIL_SENDER, EMAIL_RECEIVER, message.encode("utf-8"))

        server.quit()
        print("📧 Email sent successfully!")
    except Exception as e:
        print("❌ Failed to send email:", repr(e))


# Run once immediately
check_price()

# Then schedule every 1 hour or daily at 9AM
schedule.every(1).minutes.do(check_price)

print("🕒 Scheduler started. Waiting for the next check...")
while True:
    schedule.run_pending()
    time.sleep(5)