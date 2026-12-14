"""
Build the static Black-Litterman website into docs/index.html.

The page does all of its math in the browser (Black-Litterman blend and the optimizer),
so the only thing the build does is bake the latest prices into the page.
GitHub Pages then serves docs/ as a normal website. No server is needed.

    python snapshot_prices.py     # refresh data/prices_snapshot.csv (Yahoo Finance)
    python build_site.py          # write docs/index.html
"""

import os
import re
from pathlib import Path

os.environ["PRICES_FROM_SNAPSHOT"] = "1"

import main  # noqa: E402

root = Path(__file__).parent
if not main.SNAPSHOT.exists():
    raise SystemExit("data/prices_snapshot.csv is missing. Run: python snapshot_prices.py")

html = main.bl_builder("dark").body.decode()
html = re.sub(r'<a id="homelink".*?</a>', "", html, flags=re.S)      # no "all tools" link on this site
head = ('<title>Black-Litterman Portfolio Builder</title>'
        '<meta name="description" content="Blend market-implied returns with your own views and build an optimized ETF portfolio.">')
html = html.replace("<head>", "<head>" + head, 1)
html = html.replace("</body>", '<p style="padding:0 18px;color:#888;font-size:11px">Educational use only. Not investment advice. '
                                 'Past returns do not predict future results.</p></body>', 1)

out = root / "docs" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html)
print(f"Built {out} ({len(html) // 1024} KB) with prices through {main.DATA_SOURCE['as_of']}")
