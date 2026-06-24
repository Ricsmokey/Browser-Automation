# Property Listings — Browser Automation 

A Python script that uses Playwright to drive a real browser end to end: it opens a property listings site, runs a search, scrolls the results,
and extracts the first 10 listings (address + price) into a text report and a screenshot.

Built as a browser-automation exercise — combining UI automation with simple data extraction.

## What it does

- Launches a visible Chromium browser 
- Accepts the cookie consent banner if it appears
- Searches for a location ("London") and runs the search
- Waits for results and scrolls to load them
- Reads the first 10 listing addresses and prices
- Saves a full-page screenshot and a timestamped text report

## Tech

- Python
- Playwright (Chromium)

## Project Structure

```
Browser-Automation/
│
├── Automation.py       # Main automation script
├── requirements.txt    # Python dependencies
└── .gitignore
```

## Running it

```bash
git clone https://github.com/Ricsmokey/Browser-Automation.git
cd Browser-Automation

pip install -r requirements.txt

playwright install

python Automation.py
```

## Output

- `listings.png` — full-page screenshot of the results
- `report.txt` — timestamped list of the first 10 addresses and prices

Example `report.txt` output:

```
Timestamp: 2025-06-01 14:23:10
Listings found: 10

1. Flat 4, 12 Camden Road, London — £1,850 pcm
2. Studio, Kings Cross, London — £1,200 pcm
```

## Author

**Akorede Kareem** — [github.com/Ricsmokey](https://github.com/Ricsmokey)
