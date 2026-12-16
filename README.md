# LinkSentry — Phishing URL Checker

LinkSentry is a beginner-friendly cybersecurity web application that analyzes URL patterns and explains common phishing warning signs.

## Features

- URL input and interactive scan results
- Python URL analysis with Flask
- Explainable risk score from 0–100
- Low, medium, and high risk categories
- Reasons for each triggered check
- Responsive interface
- Input validation and automated tests

## Checks performed

The scanner checks for:
- IP address used as the hostname
- `@` symbol in the network location
- Known URL-shortening domains
- Very long URLs
- Many subdomains
- Hyphens in the hostname
- Common account/payment lure words
- A small set of TLDs that deserve additional scrutiny
- Missing HTTPS
- Percent-encoded characters

These are heuristic signals, not definitive evidence of phishing. Legitimate URLs may trigger warnings, and phishing URLs may pass.

## Requirements

- Python 3.9+
- pip

## Run locally (Windows)

1. Extract the ZIP and open the `link-sentry` folder in VS Code.
2. Open **Terminal → New Terminal**.
3. Create a virtual environment:

   ```powershell
   python -m venv venv
   ```

4. Activate it:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, use Command Prompt instead:

   ```cmd
   venv\Scripts\activate.bat
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the application:

   ```bash
   python app.py
   ```

7. Open http://127.0.0.1:5000 in your browser.

To stop the server, press `Ctrl + C` in the terminal.

## Run tests

```bash
pip install pytest
pytest -q
```

## Project structure

```text
link-sentry/
├── app.py
├── scanner.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── tests/
    └── test_scanner.py
```

## Push to GitHub

Create a new **public** repository named `link-sentry` on GitHub. Do not initialize it with a README, license, or .gitignore because those files are already included in this project.

Then run these commands from the project folder:

```bash
git init
git add .
git commit -m "Initial commit: LinkSentry URL checker"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/link-sentry.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Important limitation

LinkSentry analyzes the URL string only. It does not open or crawl websites, check live domain reputation, inspect page content, or use a threat-intelligence feed. A low score is not a guarantee that a site is safe. Do not enter passwords or sensitive information into an unfamiliar website based only on this tool's result.

## Future improvements

- Integrate a reputable threat-intelligence API
- Add domain age and DNS reputation checks
- Add a machine-learning classifier trained on a documented dataset
- Export scan reports
- Add scan history with a database

## License

This project is available under the MIT License.
