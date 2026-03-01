# WhiskyScraper 🥃

A web scraping project built with **Scrapy** to collect whisky product data (name, price, and link) from an online whisky shop.

## 📌 Features
- Scrapes whisky products that are in stock
- Extracts:
  - Product name
  - Price
  - Product link
- Uses custom headers (User-Agent) to avoid blocking
- Saves data into JSON file

## 🛠 Tech Stack
- Python 3
- Scrapy

## 📂 Project Structure
whiskyscraper/
├── whiskyscraper/
│ ├── spiders/
│ │ ├── whiskyspider.py
│ │ └── debug_spider.py
│ ├── items.py
│ ├── pipelines.py
│ ├── middlewares.py
│ └── settings.py
├── scrapy.cfg
├── whisky.json
└── README.md

## ⚙️ Installation

1. Clone the repository:
```bash
git clone https://github.com/Vitalikkam/whiskyscraper.git
cd whiskyscraper
Create and activate virtual environment (optional but recommended):
python3 -m venv venv
source venv/bin/activate
Install dependencies:
pip install scrapy
▶️ Run the spider
To run the spider and save results to a JSON file:
scrapy crawl whisky -O whisky.json
🧪 Debug spider
For testing and debugging responses:
scrapy crawl debug
📊 Example Output (JSON)
{
  "name": "Glenfiddich 12 Year Old",
  "price": "45.99",
  "link": "https://example.com/product/glenfiddich-12"
}
🚀 Future Improvements
Add pagination support
Store data in database (PostgreSQL / SQLite)
Add logging and error handling
Dockerize the project
Schedule scraping with cron
⚠️ Disclaimer
This project is for educational purposes only.
Always check the website’s terms of service before scraping.
👨‍💻 Author
Vitalik Kam
GitHub: https://github.com/Vitalikkam

---

If you want, I can generate you a **shorter README** or a **more professional CV-style README** (for job portfolio).

Just say which one:
👉 **1) Short & simple**  
👉 **2) Professional portfolio README**  
👉 **3) With installation + screenshots sections**
