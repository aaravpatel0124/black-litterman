# Black-Litterman Portfolio Builder

A static website: blend the market's implied returns with your own views and build an optimized
portfolio of SPY, QQQ, VTI, BND and GLD. All math runs in the visitor's browser.

Build on your Mac:

    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python snapshot_prices.py
    python build_site.py
    python -m http.server 8000 --directory docs     # preview at http://localhost:8000

GitHub Pages serves the docs/ folder. The workflow in .github/workflows/update.yml refreshes
prices and rebuilds the page every weekday after the close.
