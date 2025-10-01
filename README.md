# Pulse Coding Assignment: SaaS Review Scraper

## 🎯 Objective  
Develop a backend **Python script** that scrapes product reviews for a given SaaS company from multiple sources (**G2**, **Capterra**, and **TrustRadius**) within a specified date range. The collected reviews are exported in a **structured JSON file**.  

---

## ✨ Features  
- Scrapes reviews from:  
  - **G2**  
  - **Capterra**  
  - **TrustRadius** (bonus integration)  
- Filters reviews by **start date** and **end date**  
- Exports reviews in **JSON format**  
- Each review record contains:  
  - `title` – Review title  
  - `review` – Review text/content  
  - `date` – Review date (`YYYY-MM-DD`)  
  - `source` – Source platform  

---

## ⚙️ Requirements  
- **Python 3.x**  
- Libraries:  
  - `requests`  
  - `beautifulsoup4`  
  - `python-dateutil`  

Install dependencies:  

```bash
pip install requests beautifulsoup4 python-dateutil


🚀 How to Run

Run the script from the terminal with the following arguments:

| Argument    | Description                                       |
| ----------- | ------------------------------------------------- |
| `--company` | Company slug or identifier (e.g., `zoom`)         |
| `--start`   | Start date (format: `YYYY-MM-DD`)                 |
| `--end`     | End date (format: `YYYY-MM-DD`)                   |
| `--source`  | Review source: `g2`, `capterra`, or `trustradius` |
| `--output`  | Output JSON filename (default: `reviews.json`)    |



Example Commands

G2 Reviews:
```bash
python scraper.py --company zoom --start 2023-01-01 --end 2025-12-31 --source g2 --output zoom_g2.json


Capterra Reviews:
```bash
python scraper.py --company zoom --start 2023-01-01 --end 2025-12-31 --source capterra --output zoom_capterra.json



TrustRadius Reviews:

python scraper.py --company zoom --start 2023-01-01 --end 2025-12-31 --source trustradius --output zoom_trustradius.json


📂 Output Format

The script generates a JSON file containing an array of reviews.

Each review object includes:

title: Review title

review: Review content

date: Date of review (YYYY-MM-DD)

source: Review source platform

Sample JSON:

[
  {
    "title": "Great software for meetings",
    "review": "Zoom is reliable and easy to use. Loved the video quality and simplicity.",
    "date": "2023-02-15",
    "source": "g2"
  },
  {
    "title": "Excellent for team collaboration",
    "review": "The platform is stable, and features like screen sharing are very helpful.",
    "date": "2023-05-05",
    "source": "capterra"
  }
]

📝 Notes

This is a backend-only project (no frontend interface).

To verify the script is working:

Run it with your desired inputs.

Open the generated JSON file and inspect the reviews.

If live scraping is blocked, a sample_reviews.json file is provided for demonstration.




