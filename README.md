# YC Companies Scraper

A Python scraper that extracts structured data from the Y Combinator startup directory at [ycombinator.com/companies](https://www.ycombinator.com/companies). It combines the Algolia search API (discovered via DevTools) for listing data and Playwright for detail page scraping.

---

## Data Extracted

| Field | Source |
|---|---|
| Company Name | Algolia API |
| Industry | Algolia API |
| Team Size | Algolia API |
| Batch | Algolia API |
| Company Website | Playwright (detail page) |
| LinkedIn URL | Playwright (detail page) |
| Founders | Playwright (detail page) |

---

## Project Structure

```
YC_Scraper/
├── config.py           # Central configuration (API keys, URLs, settings)
├── scraper.py          # Main scraper — fetches all companies via Algolia API
├── details_scraper.py  # Playwright scraper for company detail pages
├── utils.py            # Helper functions (retry, delays, cleaning, saving)
├── output/
│   ├── companies.csv   # Final output (CSV)
│   └── companies.json  # Final output (JSON)
└── README.md
```

---

## Setup Instructions

### 1. Prerequisites
- Python 3.9+
- pip

### 2. Clone the repository
```bash
git clone <your-repo-url>
cd YC_Scraper
```

### 3. Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install requests playwright
playwright install chromium
```

### 5. Run the scraper
```bash
python3 scraper.py
```

Output files will be saved to the `output/` folder.

---

## Configuration

All settings are in `config.py`. To change the number of companies scraped, edit this line in `scraper.py`:

```python
MAX_COMPANIES = 200  # Change this to any number
```

---

## How It Works

### Step 1 — Algolia API (Listing Data)
By inspecting the YC companies page via Chrome DevTools (Network → Fetch/XHR), the Algolia search API was discovered. This API powers the YC directory search and returns structured JSON data for all companies. We paginate through all batches (W05 to S26) to collect all companies.

### Step 2 — Playwright (Detail Pages)
For each company, Playwright launches a headless Chromium browser, visits the detail page (e.g. `ycombinator.com/companies/airbnb`), and extracts:
- Actual company website
- Company LinkedIn URL
- Founder names and titles

### Step 3 — Data Cleaning & Export
All data is normalized (lists joined, whitespace stripped, timestamps converted) and saved as both CSV and JSON.

---

## Technical Approach

- **Requests** — for Algolia API calls
- **Playwright** — for JS-rendered detail pages
- **Retry decorator** — auto-retries failed requests up to 3 times
- **Polite delays** — random 2-4 second delays between detail page requests
- **Batch pagination** — iterates through all 48 YC batches to get all companies
- **Deduplication** — tracks company IDs to avoid duplicates across batches

---

## Notes

- The scraper respects the website by adding delays between requests
- Older companies (pre-2010) may not have LinkedIn or website data on their YC page
- The Algolia API key used is a public read-only key visible in the browser