"""Pull today's Mortgage News Daily 30 yr fixed and 30 yr FHA index into rates.json.

Runs from the "Update daily rates" GitHub Action. If MND can't be read or the
numbers look wrong, the old file is left alone so the calculator keeps working.
"""
import datetime
import html
import json
import pathlib
import re
import sys
import urllib.request
from zoneinfo import ZoneInfo

OUT = pathlib.Path(__file__).resolve().parents[2] / "preapproval-estimator-x7" / "rates.json"
URLS = [
    "https://www.mortgagenewsdaily.com/mortgage-rates",
    "https://www.mortgagenewsdaily.com/mortgage-rates/mnd",
]
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def page_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    return re.sub(r"\s+", " ", text)


def find_rate(text, label):
    # Case sensitive on purpose: the menu says "30 YR Fixed", the rate tiles say "30 Yr. Fixed"
    m = re.search(label + r".{0,160}?(\d{1,2}\.\d{2,3})\s*%", text)
    if not m:
        return None
    val = float(m.group(1))
    return val if 2.0 < val < 15.0 else None


def main():
    conv = fha = None
    for url in URLS:
        try:
            text = page_text(url)
        except Exception as exc:  # network, 403, etc.
            print(f"warn: could not read {url}: {exc}")
            continue
        conv = conv or find_rate(text, r"30 Yr\.? Fixed")
        fha = fha or find_rate(text, r"30 Yr\.? FHA")
        if conv and fha:
            break
    if not (conv and fha):
        print("warn: rates not found, leaving rates.json unchanged")
        return 0
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    new = dict(old)
    new.update({
        "conventional": conv,
        "fha": fha,
        "asOf": datetime.datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat(),
        "source": "Mortgage News Daily daily rate index (30 Yr. Fixed and 30 Yr. FHA)",
    })
    OUT.write_text(json.dumps(new, indent=2) + "\n")
    print(f"ok: conventional {conv}%, FHA {fha}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
