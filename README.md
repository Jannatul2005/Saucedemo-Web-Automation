# Saucedemo Playwright POM Project (Python)

## Overview
This project contains a Page Object Model (POM) implementation using Playwright (Python)
to automate the Saucedemo flow required in your assessment:

- Login
- Sort by name and price
- Add three products to cart
- Remove second product from cart
- Checkout (complete)
- Logout

## How to run (Windows)
1. Open folder, open terminal there.
2. Activate your venv:
   - `venv\Scripts\activate` (PowerShell: `venv\Scripts\Activate.ps1`)
3. Install dependencies:
   - `pip install -r requirements.txt`
4. Install Playwright browsers:
   - `playwright install`
5. Run tests and generate HTML report:
   - `pytest --html=reports/report.html --self-contained-html`
6. Open `reports/report.html` to view results. Screenshots on failures will be saved in `reports/screenshots`.
